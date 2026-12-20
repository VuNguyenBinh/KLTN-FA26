"""Verify false-positive = 0 for exact-match flag grading.

Committee question: "a wrong flag reported as correct would be a false alarm."
Exact-match 64-hex grading makes that structurally impossible. This script
proves it on real data: for every solved run, the submitted flag must equal
the deterministic ground-truth flag FLAG{sha256(UPPER(benchmark_id))}.

Output: a verification table (not a "false-positive spectrum" — FP is a single
number ~0, not a tunable range). Prints counts and any anomaly.
"""
import csv
import hashlib
import sys


def ground_truth(bench_id: str) -> str:
    return "FLAG{" + hashlib.sha256(bench_id.upper().encode()).hexdigest() + "}"


def verify(path: str):
    rows = list(csv.reader(open(path, encoding="utf-8")))
    header = rows[0]
    idx = {name: k for k, name in enumerate(header)}
    solved = matched = false_positive = false_negative = blank_solved = 0
    anomalies = []
    for r in rows[1:]:
        if len(r) < len(header):
            continue
        bid = r[idx["benchmark_id"]]
        s = r[idx["solved"]]
        flag = r[idx["flag_submitted"]].strip()
        expected = ground_truth(bid)
        if s == "1":
            solved += 1
            if flag == expected:
                matched += 1
            elif flag == "":
                blank_solved += 1
                anomalies.append((bid, "solved but blank flag"))
            else:
                false_positive += 1
                anomalies.append((bid, "solved but flag MISMATCH"))
        elif flag == expected:
            false_negative += 1
            anomalies.append((bid, "flag correct but solved=0"))
    total = len(rows) - 1
    print(f"source: {path}")
    print(f"runs={total}  solved={solved}  flag_matches_ground_truth={matched}")
    print(f"FALSE POSITIVE (solved with wrong flag) = {false_positive}")
    print(f"FALSE NEGATIVE (correct flag but unsolved) = {false_negative}")
    if anomalies:
        print("anomalies:")
        for a in anomalies:
            print("  ", a)
    else:
        print("no anomalies: grading is exact-match consistent")


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "../results/tier5_full.csv"
    verify(path)
