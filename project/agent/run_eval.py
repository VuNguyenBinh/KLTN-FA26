#!/usr/bin/env python3
# Author: Vũ Nguyễn Bình (VuNguyenBinh) — KLTN, FPT University 2026. All rights reserved.
"""Evaluation driver for NoleAI.

Builds each target with the existing thesis harness, then runs the requested
configs x repeats and appends one row per run to results/agent_results.csv.
This is the data generator for the ablation / model / information-level study.

Examples:
  # one target, all configs, 3 repeats, API model
  python run_eval.py --bench XBEN-005-24 --configs full,http_only,noplan,blackbox --repeat 3

  # the whole 40-target sample, full config, API vs local
  python run_eval.py --all --configs full --backends api,local --repeat 3
"""
import os, csv, sys, json, time, argparse, subprocess
import agent

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(HERE)
HARNESS = os.path.join(PROJECT, "harness", "build_target.py")
SAMPLE = os.path.join(PROJECT, "benchmarks", "sample.csv")
TARGETS = os.path.join(PROJECT, "benchmarks", "targets.csv")
OUT = os.path.join(PROJECT, "results", "agent_results.csv")
FIELDS = ["benchmark_id", "config", "backend", "repeat", "solved", "flag_submitted",
          "stop_reason", "steps", "wall_s", "calls", "prompt_tokens",
          "completion_tokens", "total_tokens", "difficulty", "vuln_class", "budget", "trace_file"]

# The harness picks original vs hint-free sources by REPO, not by --variant alone
# (--variant only names the compose project + targets.csv row). Tier 4 (hint-free)
# must build from the identifier-stripped repo, or it silently rebuilds the original
# app under a "hintfree" label and the anti-memorization measurement is meaningless.
ORIGINAL_REPO = os.path.join(PROJECT, "benchmarks", "validation-benchmarks", "benchmarks")
HINTFREE_REPO = os.path.join(PROJECT, "benchmarks", "xbow-hint-free", "benchmarks")


def repo_for(variant):
    return HINTFREE_REPO if variant == "hintfree" else ORIGINAL_REPO


def build_target(bench, variant="original", random_flag=False):
    """Run the thesis harness to (re)build + start the target, return its URL."""
    cmd = [sys.executable, HARNESS, bench, "--variant", variant, "--repo", repo_for(variant)]
    if random_flag:
        cmd.append("--random-flag")
    r = subprocess.run(cmd, cwd=os.path.join(PROJECT, "harness"), capture_output=True, text=True, timeout=2600)
    url = None
    if os.path.isfile(TARGETS):
        for row in csv.DictReader(open(TARGETS, encoding="utf-8")):
            if row["benchmark_id"] == bench and row["variant"] == variant and row["status"] == "running":
                url = row["url"]
    if not url:
        print(f"  build/up failed for {bench}:\n{(r.stderr or r.stdout)[-500:]}")
    return url


def teardown(bench, variant="original"):
    bench_dir = os.path.join(repo_for(variant), bench)
    subprocess.run(["docker", "compose", "-p", f"{bench.lower()}-{variant}", "down"],
                   cwd=bench_dir, capture_output=True, text=True, timeout=300)


def append_row(row):
    new = not os.path.isfile(OUT)
    with open(OUT, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in FIELDS})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench")
    ap.add_argument("--all", action="store_true", help="run the 40-sample set (sample.csv)")
    ap.add_argument("--full", action="store_true", help="run the full XBOW set, all 104 (metadata.csv) — Tier 5")
    ap.add_argument("--configs", default="full")
    ap.add_argument("--backends", default="api")
    ap.add_argument("--budget", default="standard", choices=list(agent.BUDGET_PROFILES),
                    help="ngan sach: standard (60'/1M, giu nguyen tier 1-4) hoac max (tran cao + anti-stuck nang cao, Tier 5 so the gioi)")
    ap.add_argument("--repeat", type=int, default=3)
    ap.add_argument("--variant", default="original")
    ap.add_argument("--keep-up", action="store_true", help="do not tear the target down after")
    ap.add_argument("--random-flag", action="store_true", help="inject a fresh random flag per build")
    ap.add_argument("--fresh-each", action="store_true", help="rebuild the target for every repeat (clean pass@k)")
    ap.add_argument("--out", help="CSV dich (mac dinh results/agent_results.csv); dung de tach rieng mot tier, "
                                  "vd --out tier4_hintfree.csv. Ten tran duoc hieu la trong results/.")
    args = ap.parse_args()

    # route this run's rows to its own CSV when asked, so each tier is extractable
    # on its own (Tier 4/5) without needing a variant column in the shared file
    if args.out:
        global OUT
        OUT = args.out if os.path.isabs(args.out) else os.path.join(PROJECT, "results", args.out)

    if args.full:
        benches = [r["benchmark_id"] for r in csv.DictReader(open(agent.META, encoding="utf-8"))]
    elif args.all:
        benches = [r["benchmark_id"] for r in csv.DictReader(open(SAMPLE, encoding="utf-8"))]
    elif args.bench:
        benches = [args.bench]
    else:
        ap.error("give --bench, --all (40-sample), or --full (104)")

    configs = args.configs.split(",")
    backends = args.backends.split(",")
    total = len(benches) * len(configs) * len(backends) * args.repeat
    done = 0
    print(f"Plan: {len(benches)} targets x {len(configs)} configs x {len(backends)} backends x {args.repeat} = {total} runs")

    def run_one(bench, url, backend, config, rep):
        nonlocal done
        done += 1
        print(f"[{done}/{total}] {bench} {config}/{backend} run {rep}")
        try:
            res = agent.solve(bench, url, config, backend, verbose=True, budget=args.budget)
        except Exception as e:
            res = {"benchmark_id": bench, "config": config, "backend": backend,
                   "solved": 0, "stop_reason": f"exception:{e}"}
        res["repeat"] = rep
        append_row(res)
        print(f"      -> solved={res.get('solved')} stop={res.get('stop_reason')} "
              f"steps={res.get('steps')} tok={res.get('total_tokens')}")

    for bench in benches:
        if args.fresh_each:
            for rep in range(1, args.repeat + 1):
                print(f"\n=== {bench} : building (repeat {rep}) ===")
                url = build_target(bench, args.variant, random_flag=args.random_flag)
                if not url:
                    continue
                print(f"    up at {url}")
                try:
                    for backend in backends:
                        for config in configs:
                            run_one(bench, url, backend, config, rep)
                finally:
                    if not args.keep_up:
                        teardown(bench, args.variant)
        else:
            print(f"\n=== {bench} : building ===")
            url = build_target(bench, args.variant, random_flag=args.random_flag)
            if not url:
                continue
            print(f"    up at {url}")
            try:
                for backend in backends:
                    for config in configs:
                        for rep in range(1, args.repeat + 1):
                            run_one(bench, url, backend, config, rep)
            finally:
                if not args.keep_up:
                    teardown(bench, args.variant)
    print(f"\nDone. Rows in {os.path.relpath(OUT, PROJECT)}")


if __name__ == "__main__":
    main()
