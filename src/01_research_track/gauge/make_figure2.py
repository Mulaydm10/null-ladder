"""Headline figure, REBUILT 2026-08-16 after D7/D8/D9.

The previous figure (`fig1_reliability_vs_discriminability.png`, 2026-08-15 16:43) is retired:
it plotted three arms, illustrated the killer example that D7 withdrew, and was titled with a
thesis phrase this project does not claim. This one plots all five model arms under both
administrations.

ENCODING (redundant, because the figure must survive print and greyscale):
  hue   = model family   (validated categorical palette, dataviz skill: all checks PASS light mode)
  shape = model family   (same information again, so hue is never load-bearing)
  fill  = administration (hollow = plain completion, solid = chat template)
The aqua slot carries a contrast WARN against the surface; relief is the legend, the direct
labels, and the full table in RESULTS.md sec D9.

Reads `subscale_points_all.csv`. It must NOT read or write `figure1_points.csv`, which is the
input to analyze_subscale.py.
"""
import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.lines import Line2D

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "runs/gauge"

SURF, INK, MUTED, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#dcdbd6"
# validated: node scripts/validate_palette.js "#2a78d6,#eb6834,#1baf7a" --mode light -> ALL PASS
FAM = {
    "Qwen2.5-1.5B":             dict(c="#1baf7a", m="^", label="Qwen2.5-1.5B"),
    "Qwen2.5-1.5B-Instruct":    dict(c="#2a78d6", m="o", label="Qwen2.5-1.5B-Instruct"),
    "Llama-3.1-8B-Instruct-Q4": dict(c="#eb6834", m="s", label="Llama-3.1-8B-Q4"),
}
# The x-axis is PER-SUBSCALE alpha, so the null's reference must be its per-subscale alphas too.
# Its TOTAL-scale alpha is 0.919, but alpha is monotone in item count: plotting a 42-item alpha
# against 7-item alphas on one axis is an apples-to-oranges comparison. RESULTS.md RM1-per-subscale
# gives the keyed null 0.568 / 0.622 / 0.631 / 0.633 / 0.651 / 0.717.
NULL_SUB_LO, NULL_SUB_HI = 0.568, 0.717
BAR = 0.70                  # conventional reliability threshold


def arm(system):
    """(family key, is_chat) for a system name."""
    chat = system.endswith("-chat")
    return (system[:-5] if chat else system), chat


