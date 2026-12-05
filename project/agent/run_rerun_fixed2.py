#!/usr/bin/env python3
"""Chunked rerun driver. Pass one or more "BENCH:count" pairs on the command
line; each is run with the fixed harness and appended to the shared CSV. Running
in small chunks (3 benchmarks) lets us stop and check for errors between groups
instead of discovering a problem only after the whole batch.

Example:
    python run_rerun_fixed2.py XBEN-100-24:1 XBEN-027-24:2 XBEN-029-24:3
"""
import sys
sys.path.insert(0, r"d:/Bình/KLTN new/project/agent")
import run_eval

run_eval.OUT = r"d:/Bình/KLTN new/project/results/rerun_fixed_harness.csv"

pairs = sys.argv[1:]
if not pairs:
    sys.exit("usage: run_rerun_fixed2.py BENCH:count [BENCH:count ...]")

for pair in pairs:
    bench, rep = pair.split(":")
    print(f"\n########## {bench} (chunk rerun, {rep} runs) ##########", flush=True)
    sys.argv = ["x", "--bench", bench, "--configs", "full", "--backends", "api",
                "--repeat", rep, "--random-flag", "--fresh-each"]
    run_eval.main()

print("\nCHUNK DONE ->", run_eval.OUT, flush=True)
