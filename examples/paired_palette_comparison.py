"""Compare four graphical encodings of the same paired framework loadings."""
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap, LogNorm

from figure_style import ROOT, palette, panel, save, set_style


def main():
    with Path(__file__).with_name("paired-loadings.csv").open() as stream:
        pairs = np.array([[float(row[gas]) for gas in ("NO", "CO")]
                          for row in csv.DictReader(stream)])
    set_style()
    fig, axes = plt.subplots(2, 2, figsize=(6.5, 5.1))
    fig.subplots_adjust(left=.12, right=.96, bottom=.11, top=.95, wspace=.50, hspace=.55)
    no, co = pairs.T
    a, b, c, d = axes.flat
    a.scatter(no, co, s=7, facecolor=palette(1)[-1], edgecolor=palette(1)[-2], linewidth=.3, alpha=.55)
    a.set(xlabel="NO uptake (mmol g⁻¹)", ylabel="CO uptake (mmol g⁻¹)")
    for values, gas, color, style in zip((no, co), ("NO", "CO"), palette(2)[-2:], ("-", "--")):
        b.step(np.sort(values), np.arange(1, len(values)+1)/len(values), where="post",
               color=color, linestyle=style, label=gas)
    b.set(xlabel="Uptake (mmol g⁻¹)", ylabel="Cumulative fraction")
    b.legend(frameon=False)
    boxes = c.boxplot([no, co], patch_artist=True, showfliers=True,
                      flierprops=dict(marker=".", markersize=2), medianprops=dict(color="#283038"))
    for box, color in zip(boxes["boxes"], palette(3)[::2]):
        box.set_facecolor(color)
    c.set(xticks=[1, 2], xticklabels=["NO", "CO"], ylabel="Uptake (mmol g⁻¹)")
    cmap = LinearSegmentedColormap.from_list("counts", [palette(4)[2], palette(4)[1]])
    mesh = d.hist2d(no, co, bins=24, cmin=1, cmap=cmap, norm=LogNorm())
    fig.colorbar(mesh[3], ax=d, label="Frameworks")
    d.set(xlabel=a.get_xlabel(), ylabel=a.get_ylabel(), xlim=a.get_xlim(), ylim=a.get_ylim())
    for ax, letter in zip(axes.flat, "abcd"):
        panel(ax, letter, x=-.17)
    save(fig, ROOT/"assets"/"gallery"/"paired-palette-comparison", pdf=False)


if __name__ == "__main__":
    main()
