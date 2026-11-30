"""Publication style for scientific writing and visualization figures.

Use physical inches and point sizes. Every export has an untrimmed 6.5-inch
canvas, Arial text, editable SVG elements, and a 600-dpi PNG counterpart.
"""
from pathlib import Path
import re
import json
from cycler import cycler
import xml.etree.ElementTree as ET

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.collections import QuadMesh
from matplotlib.colors import LinearSegmentedColormap, Normalize, to_rgb
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from matplotlib.text import Text
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
WIDTH = 6.5
DPI = 600
FONT_SIZE = 8
PANEL_SIZE = 12
INK = "#283038"
FRAME = "#4D535B"
GRID = "#E8E9EC"
SCHEMES = json.loads((Path(__file__).with_name("palettes.json")).read_text(encoding="utf8"))


def palette(number=1):
    """Return the published colors for one laboratory scheme, in the supplied order."""
    return tuple(SCHEMES[str(number)]["colors"])


COLORS = dict(zip(("gold", "peach", "pink", "mauve", "lavender", "periwinkle", "indigo", "teal"), palette()))
DOMAIN_COLORS = {"General": COLORS["gold"], "Materials": COLORS["teal"],
                 "Chemistry": COLORS["peach"], "Biology": COLORS["lavender"]}
GAS_COLORS = {"NO": COLORS["indigo"], "CO": COLORS["mauve"], "H2S": COLORS["teal"]}
MATERIAL_COLORS = {"MOF": COLORS["indigo"], "COF": COLORS["teal"]}
MARKERS = {"MOF": "o", "COF": "^"}
GAS_LABELS = {"NO": "NO", "CO": "CO", "H2S": "H₂S"}
POLICY_COLORS = {"agent": COLORS["indigo"], "ranking": COLORS["mauve"],
                 "expected_improvement": COLORS["periwinkle"],
                 "diversity": COLORS["teal"], "random": "#6B7078"}


def set_style(scheme=1):
    """Fail rather than silently substituting a different publication font."""
    fonts = {}
    for weight in ("normal", "bold"):
        p = Path(font_manager.findfont(font_manager.FontProperties(family="Arial", weight=weight),
                                      fallback_to_default=False))
        if not p.is_file():
            raise RuntimeError("Arial must be installed before publication export")
        fonts[weight] = str(p)
    plt.rcParams.update({
        "axes.prop_cycle": cycler(color=palette(scheme)),
        "font.family": "Arial", "font.sans-serif": ["Arial"], "font.size": FONT_SIZE,
        "axes.labelsize": FONT_SIZE, "axes.titlesize": FONT_SIZE,
        "xtick.labelsize": FONT_SIZE, "ytick.labelsize": FONT_SIZE,
        "legend.fontsize": FONT_SIZE, "legend.title_fontsize": FONT_SIZE,
        "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
        "mathtext.bf": "Arial:bold", "mathtext.default": "regular",
        "text.color": INK, "axes.labelcolor": INK, "axes.edgecolor": FRAME,
        "xtick.color": INK, "ytick.color": INK,
        "axes.linewidth": .7, "axes.spines.top": True, "axes.spines.right": True,
        "xtick.major.size": 3, "ytick.major.size": 3,
        "xtick.major.width": .7, "ytick.major.width": .7,
        "xtick.minor.size": 1.7, "ytick.minor.size": 1.7,
        "xtick.minor.width": .5, "ytick.minor.width": .5,
        "xtick.direction": "out", "ytick.direction": "out",
        "axes.grid": False, "grid.color": GRID, "grid.linewidth": .45,
        "lines.linewidth": 1.2, "lines.markersize": 4,
        "errorbar.capsize": 2, "patch.linewidth": .7,
        "legend.frameon": False, "legend.handlelength": 1.6,
        "legend.handletextpad": .45, "legend.columnspacing": .9, "legend.labelspacing": .3,
        "svg.fonttype": "none", "svg.hashsalt": "gasophore-publication",
        "pdf.fonttype": 42, "ps.fonttype": 42,
        "figure.facecolor": "white", "savefig.facecolor": "white",
        "savefig.dpi": DPI, "savefig.bbox": None,
    })
    return fonts


def new_figure(height, **kwargs):
    set_style()
    return plt.figure(figsize=(WIDTH, height), **kwargs)


def transparent_wash(ax, bounds, pigment, strengths, *, transform=None, clip=None, zorder=0, gid=None):
    """Interpolate from upper-left light to lower-right tint as editable vector shading."""
    x, y, width, height = bounds
    pale, deep = strengths
    if not 0 <= pale <= deep <= 1:
        raise ValueError("Tint strengths must lie between zero and one")
    corners = np.array([[[x, y], [x+width, y]], [[x, y+height], [x+width, y+height]]])
    rgb = np.array(to_rgb(pigment))
    shades = [1 - amount*(1-rgb) for amount in (pale, deep)]
    mesh = QuadMesh(corners, shading="gouraud", cmap=LinearSegmentedColormap.from_list("wash", shades),
                    norm=Normalize(0, 1), antialiased=False, edgecolors="none",
                    transform=transform if transform is not None else ax.transData, zorder=zorder)
    mesh.set_array(np.array([[.66, 1.], [0., .34]]))
    mesh.set_gid(gid)
    ax.add_collection(mesh, autolim=False)
    if clip is not None:
        mesh.set_clip_path(clip)
    return mesh


