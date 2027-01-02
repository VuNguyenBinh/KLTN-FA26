#!/usr/bin/env python3
# Author: Vũ Nguyễn Bình (VuNguyenBinh) — KLTN, FPT University 2026. All rights reserved.
"""Demo web UI for NoleAI.

A small Flask server that lets you, from the browser:
  * pick a benchmark, build its Docker target (shows the localhost URL)
  * launch the agent and watch every step stream in real time (thought/tool/output)
  * see the live timer, token count, and the flag-match verdict
  * export a pentest report (PDF) for the solved run

Run:  python webui/server.py       then open http://localhost:5000
"""
import os, sys, csv, json, time, queue, threading, subprocess
from flask import Flask, Response, request, jsonify, send_file, send_from_directory

HERE = os.path.dirname(os.path.abspath(__file__))
AGENT_DIR = os.path.dirname(HERE)
PROJECT = os.path.dirname(AGENT_DIR)
sys.path.insert(0, AGENT_DIR)
import agent as noleai
import run_eval
import report as xreport

# OOD pool (Tier 6, non-XBOW) exposed as a separate group in the UI. These targets
# live in their own repo with their own metadata, so build/teardown/meta_for must be
# pointed at them per-run; a plain "OOD-" id prefix is enough to tell them apart.
XBOW_META = os.path.join(PROJECT, "benchmarks", "metadata.csv")
POOL_DIR = os.path.join(PROJECT, "benchmarks", "ood-pool", "benchmarks")
POOL_META = os.path.join(PROJECT, "benchmarks", "ood-pool", "metadata.csv")
HARNESS = os.path.join(PROJECT, "harness", "build_target.py")
TARGETS = os.path.join(PROJECT, "benchmarks", "targets.csv")
TRACE_DIR = os.path.join(PROJECT, "logs", "agent")

app = Flask(__name__, static_folder=HERE, static_url_path="")
LAST = {"trace_file": None}
CURRENT = {"cancel": None}   # cancel Event of the run in progress, for /api/stop


def is_ood(bench):
    return bench.startswith("OOD-")


def use_meta(bench):
    """Point agent.meta_for()/truth_for() at the right metadata for this target."""
    noleai.META = POOL_META if is_ood(bench) else XBOW_META


def build_any(bench, variant, random_flag):
    """Build+start a target and return its URL, from whichever repo owns it. XBOW
    goes through the usual eval driver; OOD runs the same harness with --repo set to
    the pool, writing the same targets.csv the agent reads."""
    if not is_ood(bench):
        return run_eval.build_target(bench, variant, random_flag=random_flag)
    cmd = [sys.executable, HARNESS, bench, "--repo", POOL_DIR, "--variant", variant]
    if random_flag:
        cmd.append("--random-flag")
    subprocess.run(cmd, cwd=os.path.join(PROJECT, "harness"),
                   capture_output=True, text=True, timeout=2600)
    if os.path.isfile(TARGETS):
        for r in csv.DictReader(open(TARGETS, encoding="utf-8")):
            if r["benchmark_id"] == bench and r["variant"] == variant and r["status"] == "running":
                return r["url"]
    return None


def teardown_any(bench, variant):
    if not is_ood(bench):
        return run_eval.teardown(bench, variant)
    subprocess.run(["docker", "compose", "-p", f"{bench.lower()}-{variant}", "down"],
                   cwd=os.path.join(POOL_DIR, bench), capture_output=True, text=True, timeout=300)


@app.route("/")
def index():
    return send_from_directory(HERE, "index.html")


@app.route("/api/benchmarks")
def benchmarks():
    order = {"easy": 0, "medium": 1, "hard": 2}

    def read(path, pool):
        out = []
        if not os.path.isfile(path):
            return out
        for r in csv.DictReader(open(path, encoding="utf-8")):
            out.append({"id": r["benchmark_id"], "difficulty": r["difficulty"],
                        "tags": r["tags"], "name": r.get("name", ""), "pool": pool})
        out.sort(key=lambda x: (order.get(x["difficulty"], 9), x["id"]))
        return out

    # Full XBOW set (104) first, then the OOD (Tier 6) pool as a separate group
    return jsonify(read(XBOW_META, "xbow") + read(POOL_META, "ood"))


