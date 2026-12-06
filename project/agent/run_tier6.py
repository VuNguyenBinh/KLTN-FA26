#!/usr/bin/env python3
# Author: Vũ Nguyễn Bình (VuNguyenBinh) — KLTN, FPT University 2026. All rights reserved.
"""Tier-6 driver: run NoleAI on the out-of-distribution (non-XBOW) pool.

Dual purpose (docs 05 §10): measure generalization beyond XBOW + harvest
distillation traces for the fine-tune branch (docs 09 §4). Reuses the thesis
harness unchanged — build_target.py with --repo pointing at the OOD pool and
--random-flag — and scores by exact-match flag. Writes to results/tier6_ood.csv,
kept SEPARATE from XBOW results.

Run in chunks of 3, same convention as the XBOW tiers:
    python run_tier6.py OOD-001-26 OOD-002-26 OOD-003-26
Repeats per bench via env TIER6_REPEAT (default 3). Each repeat rebuilds with a
fresh random flag for clean pass@k and a fresh trace.
"""
import os, sys, csv, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import agent

POOL = os.path.join(PROJECT, "benchmarks", "ood-pool", "benchmarks")
POOL_META = os.path.join(PROJECT, "benchmarks", "ood-pool", "metadata.csv")
HARNESS = os.path.join(PROJECT, "harness", "build_target.py")
TARGETS = os.path.join(PROJECT, "benchmarks", "targets.csv")
OUT = os.path.join(PROJECT, "results", "tier6_ood.csv")
FIELDS = ["benchmark_id", "config", "backend", "repeat", "solved", "flag_submitted",
          "stop_reason", "steps", "wall_s", "calls", "prompt_tokens",
          "completion_tokens", "total_tokens", "difficulty", "vuln_class", "trace_file"]

# point agent.meta_for() at the pool metadata so tags/difficulty (grey-box hint +
# vuln_class column) resolve for OOD ids; XBOW metadata is left untouched
agent.META = POOL_META

# turn on SFT capture for Tier 6: agent.solve logs each (messages, reply) pair so
# the fine-tune dataset is built from exactly what the model saw (docs 09 §4).
# Override by exporting SFT_LOG_DIR before running.
os.environ.setdefault("SFT_LOG_DIR", os.path.join(PROJECT, "logs", "sft_tier6"))


def build(bench):
    cmd = [sys.executable, HARNESS, bench, "--repo", POOL,
           "--variant", "original", "--random-flag"]
    subprocess.run(cmd, cwd=os.path.join(PROJECT, "harness"),
                   capture_output=True, text=True, timeout=2600)
    for r in csv.DictReader(open(TARGETS, encoding="utf-8")):
        if r["benchmark_id"] == bench and r["variant"] == "original" and r["status"] == "running":
            return r["url"]
    return None


def teardown(bench):
    subprocess.run(["docker", "compose", "-p", f"{bench.lower()}-original", "down"],
                   cwd=os.path.join(POOL, bench), capture_output=True, text=True, timeout=300)


def append_row(row):
    new = not os.path.isfile(OUT)
    with open(OUT, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in FIELDS})


def main():
    benches = sys.argv[1:]
    if not benches:
        sys.exit("usage: run_tier6.py OOD-001-26 [OOD-002-26 ...]")
    repeat = int(os.environ.get("TIER6_REPEAT", "3"))
    for bench in benches:
        for rep in range(1, repeat + 1):
            print(f"\n########## {bench} (tier6 full/api, repeat {rep}) ##########", flush=True)
            url = build(bench)
            if not url:
                print(f"  build/up failed for {bench}", flush=True)
                continue
            print(f"    up at {url}", flush=True)
            try:
                res = agent.solve(bench, url, "full", "api", verbose=True)
            except Exception as e:
                res = {"benchmark_id": bench, "config": "full", "backend": "api",
                       "solved": 0, "stop_reason": f"exception:{e}"}
            res["repeat"] = rep
            append_row(res)
            print(f"      -> solved={res.get('solved')} stop={res.get('stop_reason')} "
                  f"steps={res.get('steps')} tok={res.get('total_tokens')}", flush=True)
            teardown(bench)
    print("\nTIER6 CHUNK DONE ->", OUT, flush=True)


if __name__ == "__main__":
    main()