def panel(ax, letter, x=-.12, y=1.04):
    """A standalone lowercase panel letter, positioned relative to its axes."""
    if not re.fullmatch(r"[a-z]", letter):
        raise ValueError("Panel labels must be single lowercase letters")
    t = ax.text(x, y, letter, transform=ax.transAxes, fontsize=PANEL_SIZE,
                fontweight="bold", va="bottom", ha="left", clip_on=False)
    t.set_gid("panel-label-"+letter)
    return t


def panel_at(fig, letter, x, y):
    t = fig.text(x, y, letter, fontsize=PANEL_SIZE, fontweight="bold", va="top")
    t.set_gid("panel-label-"+letter)
    return t


def frame(ax, marginal=False):
    for spine in ax.spines.values():
        spine.set_visible(not marginal)
        spine.set_color(FRAME)
        spine.set_linewidth(.7)
    ax.tick_params(which="major", length=3, width=.7, labelsize=8)
    return ax


def box(ax, xy, width, height, label="", color="white", **kwargs):
    """A restrained diagram box in the caller's coordinate system."""
    patch = FancyBboxPatch(xy, width, height, boxstyle="round,pad=0.015,rounding_size=0.035",
                          facecolor=color, edgecolor=FRAME, linewidth=.7, **kwargs)
    ax.add_patch(patch)
    if label:
        ax.text(xy[0]+width/2, xy[1]+height/2, label, ha="center", va="center", fontsize=8)
    return patch


def arrow(ax, start, end, feedback=False, **kwargs):
    opts = {"arrowstyle": "-|>", "mutation_scale": 8, "linewidth": 1.0,
            "color": COLORS["indigo"], "linestyle": "--" if feedback else "-",
            "shrinkA": 2, "shrinkB": 2}
    opts.update(kwargs)
    p = FancyArrowPatch(start, end, **opts)
    ax.add_patch(p)
    return p


def scientific_text(value):
    """Typeset script glyphs using the installed Arial digits, not a fallback."""
    subs = str.maketrans("₀₁₂₃₄₅₆₇₈₉₊₋", "0123456789+-")
    supers = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "0123456789+-")
    pieces = re.split(r"(\$[^$]*\$)", value)
    for i in range(0, len(pieces), 2):
        pieces[i] = re.sub(r"[₀₁₂₃₄₅₆₇₈₉₊₋]+", lambda m: "$_{"+m[0].translate(subs)+"}$", pieces[i])
        pieces[i] = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+", lambda m: "$^{"+m[0].translate(supers)+"}$", pieces[i])
    return "".join(pieces)


def normalize_text(fig):
    """Enforce physical text sizes, including legacy SI artists and tick labels."""
    from matplotlib.ticker import FixedFormatter
    for ax in fig.axes:
        for axis in (ax.xaxis, ax.yaxis):
            for fmt in (axis.get_major_formatter(), axis.get_minor_formatter()):
                if isinstance(fmt, FixedFormatter):
                    fmt.seq = [scientific_text(str(v)) for v in fmt.seq]
    for t in fig.findobj(match=Text):
        if not t.get_visible() or not t.get_text():
            continue
        t.set_text(scientific_text(t.get_text()))
        t.set_fontfamily("Arial")
        is_panel = (t.get_gid() or "").startswith("panel-label")
        if not is_panel and re.fullmatch(r"[a-z]", t.get_text()) and t.get_fontweight() in ("bold", 700):
            is_panel = True
            t.set_gid("panel-label-"+t.get_text())
        t.set_fontsize(PANEL_SIZE if is_panel else FONT_SIZE)
        if is_panel:
            t.set_gid("panel-label-"+t.get_text())
            t.set_fontweight("bold")


def check_manuscript_titles(fig):
    """Reject visible titles in the composed figure, including nested subfigures."""
    title = getattr(fig, "_suptitle", None)
    if title is not None and title.get_visible() and title.get_text().strip():
        raise ValueError("Move the figure title into its caption: " + title.get_text())
    for nested in fig.subfigs:
        check_manuscript_titles(nested)
    for ax in fig.axes:
        for artist in (ax.title, ax._left_title, ax._right_title):
            if artist.get_visible() and artist.get_text().strip():
                raise ValueError("Move the panel heading into its caption: " + artist.get_text())


def save(fig, stem, pdf=True, close=True):
    """Export fixed-width, uncropped paired assets and verify their geometry."""
    set_style()
    check_manuscript_titles(fig)
    width, height = fig.get_size_inches()
    if abs(width-WIDTH) > 1e-8:
        fig.set_size_inches(WIDTH, height*WIDTH/width, forward=True)
    normalize_text(fig)
    fig.canvas.draw()
    # A draw may instantiate additional tick labels.
    normalize_text(fig)
    base = Path(stem)
    if not base.is_absolute():
        base = ROOT/"figures"/base
    base.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(base.with_suffix(".svg"), format="svg", bbox_inches=None,
                metadata={"Date": None, "Creator": "GasoPhore"})
    fig.savefig(base.with_suffix(".png"), format="png", dpi=DPI, bbox_inches=None)
    if pdf:
        fig.savefig(base.with_suffix(".pdf"), format="pdf", bbox_inches=None,
                    metadata={"CreationDate": None, "ModDate": None})
    with Image.open(base.with_suffix(".png")) as im:
        if im.width != 3900:
            raise ValueError(f"Incorrect PNG width: {im.width}")
    svg = ET.parse(base.with_suffix(".svg")).getroot()
    if abs(float(svg.attrib["width"].removesuffix("pt"))-468) > 1e-6:
        raise ValueError("SVG must have a 468-point physical width")
    if close:
        plt.close(fig)
    return base
