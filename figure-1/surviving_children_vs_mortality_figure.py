"""Plot surviving children per woman against child mortality, 2023 (Figure 1).

Usage: python surviving_children_vs_mortality_figure.py [OUTPUT.png]
Reads surviving_children_vs_mortality_2023.csv from this folder; see
surviving_children_vs_mortality_data.py for how that file is built.
Needs numpy, pandas, matplotlib. Default output: surviving-children-vs-child-mortality.png here.
"""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

here = Path(__file__).resolve().parent
out = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "surviving-children-vs-child-mortality.png"
d = pd.read_csv(here / "surviving_children_vs_mortality_2023.csv", keep_default_na=False)
x, k = d.under5_deaths_per_1000, d.surviving

# Averages quoted in the draft (unweighted across countries)
print(f"{len(d)} countries, {(k < 2).sum()} with fewer than two surviving children")
for lo, hi in [(0, 5), (5, 10), (10, 25), (25, 50), (50, 1000)]:
    g = k[(x >= lo) & (x < hi)]
    print(f"under-5 deaths {lo}-{hi} per 1,000: {len(g)} countries, mean {g.mean():.2f} surviving children")
print(f"correlation with log mortality: all {np.corrcoef(np.log(x), k)[0, 1]:.2f}, "
      f"below two {np.corrcoef(np.log(x[k < 2]), k[k < 2])[0, 1]:.2f}")

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
fig, ax = plt.subplots(figsize=(7.2, 4.8), dpi=200)
ax.set_xscale("log")
ax.scatter(x, k, s=26, color="#2a78d6", edgecolor="white", linewidth=.7, zorder=3)
ax.axhline(2, color="#52514e", lw=1, ls="--", zorder=2)
ax.text(1.62, 2.06, "Two surviving children", color="#52514e", fontsize=8.5, va="bottom")
labels = {"IND": ("India", (7, -11)), "KOR": ("South Korea", (6, -11)), "ISR": ("Israel", (6, 4)), "NER": ("Niger", (-4, 8))}
p = d.set_index("iso3")
for c, (name, off) in labels.items():
    ax.annotate(name, (p.under5_deaths_per_1000[c], p.surviving[c]), xytext=off, textcoords="offset points",
                fontsize=8.5, color="#0b0b0b", zorder=5, path_effects=[pe.withStroke(linewidth=2.5, foreground="white")])
ax.annotate("United States", (p.under5_deaths_per_1000["USA"], p.surviving["USA"]), xytext=(8.5, .55), fontsize=8.5,
            color="#0b0b0b", va="center", arrowprops=dict(arrowstyle="-", color="#898781", lw=.8, shrinkB=3), zorder=2)
ax.set_xticks([2, 5, 10, 20, 50, 100], [2, 5, 10, 20, 50, 100])
ax.minorticks_off()
ax.set(xlabel="Deaths before age five per 1,000 births (log scale)", ylabel="Surviving children per woman",
       xlim=(1.5, 135), ylim=(0, 6))
ax.grid(axis="y", color="#e1e0d9", lw=.6)
ax.set_axisbelow(True)
ax.spines[["top", "right"]].set_visible(False)
ax.spines[["left", "bottom"]].set_color("#c3c2b7")
fig.text(.01, .01, f"{len(d)} countries with at least 1 million people, 2023. Surviving children = total fertility rate × "
         "chance of surviving to age 30.\nSource: UN World Population Prospects 2024.", fontsize=7.5, color="#52514e")
fig.tight_layout(rect=(0, .06, 1, 1))
fig.savefig(out)
print("wrote", out)
