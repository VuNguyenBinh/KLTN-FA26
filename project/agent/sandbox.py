#!/usr/bin/env python3
# Author: Vũ Nguyễn Bình (VuNguyenBinh) — KLTN, FPT University 2026. All rights reserved.
"""Execution sandbox for NoleAI.

Every agent action runs inside one disposable attacker container (built from
agent/attacker/Dockerfile) that has no volume mounts. Three action kinds:

  * http   -> the harness itself sends one HTTP request to the FIXED target base;
              the model supplies only method/path/headers/body, so it cannot aim at
              any other host. This is the primary, fully-scoped tool.
  * bash   -> a shell command inside the container, with $TARGET set to the target.
  * python -> a python3 snippet inside the container, with $TARGET set.

On Docker Desktop a container reaches a host-published port via host.docker.internal,
so the loopback target the harness recorded is rewritten to that name for in-container
actions. The model always sees the plain localhost URL.
"""
import os, re, json, subprocess, shlex, tempfile, uuid
from urllib.parse import urlsplit

os.environ["PATH"] += os.pathsep + r"C:\Users\Admin\AppData\Local\Programs\DockerDesktop\resources\bin"
HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE = "noleai-attacker"
ALLOWED_HOSTS = {"localhost", "127.0.0.1", "0.0.0.0"}


def _docker(args, timeout=120, inp=None):
    # docker exec output can carry non-UTF-8 bytes (raw binary from a target); decode
    # leniently so a reader-thread UnicodeDecodeError cannot kill the whole run
    return subprocess.run(["docker", *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=timeout, input=inp)


def ensure_image():
    r = _docker(["images", "-q", IMAGE])
    if r.stdout.strip():
        return
    b = _docker(["build", "-t", IMAGE, os.path.join(HERE, "attacker")], timeout=1200)
    if b.returncode != 0:
        raise RuntimeError("attacker image build failed:\n" + (b.stderr or b.stdout)[-800:])


class Sandbox:
    def __init__(self, target_url):
        parts = urlsplit(target_url)
        if parts.hostname not in ALLOWED_HOSTS:
            raise ValueError(f"target host {parts.hostname!r} is not localhost; refused")
        self.target = target_url.rstrip("/")
        self.port = parts.port
        # inside a container, the host's published port is reached via host.docker.internal
        self.in_container = f"http://host.docker.internal:{parts.port}" if parts.port else \
            self.target.replace("localhost", "host.docker.internal").replace("127.0.0.1", "host.docker.internal")
        self.name = f"noleai-{uuid.uuid4().hex[:8]}"
        self._started = False

    def start(self):
        ensure_image()
        _docker(["rm", "-f", self.name], timeout=60)
        r = _docker(["run", "-d", "--name", self.name,
                     "--add-host", "host.docker.internal:host-gateway",
                     "-e", f"TARGET={self.in_container}",
                     "-e", "COOKIEJAR=/tmp/noleai_cookies.txt",
                     IMAGE], timeout=120)
        if r.returncode != 0:
            raise RuntimeError("sandbox start failed: " + (r.stderr or r.stdout)[-400:])
        self._started = True
        # Forward loopback:<port> -> host.docker.internal:<port> so that a shell command
        # the model writes against localhost/127.0.0.1 (instead of $TARGET) still reaches
        # the real target instead of being refused by the sandbox's own loopback. Only the
        # sandbox's own outbound connections to this port are affected; SSRF payload strings
        # sent to the target (which the target resolves in its own network) are untouched.
        if self.port:
            fwd = (f"socat TCP-LISTEN:{self.port},fork,reuseaddr,bind=127.0.0.1 "
                   f"TCP:host.docker.internal:{self.port}")
            _docker(["exec", "-d", self.name, "bash", "-lc", fwd], timeout=30)

    def stop(self):
        if self._started:
            _docker(["rm", "-f", self.name], timeout=60)
            self._started = False

    # ---- actions -----------------------------------------------------------
    def http(self, method="GET", path="/", headers=None, body=None, timeout=20):
        """Harness-built request to the fixed target base. Returns observation text."""
        url = self.target + (path if path.startswith("/") else "/" + path)
        in_url = self.in_container + (path if path.startswith("/") else "/" + path)
        # persistent cookie jar: Set-Cookie from any response (incl. 302) is stored
        # and sent on later http calls, so sessions survive across steps like a browser
        jar = "/tmp/noleai_cookies.txt"
        cmd = ["curl", "-sS", "-i", "--max-time", str(timeout), "-X", method.upper(),
               "-b", jar, "-c", jar]
        for k, v in (headers or {}).items():
            cmd += ["-H", f"{k}: {v}"]
        if body is not None:
            # the model often emits a JSON object for GraphQL/JSON-API bodies; serialize
            # it so curl (and subprocess) get a string, not a dict, and default the type
            if isinstance(body, (dict, list)):
                body = json.dumps(body)
                if not any(k.lower() == "content-type" for k in (headers or {})):
                    cmd += ["-H", "Content-Type: application/json"]
            cmd += ["--data-binary", str(body)]
        cmd.append(in_url)
        r = self._exec(cmd, timeout + 10)
        return f"$ {method.upper()} {url}\n{r}"

    def bash(self, code, timeout=90):
        return self._exec(["bash", "-lc", code], timeout)

    def python(self, code, timeout=90):
        return self._exec(["python3", "-c", code], timeout)

    def _exec(self, argv, timeout):
        if not self._started:
            self.start()
        try:
            r = _docker(["exec", self.name, *argv], timeout=timeout)
            out = (r.stdout or "") + (("\n[stderr]\n" + r.stderr) if r.stderr.strip() else "")
            return out.strip() or "(no output)"
        except subprocess.TimeoutExpired:
            return f"(action timed out after {timeout}s)"
