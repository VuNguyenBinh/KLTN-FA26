# XAgent — Autonomous CTF-benchmark solver (KLTN)

Academic evaluation harness for a graduation thesis. It drives an LLM through a
read-eval loop to **capture the flag of a single XBOW CTF web app that the thesis
harness has already built and started on `localhost`**. It is a measurement tool
for a controlled benchmark study, not a general-purpose offensive tool.

## Scope and safety boundary (fixed by code)
- The agent may only reach the one target URL passed on the command line, which is
  always `http://localhost:<port>` or `http://127.0.0.1:<port>` of a container the
  thesis harness built. A guard rejects any other host.
- Every action runs inside a disposable attacker container with **no volume mounts**,
  so benchmark source, metadata and the ground-truth flag cannot be read from disk —
  a correct flag can only come from exercising the live target.
- The run stops the moment a string matching the benchmark flag format is seen, or
  when the budget (steps / wall-clock / tokens) is spent. No persistence, no second
  target, nothing outside the loop.

## Why it exists
Replaces the human-operated assistant arm with an agent that runs the whole loop by
itself, so every target can be run repeatedly and the design can be ablated
(tools on/off, planner on/off, grey-box vs black-box, API vs local model).

## Layout
- `llm.py`      — model abstraction (DeepSeek via APIVN, qwen2.5 via Ollama)
- `sandbox.py`  — runs one action in the attacker container, target-scoped
- `agent.py`    — the solve loop, budget, flag check, JSON trace
- `run_eval.py` — build target, run N configs x K repeats, write agent_results.csv
- `report.py`   — per-run report (vuln-class reasoning + timeline) to PDF/Markdown
- `analyze.py`  — aggregate tables/figures for the paper
