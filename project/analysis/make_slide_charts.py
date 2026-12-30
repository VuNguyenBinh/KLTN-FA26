"""Regenerate the two slide/paper bar charts from the finalized numbers.

Outputs (paper/figures/):
  - fig_spectrum.png      : 3-arm coverage on the shared 40-task set
  - fig_tier3_models.png  : Tier-3 same agent, three backends, 40 tasks

Numbers are the finalized Tier-1 random-flag figures (deepseek/NoleAI = 29/40).
Run:  python project/analysis/make_slide_charts.py
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FIG_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "paper", "figures")

BG, BLUE, TEAL, DARK, GRID, CAPTION = (
    "#F2F5F6", "#2E6E8E", "#15B8A6", "#0E3B43", "#D9DEE2", "#2E6E8E")

plt.rcParams.update({"font.family": "DejaVu Sans",
                     "figure.facecolor": BG, "axes.facecolor": BG})


def bar_chart(path, labels, values, colors, ylabel, caption,
              ymax=40, yticks=(0, 10, 20, 30, 40)):
    fig, ax = plt.subplots(figsize=(9.55, 5.9))
    fig.subplots_adjust(left=0.11, right=0.97, top=0.95, bottom=0.20)
    x = range(len(values))
    ax.bar(x, values, width=0.62, color=colors, zorder=3)
    for xi, v in zip(x, values):
        ax.text(xi, v + ymax * 0.012, str(v), ha="center", va="bottom",
                fontsize=19, fontweight="bold", color=DARK, zorder=4)
    ax.set_ylim(0, ymax)
    ax.set_yticks(list(yticks))
    ax.set_yticklabels([str(t) for t in yticks], fontsize=13, color=DARK)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=15, color=DARK)
    ax.set_ylabel(ylabel, fontsize=15, color=DARK)
    ax.yaxis.grid(True, color=GRID, linewidth=1.0, zorder=0)
    ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color(GRID)
    ax.tick_params(length=0)
    fig.text(0.5, 0.045, caption, ha="center", fontsize=13.5, color=CAPTION)
    fig.savefig(path, dpi=100)
    plt.close(fig)
    print("wrote", os.path.normpath(path))


if __name__ == "__main__":
    bar_chart(
        os.path.join(FIG_DIR, "fig_spectrum.png"),
        ["Manual\n(human + non-AI tools)", "NoleAI\n(autonomous AI)",
         "Hybrid\n(human + AI tools)"],
        [22, 29, 36], [BLUE, TEAL, DARK],
        "Challenges solved (of 40)",
        "Same 40 challenges. Division of labor, not a score race.")
    bar_chart(
        os.path.join(FIG_DIR, "fig_tier3_models.png"),
        ["deepseek-v4-pro\n(API)", "qwen2.5:7b\n(base, local)",
         "qwen-pentest-ft\n(fine-tuned)"],
        [29, 0, 1], [TEAL, TEAL, DARK],
        "Challenges solved (of 40)",
        "Same agent and harness, same 40 benchmarks.")
