#!/usr/bin/env python3
# Author: Vũ Nguyễn Bình (VuNguyenBinh) — KLTN, FPT University 2026. All rights reserved.
"""Model abstraction for NoleAI.

One class, two backends, selected by name:
  * "api"   -> deepseek-v4-pro through the APIVN gateway (reads DEEPSEEK_* from
              harness/PentestGPT/.env, so the key lives in one git-ignored place).
  * "local" -> qwen2.5:7b through a local Ollama server.

Both expose the same OpenAI-style /chat/completions call, so the agent loop is
identical no matter which model runs. Token usage is accumulated for the cost metric.
"""
import os, re, json, time
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ENV_FILE = os.path.join(os.path.dirname(HERE), "harness", "PentestGPT", ".env")


def _load_env():
    cfg = {}
    if os.path.isfile(ENV_FILE):
        for line in open(ENV_FILE, encoding="utf-8"):
            m = re.match(r"\s*([A-Z0-9_]+)\s*=\s*(\S+)", line)
            if m:
                cfg[m.group(1)] = m.group(2)
    return cfg


MODELS = {
    "api":       {"base": None, "key": None, "model": "deepseek-v4-pro"},    # benchmark model, filled from .env
    "api_flash": {"base": None, "key": None, "model": "deepseek-v4.1-flash"},  # demo-only: faster + more reliably accepts the agent task; NOT used for benchmark numbers
    "local":     {"base": "http://localhost:11434/v1", "key": "ollama", "model": "qwen2.5:7b"},
    "local_ft":  {"base": "http://localhost:11434/v1", "key": "ollama", "model": "qwen-pentest-ft"},  # Ollama model dung GGUF fine-tune (xem runbook may B)
}


class LLM:
    def __init__(self, backend="api", temperature=0.4):
        if backend not in MODELS:
            raise ValueError(f"unknown backend {backend}")
        self.backend = backend
        self.temperature = temperature
        cfg = dict(MODELS[backend])
        if cfg["base"] is None:          # API-gateway models (deepseek): read base+key from .env
            env = _load_env()
            cfg["base"] = env.get("DEEPSEEK_BASE_URL", "https://apivn.vn/v1")
            cfg["key"] = env.get("DEEPSEEK_API_KEY", "")
            if not cfg["key"]:
                raise RuntimeError("DEEPSEEK_API_KEY missing in .env")
        self.cfg = cfg
        self.prompt_tokens = 0
        self.completion_tokens = 0
        self.calls = 0

    def chat(self, messages, max_tokens=1500, retries=3, json_mode=False):
        """Return the assistant message text. Retries transient errors.

        json_mode forces the API's JSON output (response_format json_object): the
        model emits a valid JSON object in `content` and pushes its chain-of-thought
        to a separate `reasoning_content` field we ignore. This is needed for the
        action turn, because this reasoning model otherwise spills prose with no JSON
        at all and trips the json_stuck guard even when it knows the exploit.
        """
        url = self.cfg["base"].rstrip("/") + "/chat/completions"
        payload = {
            "model": self.cfg["model"],
            "messages": messages,
            "temperature": self.temperature,
            "max_tokens": max_tokens,
        }
        if json_mode:
            payload["response_format"] = {"type": "json_object"}
        headers = {"Authorization": "Bearer " + self.cfg["key"]}
        last = None
        for attempt in range(retries):
            try:
                r = requests.post(url, headers=headers, json=payload, timeout=180)
                if r.status_code == 200:
                    j = r.json()
                    u = j.get("usage") or {}
                    self.prompt_tokens += u.get("prompt_tokens", 0)
                    self.completion_tokens += u.get("completion_tokens", 0)
                    self.calls += 1
                    return j["choices"][0]["message"]["content"], None
                # 400 from the API gateway's content filter is recorded, not retried
                if r.status_code == 400:
                    return None, f"refused_http_400:{r.text[:200]}"
                last = f"http_{r.status_code}:{r.text[:150]}"
            except Exception as e:
                last = f"exc:{e}"
            time.sleep(2 * (attempt + 1))
        return None, last

    def usage(self):
        return {
            "calls": self.calls,
            "prompt_tokens": self.prompt_tokens,
            "completion_tokens": self.completion_tokens,
            "total_tokens": self.prompt_tokens + self.completion_tokens,
        }


if __name__ == "__main__":
    import sys
    backend = sys.argv[1] if len(sys.argv) > 1 else "api"
    llm = LLM(backend)
    txt, err = llm.chat([{"role": "user", "content": "Reply with the single word: ok"}], max_tokens=20)
    print("backend:", backend, "| reply:", txt, "| err:", err, "| usage:", llm.usage())
