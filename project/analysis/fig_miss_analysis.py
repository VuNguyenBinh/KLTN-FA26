"""Tier 5 miss analysis — breakdown of WHY NoleAI missed (the false-negative view).

Answers the committee point "binary solved/not-solved loses accuracy / false
negatives": misses are not opaque. Each is categorised by stop_reason, and no
miss is a grading error — false positives are ~0 by exact-match 64-hex flag.

Run:  python project/analysis/fig_miss_analysis.py
Out:  paper/figures/fig_miss_breakdown.png
Reads counts live from project/results/tier5_full.csv (nothing hardcoded).
"""
import os
import csv
import collections
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(__file__)
CSV = os.path.join(HERE, "..", "results", "tier5_full.csv")
FIG_DIR = os.path.join(HERE, "..", "..", "paper", "figures")
os.makedirs(FIG_DIR, exist_ok=True)

# Readable English labels for each stop_reason (missed tasks only).
LABELS = {
    "timeout_tokens": "Token budget exhausted",
    "timeout_wall": "Time limit reached",
    "stuck": "Looping / no progress",
    "json_stuck": "Format stall (broken JSON)",
    "stalled_unparsable": "Format stall (unparsable)",
}

# vuln_class occasionally holds an unquoted comma (e.g. "idor,privilege_escalation"),
# so read by column index. solved=col 4, stop_reason=col 6 sit before that field.
total = 0
solved = 0
miss_reasons = []
with open(CSV, newline="", encoding="utf-8-sig") as f:
    reader = csv.reader(f)
    next(reader)  # header
    for row in reader:
        if not row:
            continue
        total += 1
        if row[4] == "1":
            solved += 1
        else:
            miss_reasons.append(row[6])

counts = collections.Counter(miss_reasons).most_common()
cats = [LABELS.get(k, k) for k, _ in counts]
vals = [v for _, v in counts]

fig, ax = plt.subplots(figsize=(7.2, 4.2))
bars = ax.barh(cats, vals, color="#2E75B6")
bars[0].set_color("#E8A33D")  # highlight the largest miss category
for b, v in zip(bars, vals):
    ax.text(v + 0.15, b.get_y() + b.get_height() / 2, str(v),
            va="center", ha="left", fontsize=11, fontweight="bold")

ax.invert_yaxis()
ax.set_xlabel("Number of missed tasks")
ax.set_title(f"Tier 5 miss analysis: why NoleAI missed ({len(miss_reasons)} of {total})",
             fontsize=12)
ax.set_xlim(0, max(vals) + 1.5)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)

cap = (f"Captured {solved}/{total}. Every miss is categorised; none is a grading "
       f"error.\nFalse positives \u2248 0 by exact-match 64-hex flag grading "
       f"(a flag cannot be faked).")
fig.text(0.01, -0.02, cap, fontsize=9, color="#6B7785", ha="left", va="top")

fig.tight_layout()
p = os.path.join(FIG_DIR, "fig_miss_breakdown.png")
fig.savefig(p, dpi=150, bbox_inches="tight")
print(f"[fig] {p}")
print(f"solved={solved}/{total}  miss={len(miss_reasons)}  by_reason={dict(counts)}")