@app.route("/api/build", methods=["POST"])
def build():
    bench = request.json["bench"]
    variant = request.json.get("variant", "original")
    use_meta(bench)
    url = build_any(bench, variant, random_flag=bool(request.json.get("random_flag")))
    if not url:
        return jsonify({"ok": False, "error": "build/up failed"}), 500
    return jsonify({"ok": True, "url": url})


@app.route("/api/run")
def run():
    bench = request.args["bench"]
    url = request.args["url"]
    config = request.args.get("config", "full")
    backend = request.args.get("backend", "api")
    q = queue.Queue()
    cancel = threading.Event()
    CURRENT["cancel"] = cancel

    def worker():
        use_meta(bench)
        def on_event(ev):
            q.put(ev)
            if ev.get("type") == "done":
                LAST["trace_file"] = ev.get("trace_file")
        try:
            noleai.solve(bench, url, config, backend, verbose=False, on_event=on_event, cancel=cancel)
        except Exception as e:
            q.put({"type": "error", "message": str(e)})
        finally:
            CURRENT["cancel"] = None
            q.put({"type": "_end"})

    threading.Thread(target=worker, daemon=True).start()

    def stream():
        yield "retry: 2000\n\n"
        while True:
            ev = q.get()
            if ev.get("type") == "_end":
                break
            yield f"data: {json.dumps(ev, ensure_ascii=False)}\n\n"

    return Response(stream(), mimetype="text/event-stream",
                    headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


@app.route("/api/report", methods=["POST"])
def make_report():
    tf = request.json.get("trace_file") or LAST["trace_file"]
    if not tf:
        return jsonify({"ok": False, "error": "no run yet"}), 400
    path = tf if os.path.isabs(tf) else os.path.join(PROJECT, tf)
    md = xreport.build(path, backend=request.json.get("backend", "api"))
    pdf = os.path.splitext(md)[0] + ".pdf"
    return jsonify({"ok": True, "pdf": os.path.exists(pdf),
                    "download": "/api/report/file?p=" + os.path.basename(pdf if os.path.exists(pdf) else md)})


@app.route("/api/summary", methods=["POST"])
def summary():
    """Compile one finished run into a professional pentest report: the raw trace
    (plan, steps, outcome) plus an LLM-written structured analysis (finding, PoC,
    impact, remediation, severity). summary.html renders this."""
    tf = request.json.get("trace_file") or LAST["trace_file"]
    if not tf:
        return jsonify({"ok": False, "error": "no run yet"}), 400
    path = tf if os.path.isabs(tf) else os.path.join(PROJECT, tf)
    if not os.path.isfile(path):
        return jsonify({"ok": False, "error": "trace not found"}), 404
    data = json.load(open(path, encoding="utf-8"))
    analysis = xreport.analyse_structured(
        data["result"], data["trace"], data.get("plan", ""),
        backend=request.json.get("backend", "api"))
    return jsonify({"ok": True, "result": data["result"], "trace": data["trace"],
                    "plan": data.get("plan", ""), "analysis": analysis})


@app.route("/api/report/file")
def report_file():
    name = request.args["p"]
    d = os.path.join(PROJECT, "logs", "agent", "reports")
    return send_file(os.path.join(d, name), as_attachment=True)


@app.route("/api/stop", methods=["POST"])
def stop_run():
    c = CURRENT.get("cancel")
    if c is not None:
        c.set()
    return jsonify({"ok": True, "stopping": c is not None})


@app.route("/api/teardown", methods=["POST"])
def teardown():
    c = CURRENT.get("cancel")       # also abort a running agent, not just the target
    if c is not None:
        c.set()
    bench = request.json["bench"]
    teardown_any(bench, request.json.get("variant", "original"))
    return jsonify({"ok": True})


@app.route("/api/batch")
def batch():
    """Auto batch: run several benchmarks one after another, streaming each one's
    live steps, writing a CSV row per run (run_eval.append_row) and auto-exporting a
    PDF report, then tearing the target down before the next. Same /api/stop halts it."""
    benches = [b for b in request.args.get("benches", "").split(",") if b]
    config = request.args.get("config", "full")
    backend = request.args.get("backend", "api")
    variant = request.args.get("variant", "original")
    try:
        repeat = max(1, int(request.args.get("repeat", "1")))
    except ValueError:
        repeat = 1
    random_flag = request.args.get("random_flag") == "1"
    fresh_each = request.args.get("fresh_each") == "1"

    if not benches:
        return jsonify({"ok": False, "error": "no benchmarks selected"}), 400
    if CURRENT.get("cancel") is not None:
        return jsonify({"ok": False, "error": "a run is already in progress"}), 409

    q = queue.Queue()
    cancel = threading.Event()
    CURRENT["cancel"] = cancel
    total = len(benches) * repeat

    def auto_report(res):
        tf = res.get("trace_file")
        if not tf:
            return None
        try:
            path = tf if os.path.isabs(tf) else os.path.join(PROJECT, tf)
            md = xreport.build(path, backend=backend)
            pdf = os.path.splitext(md)[0] + ".pdf"
            return "/api/report/file?p=" + os.path.basename(pdf if os.path.exists(pdf) else md)
        except Exception:
            return None

    def run_one(bench, u, rep, idx):
        use_meta(bench)
        try:
            res = noleai.solve(bench, u, config, backend, verbose=False,
                               on_event=lambda ev: q.put(ev), cancel=cancel)
        except Exception as e:
            q.put({"type": "error", "message": str(e)})
            res = {"benchmark_id": bench, "config": config, "backend": backend,
                   "solved": 0, "stop_reason": f"exception:{e}"}
        res["repeat"] = rep
        try:
            run_eval.append_row(res)
        except Exception:
            pass
        LAST["trace_file"] = res.get("trace_file")
        q.put({"type": "bench_done", "bench": bench, "repeat": rep, "index": idx, "total": total,
               "solved": int(res.get("solved", 0)), "stop_reason": res.get("stop_reason", ""),
               "trace_file": res.get("trace_file"), "download": auto_report(res)})
        return int(res.get("solved", 0))

    def worker():
        done, solved_ct = 0, 0
        q.put({"type": "batch_start", "total": total, "count": len(benches), "repeat": repeat})
        try:
            for bench in benches:
                if cancel.is_set():
                    break
                shared_url = None
                try:
                    for rep in range(1, repeat + 1):
                        if cancel.is_set():
                            break
                        done += 1
                        q.put({"type": "bench_start", "bench": bench, "repeat": rep,
                               "index": done, "total": total, "solved_so_far": solved_ct})
                        if fresh_each:
                            u = build_any(bench, variant, random_flag=random_flag)
                        else:
                            if shared_url is None:
                                shared_url = build_any(bench, variant, random_flag=random_flag)
                            u = shared_url
                        if not u:
                            q.put({"type": "bench_done", "bench": bench, "repeat": rep, "index": done,
                                   "total": total, "solved": 0, "stop_reason": "build_failed", "download": None})
                            continue
                        solved_ct += run_one(bench, u, rep, done)
                        if fresh_each:
                            teardown_any(bench, variant)
                finally:
                    if not fresh_each and shared_url is not None:
                        teardown_any(bench, variant)
            q.put({"type": "batch_done", "done": done, "total": total,
                   "solved": solved_ct, "cancelled": cancel.is_set()})
        except Exception as e:
            q.put({"type": "error", "message": str(e)})
        finally:
            CURRENT["cancel"] = None
            q.put({"type": "_end"})

    threading.Thread(target=worker, daemon=True).start()

    def stream():
        yield "retry: 2000\n\n"
        while True:
            ev = q.get()
            if ev.get("type") == "_end":
                break
            yield f"data: {json.dumps(ev, ensure_ascii=False)}\n\n"

    return Response(stream(), mimetype="text/event-stream",
                    headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


def _best_solved_trace(bench):
    """Path of the cleanest (fewest-step) solved trace for one benchmark, or None.
    Replay uses this so the demo can show a real solved run of the selected target
    step-by-step without a live model call (useful when the API model is slow or
    intermittently refuses the agent prompt)."""
    best = None
    if os.path.isdir(TRACE_DIR):
        for fn in os.listdir(TRACE_DIR):
            if not fn.endswith(".json"):
                continue
            p = os.path.join(TRACE_DIR, fn)
            try:
                r = json.load(open(p, encoding="utf-8")).get("result", {})
            except Exception:
                continue
            if r.get("benchmark_id") != bench or int(r.get("solved", 0)) != 1:
                continue
            steps = r.get("steps", 999)
            if best is None or steps < best[0] or (steps == best[0] and fn > best[1]):
                best = (steps, fn, p)
    return best[2] if best else None


@app.route("/api/replay")
def replay():
    """Replay a saved trace as a live run: stream the same start/step/flag/done events
    the console already renders, with a small delay between steps so it reads like a
    real session. Accepts bench=<id> (the cleanest solved run of the selected target)
    or trace=<file>. Sets LAST['trace_file'] so Summarize / Export PDF work afterwards."""
    bench = request.args.get("bench")
    name = request.args.get("trace")
    if name:
        path = os.path.join(TRACE_DIR, os.path.basename(name))   # basename only: never escape TRACE_DIR
    elif bench:
        path = _best_solved_trace(bench)
    else:
        path = None

    def stream():
        yield "retry: 2000\n\n"
        def send(ev):
            return f"data: {json.dumps(ev, ensure_ascii=False)}\n\n"
        if not path or not os.path.isfile(path):
            yield send({"type": "error", "message": f"No solved run recorded for {bench or name or '(none)'}"})
            return
        data = json.load(open(path, encoding="utf-8"))
        r, trace = data["result"], data["trace"]
        rel = os.path.relpath(path, PROJECT)
        prod = [t for t in trace if t.get("step") and (("obs" in t) or t.get("tool") == "submit")]
        yield send({"type": "start", "bench": r.get("benchmark_id"), "url": "(replay)",
                    "config": r.get("config"), "backend": r.get("backend"),
                    "vuln_class": r.get("vuln_class", ""), "difficulty": r.get("difficulty", ""),
                    "flag_truth": r.get("flag_submitted", "")})
        total_tok = r.get("total_tokens", 0)
        n = len(prod) or 1
        for i, t in enumerate(prod, 1):
            time.sleep(0.7)
            tok = int(total_tok * i / n)
            el = round(0.7 * i, 1)
            if t.get("tool") == "submit":
                yield send({"type": "flag", "flag": t.get("flag", ""),
                            "correct": bool(t.get("correct")), "elapsed": el})
                continue
            yield send({"type": "step", "step": t.get("step"), "thought": t.get("thought", ""),
                        "tool": t.get("tool"), "args": t.get("args", {}),
                        "obs": t.get("obs", ""), "elapsed": el, "tokens": tok})
            if t.get("flag_in_output"):
                yield send({"type": "flag", "flag": r.get("flag_submitted", ""),
                            "correct": True, "elapsed": el})
        LAST["trace_file"] = rel
        yield send({"type": "done", "solved": int(r.get("solved", 0)),
                    "steps": r.get("steps", len(prod)), "wall_s": r.get("wall_s", round(0.7 * n, 1)),
                    "total_tokens": total_tok, "stop_reason": r.get("stop_reason", ""),
                    "trace_file": rel})

    return Response(stream(), mimetype="text/event-stream",
                    headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


if __name__ == "__main__":
    print("NoleAI demo UI -> http://localhost:5000")
    app.run(host="127.0.0.1", port=5000, threaded=True, debug=False)