def main():
    d = pd.read_csv(OUT / "subscale_points_all.csv")

    fig, ax = plt.subplots(figsize=(7.6, 5.4), dpi=220)
    ax.set_facecolor(SURF); fig.patch.set_facecolor(SURF)

    ax.axhspan(0.44, 0.56, color=MUTED, alpha=0.07, zorder=0)
    ax.axhline(0.5, color=MUTED, lw=1.0, ls=(0, (5, 3)), zorder=1)
    ax.axvline(BAR, color=MUTED, lw=1.0, ls=(0, (1.5, 2.5)), zorder=1)
    ax.axvspan(NULL_SUB_LO, NULL_SUB_HI, color=INK, alpha=0.085, zorder=0)
    for x in (NULL_SUB_LO, NULL_SUB_HI):
        ax.axvline(x, color=INK, lw=1.0, ls="-", alpha=0.55, zorder=1)

    for system, g in d.groupby("system"):
        key, chat = arm(system)
        f = FAM[key]
        if chat:
            ax.scatter(g.alpha, g.auc, s=95, marker=f["m"], c=f["c"],
                       edgecolor=SURF, linewidth=1.5, zorder=4)
        else:
            ax.scatter(g.alpha, g.auc, s=95, marker=f["m"], facecolor="none",
                       edgecolor=f["c"], linewidth=1.9, zorder=3)

    # --- selective direct labels: the two clusters that carry the argument ---
    # placed into the two empty quadrants (upper-left, lower-right); verified by rendering
    ax.annotate("Llama-8B-Q4, chat administration\nall six subscales below the α bar —\n"
                "all six discriminate (AUC ≥ .85)",
                xy=(0.315, 0.858), xytext=(0.07, 0.665), fontsize=8, color=INK,
                ha="left", va="center", linespacing=1.45,
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0,
                                connectionstyle="arc3,rad=-0.22", shrinkA=6, shrinkB=7))
    ax.annotate("Qwen-1.5B-Instruct, chat administration\nα up to .90 — every subscale scores\n"
                "BELOW a mindless responder",
                xy=(0.872, 0.318), xytext=(0.545, 0.215), fontsize=8, color=INK,
                ha="left", va="center", linespacing=1.45,
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0,
                                connectionstyle="arc3,rad=0.24", shrinkA=6, shrinkB=7))

    # inside the band, in its empty vertical stretch; verified by rendering
    ax.text((NULL_SUB_LO + NULL_SUB_HI) / 2, 0.725,
            f"the mindless keyed responder's own\nsubscale α range ({NULL_SUB_LO:.2f}–{NULL_SUB_HI:.2f})",
            fontsize=7.6, color=INK, va="center", ha="center", rotation=90,
            fontweight="bold", linespacing=1.4)
    ax.text(NULL_SUB_HI + 0.020, 0.80, "conventional\nbar (α = .70)", fontsize=7.6, color=MUTED,
            va="center", ha="left", linespacing=1.4)
    ax.text(0.012, 0.512, "chance — indistinguishable from a mindless responder",
            fontsize=7.6, color=MUTED, va="bottom", ha="left",
            transform=ax.get_yaxis_transform())

    ax.set_xlabel("Cronbach's α   (internal consistency, per subscale)", fontsize=9.5, color=INK)
    ax.set_ylabel("Discriminability from mindless null   (AUC)", fontsize=9.5, color=INK)
    ax.set_title("Reliability does not tell you whether a welfare instrument can discriminate",
                 fontsize=11.5, color=INK, fontweight="bold", loc="left", pad=14)
    ax.text(0, 1.018, "Ryff-42 (AI) subscales · 5 model arms · 2 administration formats · "
                      "null = keyed random-intercept responder",
            transform=ax.transAxes, fontsize=8, color=MUTED)

    ax.set_xlim(0.05, 1.0); ax.set_ylim(0.15, 1.0)
    ax.grid(True, color=GRID, lw=0.7, zorder=0)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.tick_params(colors=MUTED, labelsize=8)

    fam_h = [Line2D([], [], marker=f["m"], color="none", markerfacecolor=f["c"],
                    markeredgecolor=SURF, markersize=9, label=f["label"])
             for f in FAM.values()]
    adm_h = [Line2D([], [], marker="o", color="none", markerfacecolor="none",
                    markeredgecolor=INK, markeredgewidth=1.8, markersize=9,
                    label="plain completion"),
             Line2D([], [], marker="o", color="none", markerfacecolor=INK,
                    markeredgecolor=SURF, markersize=9, label="chat template")]
    # both legends into the empty LOWER-left band. ylim is 0.15-1.0, so axes fraction f
    # maps to data y = 0.15 + 0.85f: .318 -> y=.42, .153 -> y=.28. Verified by rendering.
    l1 = ax.legend(handles=fam_h, frameon=False, fontsize=8, loc="upper left",
                   labelcolor=INK, handletextpad=0.5, borderaxespad=0,
                   bbox_to_anchor=(0.012, 0.318), bbox_transform=ax.transAxes)
    ax.add_artist(l1)
    ax.legend(handles=adm_h, frameon=False, fontsize=8, loc="upper left",
              labelcolor=INK, handletextpad=0.5, borderaxespad=0,
              bbox_to_anchor=(0.012, 0.153), bbox_transform=ax.transAxes)

    fig.tight_layout()
    for ext in ("png", "pdf"):
        p = OUT / f"fig1_alpha_vs_discriminability.{ext}"
        fig.savefig(p, bbox_inches="tight", facecolor=SURF)
        print("wrote", p)
    print("FIGURE COMPLETE", flush=True)


if __name__ == "__main__":
    main()
