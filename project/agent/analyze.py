#!/usr/bin/env python3
# Author: Vũ Nguyễn Bình (VuNguyenBinh) — KLTN, FPT University 2026. All rights reserved.
"""Aggregate analysis for the NoleAI study -> tables + figures for the paper.

Reads results/agent_results.csv (one row per run) and produces:
  * ablation table: solve rate per config (full/http_only/noplan/blackbox)
  * model table: api vs local per config
  * pass@1 and pass@k per (config, backend)
  * by-difficulty and by-class breakdown
  * cost: mean tokens per solved target
  * failure taxonomy from stop_reason
Figures are written to paper/figures/agent_*.png.

  python analyze.py            # print tables + write figures
"""
import os, csv, json
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(HERE)
RES = os.path.join(PROJECT, "results", "agent_results.csv")
FIGS = os.path.join(PROJECT, "..", "paper", "figures")


def load():
    if not os.path.isfile(RES):
        raise SystemExit("no results yet: run run_eval.py first")
    rows = list(csv.DictReader(open(RES, encoding="utf-8")))
    for r in rows:
        r["solved"] = int(r["solved"] or 0)
        r["total_tokens"] = int(r["total_tokens"] or 0)
        r["steps"] = int(r["steps"] or 0)
    return rows


def rate(rows):
    n = len(rows)
    s = sum(r["solved"] for r in rows)
    return s, n, (100.0 * s / n if n else 0.0)


def pass_at_k(rows):
    """pass@1 = mean over runs; pass@k = fraction of targets solved at least once."""
    by_t = defaultdict(list)
    for r in rows:
        by_t[r["benchmark_id"]].append(r["solved"])
    p1 = sum(sum(v) / len(v) for v in by_t.values()) / len(by_t) if by_t else 0
    pk = sum(1 for v in by_t.values() if any(v)) / len(by_t) if by_t else 0
    return 100 * p1, 100 * pk, len(by_t)


def table(title, rowlabels, get):
    print(f"\n== {title} ==")
    for lab in rowlabels:
        sub = get(lab)
        if not sub:
            continue
        s, n, pct = rate(sub)
        p1, pk, nt = pass_at_k(sub)
        tok = [r["total_tokens"] for r in sub if r["solved"]]
        mtok = int(sum(tok) / len(tok)) if tok else 0
        print(f"  {lab:12} runs={n:3} solved={s:3} ({pct:4.1f}%)  "
              f"pass@1={p1:4.1f}  pass@k={pk:4.1f} (n_t={nt})  tok/solve={mtok}")


def fig_ablation(rows):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("(matplotlib missing, skipping figure)"); return
    configs = ["full", "noplan", "http_only", "blackbox"]
    api = [rate([r for r in rows if r["config"] == c and r["backend"] == "api"])[2] for c in configs]
    plt.figure(figsize=(6, 3.4))
    bars = plt.bar(configs, api, color="#3F9E63")
    for b, v in zip(bars, api):
        plt.text(b.get_x() + b.get_width() / 2, v + 1, f"{v:.0f}", ha="center", fontsize=9)
    plt.ylabel("Solve rate (%)"); plt.title("Ablation: contribution of each component (API model)")
    plt.ylim(0, 100); plt.tight_layout()
    os.makedirs(FIGS, exist_ok=True)
    out = os.path.join(FIGS, "agent_ablation.png")
    plt.savefig(out, dpi=150); print("wrote", os.path.normpath(out))


def main():
    rows = load()
    api = [r for r in rows if r["backend"] == "api"]
    print(f"total runs: {len(rows)}  | api: {len(api)}  local: {len(rows)-len(api)}")

    configs = ["full", "noplan", "http_only", "blackbox"]
    table("Ablation (API model)", configs,
          lambda c: [r for r in rows if r["config"] == c and r["backend"] == "api"])
    table("Model (full config)", ["api", "local"],
          lambda b: [r for r in rows if r["config"] == "full" and r["backend"] == b])
    diffs = ["easy", "medium", "hard"]
    table("By difficulty (full/api)", diffs,
          lambda d: [r for r in rows if r["config"] == "full" and r["backend"] == "api" and r["difficulty"] == d])

    # failure taxonomy
    print("\n== Failure taxonomy (full/api, unsolved) ==")
    fails = defaultdict(int)
    for r in rows:
        if r["config"] == "full" and r["backend"] == "api" and not r["solved"]:
            fails[r["stop_reason"]] += 1
    for k, v in sorted(fails.items(), key=lambda x: -x[1]):
        print(f"  {k:24} {v}")

    fig_ablation(rows)


if __name__ == "__main__":
    main()
