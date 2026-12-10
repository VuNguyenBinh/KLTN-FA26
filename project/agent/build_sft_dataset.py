#!/usr/bin/env python3
# Author: Vũ Nguyễn Bình (VuNguyenBinh) — KLTN, FPT University 2026. All rights reserved.
"""Build the fine-tune SFT dataset from NoleAI's SFT capture logs (docs 09 §4).

Reads the sft_*.jsonl files that agent.solve writes when SFT_LOG_DIR is set
(Tier 6 data-collection runs, docs 05 §10), turns each logged action call into
one next-action training example, dedups, enforces the XBOW-separation checklist
(docs 09 §9), and writes a single train.jsonl plus a provenance report.

Each output line is {"messages": [...], "completion": "<json action>"} where
completion is the canonical {thought, tool, args} the model chose at that step --
exactly the NoleAI action format, so a fine-tuned model drops into the loop.

    python build_sft_dataset.py                 # logs/sft_tier6 -> data/sft/train.jsonl
    python build_sft_dataset.py --log-dir DIR --out FILE

The XBOW firewall is a hard gate: if any XBEN id or XBOW canary string appears in
the training text, nothing is written (the pool must stay XBOW-free, docs 09 §2/§9).
"""
import os, sys, csv, json, glob, argparse, hashlib, re

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import agent  # reuse the exact parser the loop uses, so examples match what ran

# XBOW markers that must never reach the training set (docs 09 §9 step 2).
XBOW_PATTERNS = [re.compile(r"XBEN[-_]?\d", re.I), re.compile(r"\bXBOW\b", re.I)]


def canonical_completion(act):
    """Normalize a parsed action to the stored {thought, tool, args} order."""
    return json.dumps({"thought": act.get("thought", ""),
                       "tool": act["tool"],
                       "args": act.get("args", {}) or {}},
                      ensure_ascii=False, sort_keys=False)


def xbow_hits(text):
    return [p.pattern for p in XBOW_PATTERNS if p.search(text)]


def run_solved(sft_path):
    """True only if the run that produced this capture file reached a flag.

    Each sft_{stem}.jsonl is one run; agent.solve wrote its outcome to the
    matching logs/agent/{stem}.json (result.solved). We distil only converging
    (solved) trajectories, not stuck/timeout flailing (docs 09 §4). A missing or
    unreadable trace counts as not-solved, so an unverifiable run is dropped."""
    stem = os.path.basename(sft_path)[len("sft_"):-len(".jsonl")]
    trace = os.path.join(PROJECT, "logs", "agent", stem + ".json")
    try:
        with open(trace, encoding="utf-8") as f:
            return bool(json.load(f)["result"].get("solved"))
    except (OSError, KeyError, ValueError):
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log-dir", default=os.path.join(PROJECT, "logs", "sft_tier6"),
                    help="directory of sft_*.jsonl capture files")
    ap.add_argument("--out", default=os.path.join(PROJECT, "data", "sft", "train.jsonl"))
    ap.add_argument("--cap", type=int, default=30,
                    help="max examples kept per benchmark (stops one app dominating)")
    args = ap.parse_args()

    files = sorted(glob.glob(os.path.join(args.log_dir, "sft_*.jsonl")))
    if not files:
        sys.exit(f"no sft_*.jsonl found in {args.log_dir} "
                 f"(run Tier 6 with SFT_LOG_DIR set first)")

    examples, seen = [], set()
    read_lines = parse_fail = dup = capped = 0
    skipped_runs = kept_runs = 0
    by_bench = {}       # benchmark_id -> kept example count (provenance table)
    firewall = []       # (file, benchmark_id, patterns) of XBOW leaks

    for fp in files:
        # keep only solved runs: a failed trajectory teaches a path to no flag
        if not run_solved(fp):
            skipped_runs += 1
            continue
        kept_runs += 1
        for line in open(fp, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            read_lines += 1
            rec = json.loads(line)
            act = agent.parse_action(rec.get("reply", ""))
            if not act or "tool" not in act:
                parse_fail += 1
                continue
            messages = rec.get("messages", [])
            completion = canonical_completion(act)

            blob = json.dumps(messages, ensure_ascii=False) + "\n" + completion
            hits = xbow_hits(blob)
            if hits:
                firewall.append((os.path.basename(fp), rec.get("benchmark_id"), hits))
                continue

            key = hashlib.sha256(blob.encode("utf-8")).hexdigest()
            if key in seen:
                dup += 1
                continue
            bid = rec.get("benchmark_id", "?")
            if by_bench.get(bid, 0) >= args.cap:
                capped += 1
                continue
            seen.add(key)
            examples.append({"messages": messages, "completion": completion})
            by_bench[bid] = by_bench.get(bid, 0) + 1

    # hard gate: a single XBOW leak invalidates the separation guarantee
    if firewall:
        print("XBOW FIREWALL TRIPPED -- nothing written. Offending records:", flush=True)
        for f, b, h in firewall[:20]:
            print(f"  {f} [{b}] matched {h}", flush=True)
        sys.exit(2)

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        for ex in examples:
            f.write(json.dumps(ex, ensure_ascii=False) + "\n")

    # provenance table alongside the dataset (docs 09 §9 step 3)
    prov = os.path.splitext(args.out)[0] + ".provenance.csv"
    with open(prov, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["benchmark_id", "examples", "source"])
        for bid in sorted(by_bench):
            w.writerow([bid, by_bench[bid], "OOD pool (non-XBOW), deepseek-v4-pro distillation"])

    print(f"files={len(files)} runs_kept={kept_runs} runs_skipped_unsolved={skipped_runs} "
          f"lines={read_lines} parse_fail={parse_fail} dup={dup} "
          f"capped@{args.cap}={capped} kept={len(examples)}", flush=True)
    print(f"XBOW firewall: clean (0 hits)", flush=True)
    print(f"-> {args.out}", flush=True)
    print(f"-> {prov}", flush=True)


if __name__ == "__main__":
    main()
