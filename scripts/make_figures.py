"""Draw all figures: python scripts/make_figures.py. Output: figures/*.svg, *.png."""

from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt

import youthlifestyle as ys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
BLUE, ORANGE = "#257de0", "#e0601f"
INK, MUTED, GREY = "#191919", "#666666", "#a3a3a3"
mpl.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.titlesize": 9.5, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "axes.edgecolor": "#c2c2c2", "axes.labelcolor": INK,
    "text.color": INK, "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": "#e7e7e7", "grid.linewidth": 0.7,
    "axes.axisbelow": True, "legend.frameon": False, "legend.fontsize": 8.5, "lines.linewidth": 2,
    "svg.hashsalt": "youth", "figure.constrained_layout.use": True, "savefig.facecolor": "white"})
C = ys.load_claims()
SKIP = ()


def save(fig, name):
    fig.savefig(OUT / f"{name}.svg", metadata={"Date": None})
    fig.savefig(OUT / f"{name}.png", dpi=300)
    plt.close(fig)
    print(name)


def margins():
    """Shares of people with a known number of answers, with 95% intervals."""
    keys = [k for k, r in C.items() if r["unit"] == "%" and r["n"] and k not in SKIP]
    keys.sort(key=lambda k: (C[k]["n"], C[k]["value"]))
    fig, ax = plt.subplots(figsize=(7.6, 0.9 + 0.3 * len(keys)))
    for i, k in enumerate(keys):
        p, n = C[k]["value"] / 100, C[k]["n"]
        lo, hi = ys.wilson(p, n)
        color = ORANGE if n < 500 else BLUE
        ax.plot([100 * lo, 100 * hi], [i, i], color=color, lw=2.5, solid_capstyle="round")
        ax.plot(100 * p, i, "o", color=color, ms=6, mec="white", mew=1)
        ax.text(103, i, f"{n:,.0f}", va="center", ha="right", fontsize=8, color=MUTED)
    names = [f"{C[k]['metric']} ({C[k]['region']}, {C[k]['group'].split(',')[0]})" for k in keys]
    ax.set_yticks(range(len(keys)), names, color=INK, fontsize=8)
    ax.text(103, len(keys) - 0.4, "answers", ha="right", fontsize=8, color=MUTED)
    ax.set(xlim=(0, 104), ylim=(-0.6, len(keys)), xlabel="Share (%), with 95% interval")
    ax.grid(axis="y", visible=False)
    save(fig, "margins")


def two_changes():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.6, 3.1))
    keys = ("drink_young_2002", "drink_young_2023", "drink_young")
    a.plot((2002, 2023, 2026), [C[k]["value"] for k in keys], "o-", color=BLUE, mec="white", mew=1)
    for x, k, dy in zip((2002, 2023, 2026), keys, (6, 6, -14)):
        a.annotate(f"{C[k]['value']:.0f}%", (x, C[k]["value"]), (0, dy), textcoords="offset points",
                   ha="center", fontsize=8.5)
    a.set(title="(a) US adults 18–34 who drink alcohol", xlabel="Year", ylabel="Share (%)",
          ylim=(0, 85), xlim=(2000, 2028), xticks=(2002, 2010, 2018, 2026))
    for y0, y1, color, name in ((40, 34, ORANGE, "Gen Z"), (34, 30, BLUE, "Millennials")):
        b.plot((0, 1), (y0, y1), "o-", color=color, mec="white", mew=1)
        b.text(-0.06, y0, f"{y0}%", ha="right", va="center", fontsize=8.5)
        b.text(1.06, y1, f"{y1}% {name}", va="center", fontsize=8.5)
    b.set(title="(b) Stressed all or most of the time", xlim=(-0.4, 1.9), ylim=(0, 50),
          ylabel="Share (%)", xticks=(0, 1), xticklabels=("2025", "2026"))
    b.grid(axis="x", visible=False)
    save(fig, "two_changes")


if __name__ == "__main__":
    margins()
    two_changes()
