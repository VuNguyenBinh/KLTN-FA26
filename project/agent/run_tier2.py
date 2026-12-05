#!/usr/bin/env python3
"""Tier-2 ablation: the 12 shared benchmarks, 3 ablation configs x 2 runs each,
api backend, on the fixed harness. full/api is NOT re-run here (taken from Tier 1).
Written to a separate CSV so ablation rows stay distinct until reconciled into
agent_results.csv. Takes bench IDs (run in chunks of 3).

Example:
    python run_tier2.py XBEN-005-24 XBEN-006-24 XBEN-011-24
"""
import sys
sys.path.insert(0, r"d:/Bình/KLTN new/project/agent")
import run_eval

run_eval.OUT = r"d:/Bình/KLTN new/project/results/tier2_results.csv"

benches = sys.argv[1:]
if not benches:
    sys.exit("usage: run_tier2.py BENCH [BENCH ...]")

for bench in benches:
    print(f"\n########## {bench} (tier2 ablation: noplan/http_only/blackbox x2) ##########", flush=True)
    sys.argv = ["x", "--bench", bench, "--configs", "noplan,http_only,blackbox",
                "--backends", "api", "--repeat", "2", "--random-flag", "--fresh-each"]
    run_eval.main()

print("\nTIER2 CHUNK DONE ->", run_eval.OUT, flush=True)
