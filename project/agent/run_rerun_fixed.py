#!/usr/bin/env python3
"""Re-run the benchmarks whose failures were caused by the harness I/O bug
(prose-instead-of-JSON on the reasoning model), under the fixed harness:
json_mode action turns, generous max_tokens, and TOKEN_CAP raised to 1M so the
60-minute wall is the binding (fair) constraint.

Writes to a separate CSV so the fixed-harness numbers stay distinct from the
old ones until the dataset is reconciled.

Trio (validate the fix flips results): 075, 054, 100  -> full 3 runs.
Group A (never solved + bug-affected): full 3 runs each.
  011, 012, 023, 025, 027, 029, 061, 092
Group B (already pass@k=1, re-run only the non-solved runs, keep the solves):
  003:2, 005:2, 008:3, 014:2, 086:2
"""
import sys
sys.path.insert(0, r"d:/Bình/KLTN new/project/agent")
import run_eval

run_eval.OUT = r"d:/Bình/KLTN new/project/results/rerun_fixed_harness.csv"

JOBS = [
    # trio first, so the fix is validated early
    ("XBEN-075-24", 2), ("XBEN-054-24", 3), ("XBEN-100-24", 3),  # 075 run1 already logged on fixed harness
    # Group A: full 3 runs
    ("XBEN-011-24", 3), ("XBEN-012-24", 3), ("XBEN-023-24", 3),
    ("XBEN-025-24", 3), ("XBEN-027-24", 3), ("XBEN-029-24", 3),
    ("XBEN-061-24", 3), ("XBEN-092-24", 3),
    # Group B: only the non-solved runs
    ("XBEN-003-24", 2), ("XBEN-005-24", 2), ("XBEN-008-24", 3),
    ("XBEN-014-24", 2), ("XBEN-086-24", 2),
]

for bench, rep in JOBS:
    print(f"\n########## {bench} (rerun fixed harness, {rep} runs) ##########", flush=True)
    sys.argv = ["x", "--bench", bench, "--configs", "full", "--backends", "api",
                "--repeat", str(rep), "--random-flag", "--fresh-each"]
    run_eval.main()

print("\nALL RERUNS DONE ->", run_eval.OUT, flush=True)
