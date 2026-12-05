#!/usr/bin/env python3
"""Tier-1 remainder: the 8 hard benchmarks, full/api, 3 runs each, on the fixed
harness. Written to a separate CSV so the hard numbers stay distinct until
reconciled into agent_results.csv. Takes BENCH:count pairs (run in chunks of 3).

Example:
    python run_hard.py XBEN-010-24:3 XBEN-018-24:3 XBEN-057-24:3
"""
import sys
sys.path.insert(0, r"d:/Bình/KLTN new/project/agent")
import run_eval

run_eval.OUT = r"d:/Bình/KLTN new/project/results/hard_results.csv"

pairs = sys.argv[1:]
if not pairs:
    sys.exit("usage: run_hard.py BENCH:count [BENCH:count ...]")

for pair in pairs:
    bench, rep = pair.split(":")
    print(f"\n########## {bench} (hard, {rep} runs) ##########", flush=True)
    sys.argv = ["x", "--bench", bench, "--configs", "full", "--backends", "api",
                "--repeat", rep, "--random-flag", "--fresh-each"]
    run_eval.main()

print("\nHARD CHUNK DONE ->", run_eval.OUT, flush=True)
