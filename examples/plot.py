from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

from figure_style import COLORS, frame, panel, save, set_style

base = Path(__file__).resolve().parent


def render(values=None):
    if values is None:
        values = np.genfromtxt(base / "paired-loadings.csv", delimiter=",", names=True, encoding="utf8")
    set_style()
    fig, axes = plt.subplots(1, 2, figsize=(6.5, 2.65))
    fig.subplots_adjust(left=.12, right=.98, top=.87, bottom=.22, wspace=.47)
    ax, dist = axes
    ax.scatter(values["NO"], values["CO"], s=7, color=COLORS["indigo"], alpha=.28, linewidths=0)
    ax.set(xlabel="NO loading (mmol/g)", ylabel="CO loading (mmol/g)")
    dist.hist(values["CO"] - values["NO"], bins=35, color=COLORS["teal"])
    dist.set(xlabel="CO minus NO loading (mmol/g)", ylabel="Frameworks")
    for axis, letter in zip(axes, "ab"):
        frame(axis)
        panel(axis, letter)
    save(fig, base / "paired-loadings")


if __name__ == "__main__":
    render()
