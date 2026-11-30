"""Artists for laboratory PXRD and sorption plates. Caller supplies units and conditions."""

import numpy as np

from figure_style import FRAME


def pxrd_trace(ax, angles, intensity, *, color, label, offset=0, label_y=None):
    """Draw the supplied intensity scale and label its baseline in the right margin."""
    ax.plot(angles, np.asarray(intensity) + offset, color=color, lw=0.8)
    ax.text(
        0.97,
        offset if label_y is None else label_y,
        label,
        transform=ax.get_yaxis_transform(),
        ha="right",
        va="bottom",
    )


def isotherm_trace(
    ax, pressure, loading, *, color, marker, label, branch, uncertainty=None
):
    """Keep acquisition order. Fill denotes the measured branch within a preparation."""
    if branch not in {"adsorption", "desorption", "simulation"}:
        raise ValueError("Specify adsorption, desorption or simulation")
    return ax.errorbar(
        pressure,
        loading,
        yerr=uncertainty,
        label=label,
        color=color,
        marker=marker,
        linestyle="--" if branch == "simulation" else "-",
        linewidth=1.2,
        markersize=4,
        markerfacecolor="white" if branch == "desorption" else color,
        markeredgecolor=color if branch != "simulation" else FRAME,
        markeredgewidth=0.6,
        ecolor=FRAME,
        capsize=1.6,
        elinewidth=0.65,
    )


def corner_key(ax, corner="upper left"):
    """Anchor a frameless key to a clear corner of the data axes."""
    anchors = {
        "upper left": (0.03, 0.98),
        "upper right": (0.97, 0.98),
        "lower left": (0.03, 0.03),
        "lower right": (0.97, 0.03),
    }
    return ax.legend(
        loc=corner, bbox_to_anchor=anchors[corner], borderaxespad=0, handlelength=1.4
    )
