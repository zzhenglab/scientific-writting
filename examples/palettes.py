"""Draw seven laboratory palettes beside examples of their graphical roles."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon, Rectangle

from figure_style import ROOT, SCHEMES, palette, save, set_style


def strips():
    set_style()
    fig = plt.figure(figsize=(6.5, 6.1))
    grid = fig.add_gridspec(8, 2, left=.026, right=.979, top=.988, bottom=.025,
                            width_ratios=(4.5, 1), wspace=.08, hspace=.25)
    for row, (key, spec) in enumerate(SCHEMES.items()):
        colors = palette(key)
        ax = fig.add_subplot(grid[row, 0])
        ax.set(xlim=(0, 8), ylim=(0, 1))
        ax.axis("off")
        ax.text(0, .98, f"{key}   {spec['name']}", va="top", weight="bold")
        for i, color in enumerate(colors):
            ax.add_patch(Rectangle((i, .31), .92, .31, fc=color, ec="#70747C", lw=.4))
            ax.text(i+.46, .14, color, ha="center", va="center")
        ax = fig.add_subplot(grid[row, 1])
        ax.set(xlim=(0, 4), ylim=(0, 1))
        ax.axis("off")
        if key in ("1", "2", "3", "4"):
            x = np.linspace(.15, 3.85, 100)
            for j, color in enumerate(colors[:4]):
                y = .11 + (.22 + .20*j)*(1-np.exp(-x))
                ax.plot(x, y, color=colors[-1] if j == 0 else color, lw=1.05)
            ax.plot([.15, .15, 3.85], [.90, .12, .12], color="#52545A", lw=.5)
        elif key == "5":
            for j, x in enumerate((.55, 2, 3.45)):
                ax.add_patch(Rectangle((x-.38, .35), .76, .3, ec=colors[-1], fc=colors[j*2], lw=.65))
                if j < 2:
                    ax.annotate("", (x+1.03,.5), (x+.38,.5),
                                arrowprops=dict(arrowstyle="->", lw=.7, color=colors[-1]))
        elif key == "6":
            for j, col in enumerate(colors[:4]):
                x = .55 + j*.94
                ax.plot([x,x],[.25,.42+.12*j],color=colors[-1],lw=1.0)
                ax.scatter([x],[.42+.12*j],s=42,facecolor=col,edgecolor=colors[-1],lw=.55)
        else:
            for i, col in enumerate(colors[:2]):
                x = .95+i*1.75
                points = [(x+.72*np.cos(t), .52+.33*np.sin(t)) for t in np.arange(6)*np.pi/3]
                ax.add_patch(Polygon(points,fc=col,ec=colors[-1],lw=.85))
            ax.plot([1.67, 1.98],[.52,.52],color=colors[-1],lw=.85)
    from structures import ELEMENT
    ax = fig.add_subplot(grid[7,:]); ax.axis("off"); ax.set(xlim=(0,10),ylim=(0,1))
    ax.text(0,.99,"Elements in three-dimensional structures",weight="bold",va="top")
    for i, el in enumerate(("C","N","O","S","H","B","Zn","Co","Cu","Fe")):
        ax.scatter([i+.16],[.32],s=75,c=ELEMENT[el],ec="#666A76",lw=.6)
        ax.text(i+.38,.32,el,va="center")
    save(fig, ROOT/"assets/gallery/palettes", pdf=False)


if __name__ == "__main__":
    strips()
