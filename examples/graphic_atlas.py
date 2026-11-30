"""Rebuild the README reference crops and original scientific panels at publication width."""

import csv
import json
from pathlib import Path

import gemmi
import numpy as np
from diffraction_sorption import corner_key, isotherm_trace, pxrd_trace
from figure_style import (
    COLORS,
    FRAME,
    GAS_COLORS,
    INK,
    ROOT,
    arrow,
    box,
    new_figure,
    palette,
    panel_at,
    save,
    transparent_wash,
)
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import PathPatch, Polygon, Rectangle
from matplotlib.path import Path as DrawPath
from matplotlib.ticker import MaxNLocator
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter1d
from scipy.spatial import ConvexHull

OUT = ROOT / "assets/gallery"
DATA = Path(__file__).resolve().parent / "atlas-data"
A, B = GAS_COLORS["NO"], GAS_COLORS["CO"]
Z, E = COLORS["teal"], COLORS["indigo"]
CONFIGS = (("zus", "ZUS", Z, "o"), ("ent", "ENT", E, "s"))

# Bounds measured on a 620 px wide preview. Sample only the archived original.
CROPS = [
    ("crystallinity-3", (216, 11, 394, 259)),
    ("crystallinity-5", (358, 14, 620, 242)),
    ("crystallinity-3", (413, 0, 620, 139)),
    ("crystallinity-3", (419, 143, 610, 261)),
    ("linker-extension-2", (0, 254, 314, 512)),
    ("linker-extension-2", (315, 254, 620, 512)),
    ("water-onset-1", (198, 14, 381, 472)),
    ("linker-extension-3", (10, 0, 213, 315)),
    ("aires-4", (97, 273, 310, 412)),
    ("aires-3", (440, 15, 620, 185)),
    ("aires-3", (151, 41, 438, 375)),
    ("aires-2", (302, 150, 620, 284)),
    ("aires-3", (0, 387, 620, 616)),
]


def reference_sheet(entries, letters, heights):
    registry = {
        r["id"]: r
        for r in json.loads(
            (ROOT / "figure-examples/published-figures.json").read_text("utf8")
        )
    }
    height = sum(heights)
    fig = new_figure(height)
    top = height
    for row, row_height in enumerate(heights):
        for col in range(2):
            n = 2 * row + col
            if n >= len(entries):
                break
            name, bounds = entries[n]
            ref = registry[name]
            assert ref["license"] == "CC BY 4.0"
            with Image.open(ROOT / ref["image"]) as original:
                factor = original.width / 620
                coords = [round(b * factor) for b in bounds]
                coords[2] = min(original.width, coords[2])
                coords[3] = min(original.height, coords[3])
                art = original.convert("RGB")
                # Remove only the old panel letter in blank margin, outside the data axes.
                old_letter = {
                    "e": (0, 256, 10, 272),
                    "f": (314, 255, 327, 273),
                    "j": (440, 14, 452, 18),
                    "m": (0, 387, 15, 397),
                }.get(letters[n])
                if old_letter:
                    ImageDraw.Draw(art).rectangle(
                        tuple(round(v * factor) for v in old_letter), fill="white"
                    )
                cropped = np.asarray(art.crop(coords))
            x = 3.25 * col
            width = 6.5 if n + 1 == len(entries) and not col else 3.25
            ax = fig.add_axes(
                [
                    (x + 0.25) / 6.5,
                    (top - row_height + 0.08) / height,
                    (width - 0.38) / 6.5,
                    (row_height - 0.22) / height,
                ]
            )
            ax.imshow(cropped, interpolation="none")
            ax.axis("off")
            panel_at(fig, letters[n], (x + 0.06) / 6.5, (top - 0.04) / height)
        top -= row_height
    save(fig, OUT / ("atlas-" + letters[0] + "-" + letters[-1]), pdf=False)


def simulated_loadings():
    with (DATA.parent / "paired-loadings.csv").open() as handle:
        rows = list(csv.DictReader(handle))
    return np.array([[float(r["NO"]), float(r["CO"])] for r in rows]).T


def layout(letters, height):
    fig = new_figure(height)
    rows = (len(letters) + 1) // 2
    grid = fig.add_gridspec(
        rows,
        2,
        left=0.12,
        right=0.965,
        bottom=0.32 / height + 0.035,
        top=1 - 0.35 / height,
        wspace=0.49,
        hspace=0.64,
    )
    axes = []
    for n, letter in enumerate(letters):
        ax = fig.add_subplot(
            grid[n // 2, :]
            if n + 1 == len(letters) and n % 2 == 0
            else grid[n // 2, n % 2]
        )
        pos = ax.get_position()
        panel_at(fig, letter, pos.x0 - 0.10, pos.y1 + 0.21 / height)
        axes.append(ax)
    return fig, axes


def alluvial(ax, no, co):
    classes = np.array([no >= 0.1, co >= 0.1])
    counts = np.array(
        [
            [np.sum((classes[0] == a) & (classes[1] == b)) for b in (0, 1)]
            for a in (0, 1)
        ]
    )
    widths = counts / len(no)
    start = np.array([0.0, widths[0].sum() + 0.075])
    end = np.array([0.0, widths[:, 0].sum() + 0.075])
    for i, shade in enumerate((palette(3)[0], palette(3)[3])):
        for j in (0, 1):
            h = widths[i, j]
            l, r = start[i], end[j]
            nodes = [
                (0, l),
                (0.47, l),
                (0.53, r),
                (1, r),
                (1, r + h),
                (0.53, r + h),
                (0.47, l + h),
                (0, l + h),
                (0, l),
            ]
            ax.add_patch(
                PathPatch(
                    DrawPath(nodes, [1, 4, 4, 4, 2, 4, 4, 4, 79]),
                    fc=shade,
                    ec=shade,
                    lw=0.55,
                    alpha=0.53,
                )
            )
            start[i] += h
            end[j] += h
    for x, label, vals in [(0, "NO", counts.sum(1)), (1, "CO", counts.sum(0))]:
        base = 0.0
        for count, tag in zip(vals, ("Low", "High")):
            h = count / len(no)
            ax.add_patch(Rectangle((x - 0.013, base), 0.026, h, color=FRAME, lw=0))
            ax.text(
                x + (-0.04 if x == 0 else 0.04),
                base + h / 2,
                f"{tag}\n{count}",
                va="center",
                ha="right" if x == 0 else "left",
            )
            base += h + 0.075
        ax.text(x, 1.13, label, ha="center", va="bottom")
    ax.set(xlim=(-0.32, 1.32), ylim=(-0.04, 1.25))
    ax.axis("off")


def ring(ax, no, co):
    counts, _ = np.histogram(abs(co - no), [0, 0.005, 0.020, np.inf])
    wedges, _ = ax.pie(
        counts,
        radius=0.94,
        center=(-0.34, 0),
        startangle=90,
        colors=[palette(2)[i] for i in (1, 2, 4)],
        wedgeprops={"width": 0.27, "edgecolor": "white", "linewidth": 1.0},
    )
    ax.text(-0.34, 0, f"n\n{len(no):,}", ha="center", va="center")
    ax.legend(
        wedges,
        ["<0.005", "0.005–<0.020", "≥0.020"],
        title="|Δq| (mmol/g)",
        loc="center left",
        bbox_to_anchor=(0.55, 0.5),
        handlelength=0.8,
        borderaxespad=0,
    )
    ax.set(xlim=(-1.34, 2.05), ylim=(-1.04, 1.04))


def lollipops(ax, no, co):
    probs = [10, 25, 50, 75, 90]
    values = np.percentile(co - no, probs)
    ax.axvline(0, color=FRAME, lw=0.65)
    ax.hlines(probs, 0, values, color=COLORS["lavender"], lw=2)
    ax.scatter(
        values,
        probs,
        c=[A if v < 0 else B for v in values],
        edgecolor=FRAME,
        lw=0.5,
        zorder=3,
    )
    ax.set(
        yticks=probs,
        ylabel="Percentile",
        xlabel="CO − NO uptake (mmol/g)",
        ylim=(3, 97),
    )


def radar(ax, no, co):
    target = co >= np.quantile(co, 0.75)
    angles = np.pi / 2 - np.arange(4) * np.pi / 2
    dirs = np.array([np.cos(angles), np.sin(angles)]).T
    for radius in (0.5, 1):
        ax.add_patch(
            Polygon(dirs * radius, closed=True, fill=False, ec="#CCD0D5", lw=0.6)
        )
    for point, label in zip(dirs, ("Precision", "Recall", "Specificity", "NPV")):
        ax.plot([0, point[0]], [0, point[1]], lw=0.55, c="#CDD0D4")
        align = "left" if point[0] > 0.5 else "right" if point[0] < -0.5 else "center"
        ax.text(
            *(1.10 * point),
            label,
            ha=align,
            va="center" if abs(point[0]) > 0.5 else "bottom" if point[1] > 0 else "top",
        )
    for q, color, mark in [(0.75, A, "o"), (0.9, COLORS["teal"], "s")]:
        pick = no >= np.quantile(no, q)
        tn, fp, fn, tp = np.bincount((2 * target + pick).astype(int), minlength=4)
        v = np.array([tp / (tp + fp), tp / (tp + fn), tn / (tn + fp), tn / (tn + fn)])
        xy = dirs * v[:, None]
        ax.fill(*xy.T, color=color, alpha=0.13)
        closed = np.vstack([xy, xy[0]])
        ax.plot(
            *closed.T,
            color=color,
            marker=mark,
            ms=3,
            lw=1.0,
            label=f"NO ≥ P{int(q * 100)}",
        )
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.12), ncol=2, handlelength=0.9)
    ax.set(aspect="equal", xlim=(-1.6, 1.6), ylim=(-1.55, 1.37))
    ax.axis("off")


def heatmap(ax, no, co):
    a, b = (
        np.searchsorted(np.quantile(x, [0.25, 0.5, 0.75]), x, side="right")
        for x in (no, co)
    )
    counts = np.bincount(a * 4 + b, minlength=16).reshape(4, 4).T
    colors = LinearSegmentedColormap.from_list("count", ["#F4F4F8", A])
    mesh = ax.imshow(
        counts,
        origin="lower",
        cmap=colors,
        vmin=0,
        vmax=counts.max(),
        interpolation="nearest",
    )
    for (i, j), v in np.ndenumerate(counts):
        ax.text(
            j,
            i,
            str(v),
            ha="center",
            va="center",
            color="white" if v > 0.7 * counts.max() else INK,
        )
    ax.set(
        xticks=range(4),
        yticks=range(4),
        xticklabels=range(1, 5),
        yticklabels=range(1, 5),
        xlabel="NO uptake quartile",
        ylabel="CO uptake quartile",
    )
    cax = ax.inset_axes([1.09, 0.06, 0.065, 0.88])
    cb = ax.figure.colorbar(mesh, cax=cax)
    cb.set_label("Frameworks")


def distributions(ax, no, co):
    for i, (values, color) in enumerate(((no, A), (co, B))):
        logged = np.log10(values + 0.001)
        violin = ax.violinplot(logged, positions=[i], widths=0.75, showextrema=False)[
            "bodies"
        ][0]
        for path in violin.get_paths():
            path.vertices[:, 0] = np.minimum(path.vertices[:, 0], i)
        violin.set(facecolor=color, edgecolor=FRAME, linewidth=0.7, alpha=0.55)
        ax.boxplot(
            [logged],
            positions=[i],
            widths=0.085,
            showfliers=False,
            medianprops={"color": INK},
            whiskerprops={"color": FRAME},
        )
        rng = np.random.default_rng(24)
        sample = rng.choice(len(values), min(80, len(values)), replace=False)
        ax.scatter(
            i + rng.uniform(0.09, 0.29, len(sample)),
            logged[sample],
            s=6,
            color=color,
            alpha=0.60,
            lw=0,
        )
    ticks = [0, 0.01, 0.1, 1]
    ax.set(
        xticks=[0, 1],
        xticklabels=["NO", "CO"],
        yticks=np.log10(np.array(ticks) + 0.001),
        yticklabels=["0", "0.01", "0.1", "1"],
        ylabel="Uptake (mmol/g)",
        xlim=(-0.55, 1.45),
    )


def population_sheet(no, co):
    fig, axes = layout("nopqrs", 6.25)
    for ax, draw in zip(
        axes, (alluvial, ring, lollipops, radar, heatmap, distributions)
    ):
        draw(ax, no, co)
    save(fig, OUT / "atlas-n-s", pdf=False)


def water_records():
    records = {}
    for key, _, _, _ in CONFIGS:
        block = gemmi.cif.read_file(str(DATA / (key + ".aif"))).sole_block()
        cols = ["pressure", "p0", "amount", "amount_uncertainty"]
        p, p0, q, err = np.array(block.find("_adsorp_", cols), dtype=float).T
        assert np.all(np.diff(p) > 0) and np.all(p0 > 0) and np.all(err >= 0)
        records[key] = (p / p0, q, err)
    return records


def cumulative(ax, no, co):
    for values, color, name in [(no, A, "NO"), (co, B, "CO")]:
        x = np.sort(values)
        y = np.arange(1, len(x) + 1) / len(x)
        ax.step(x, y, where="post", color=color, lw=1.2, label=name)
    corner_key(ax, "lower right")
    ax.set(
        xlabel="Uptake (mmol/g)",
        ylabel="Cumulative fraction",
        ylim=(0, 1.04),
        xlim=(0, max(no.max(), co.max()) * 1.02),
    )
    inset = ax.inset_axes([0.38, 0.44, 0.51, 0.30])
    for values, color in [(no, A), (co, B)]:
        x = np.sort(values)
        inset.step(x, np.arange(1, len(x) + 1) / len(x), where="post", c=color, lw=0.9)
    inset.set(xlim=(0, 0.15), ylim=(0, 0.74), xticks=[0, 0.15], yticks=[0, 0.7])
    inset.tick_params(pad=1, length=2)


def difference(ax, no, co):
    m = (no + co) / 2
    delta = co - no
    ax.scatter(m, delta, s=7, color=COLORS["periwinkle"], alpha=0.33, lw=0)
    ax.axhline(0, color=FRAME, ls="--", lw=0.7)
    ax.set(xlabel="Mean uptake (mmol/g)", ylabel="CO − NO uptake (mmol/g)")
    ax.xaxis.set_major_locator(MaxNLocator(4))


def powder_profile(structure, angle):
    # Sum all reflections, including Friedel mates, in the P1 deposited cell.
    wavelength = 1.5406
    hkl = gemmi.make_miller_array(
        structure.cell,
        gemmi.SpaceGroup("P 1"),
        wavelength / (2 * np.sin(np.radians((angle[-1] + 1) / 2))),
        unique=False,
    )
    theta = np.arcsin(wavelength / (2 * structure.cell.calculate_d_array(hkl)))
    calculator = gemmi.StructureFactorCalculatorX(structure.cell)
    intensity = np.array(
        [
            abs(calculator.calculate_sf_from_small_structure(structure, h)) ** 2
            for h in hkl
        ]
    )
    intensity *= (1 + np.cos(2 * theta) ** 2) / (np.sin(theta) ** 2 * np.cos(theta))
    step = angle[1] - angle[0]
    edges = np.linspace(angle[0] - 0.5 * step, angle[-1] + 0.5 * step, len(angle) + 1)
    profile = np.histogram(np.degrees(2 * theta), bins=edges, weights=intensity)[0]
    broadened = gaussian_filter1d(profile, 0.15 / (2.35482 * step), mode="constant")
    return broadened / broadened.max()


def powder(ax, structures):
    angles = np.linspace(3, 39, 1801)
    for offset, (key, label, color, _) in enumerate(CONFIGS):
        pxrd_trace(
            ax,
            angles,
            powder_profile(structures[key], angles),
            color=color,
            label=label,
            offset=offset * 1.18,
            label_y=offset * 1.18 + 0.13,
        )
    ax.set(
        xlim=(3, 40),
        ylim=(-0.1, 2.40),
        yticks=[],
        xticks=[5, 15, 25, 35],
        xlabel="2θ (°, Cu Kα₁)",
        ylabel="Normalized intensity + offset",
    )


def isotherm(ax, records):
    for key, label, color, marker in CONFIGS:
        p, q, err = records[key]
        lo, hi = bracket(records[key])
        ax.axvspan(lo, hi, color=color, alpha=0.13, linewidth=0, zorder=0)
        isotherm_trace(
            ax,
            p,
            q,
            color=color,
            marker=marker,
            label=label,
            branch="simulation",
            uncertainty=err,
        )
    corner_key(ax, "lower right")
    ax.set(
        xlim=(0, 1),
        ylim=(0, 0.78),
        xlabel="Relative pressure (P/P₀)",
        ylabel="Water uptake (g/g)",
    )


def bracket(record, threshold=0.30):
    p, q, _ = record
    cuts = np.flatnonzero((q[:-1] < threshold) & (q[1:] >= threshold))
    if len(cuts) != 1:
        raise ValueError("Expected one upward threshold crossing")
    i = cuts.item()
    return p[i : i + 2]


def intervals(ax, records):
    for i, (key, label, color, marker) in enumerate(CONFIGS):
        lo, hi = bracket(records[key])
        ax.plot([lo, hi], [i, i], lw=4, c=color, solid_capstyle="butt")
        ax.plot(
            [lo, hi], [i, i], ls="none", marker=marker, mfc="white", mec=FRAME, ms=4
        )
    ax.set(
        yticks=[0, 1],
        yticklabels=["ZUS", "ENT"],
        ylim=(-0.65, 1.65),
        xlabel="Relative pressure at 0.30 g/g",
        xticks=MaxNLocator(5).tick_values(
            min(bracket(v)[0] for v in records.values()),
            max(bracket(v)[1] for v in records.values()),
        ),
    )


def coordination(ax, structure):
    metal = next(s for s in structure.sites if s.element.name == "Al")
    neighbors = []
    for s in structure.sites:
        if s.element.name == "O":
            diff = np.array(list(s.fract)) - np.array(list(metal.fract))
            # Explicitly examine neighboring cells in this nonorthogonal lattice.
            shifts = np.array(np.meshgrid(*([[-1, 0, 1]] * 3))).reshape(3, -1).T
            coords = (np.asarray(structure.cell.orth.mat) @ (diff + shifts).T).T
            dist = np.linalg.norm(coords, axis=1)
            neighbors.append((dist.min(), coords[dist.argmin()]))
    neighbors.sort(key=lambda v: v[0])
    assert neighbors[5][0] < 2.3 < neighbors[6][0]
    points = np.array([v[1] for v in neighbors[:6]])
    # An oblique, nearly face-normal view separates six oxygen vertices on paper.
    tri = ConvexHull(points).simplices[0]
    eye = points[tri].mean(axis=0)
    eye /= np.linalg.norm(eye)
    side = np.cross([0, 1, 0], eye)
    side /= np.linalg.norm(side)
    proj = points @ np.column_stack([side, np.cross(eye, side), eye])
    for tri in sorted(ConvexHull(points).simplices, key=lambda t: proj[t, 2].mean()):
        ax.add_patch(Polygon(proj[tri, :2], color=Z, alpha=0.14, lw=0.65))
    for i in np.argsort(np.append(proj[:, 2], 0)):
        if i == 6:
            ax.scatter(0, 0, s=130, c=Z, edgecolors=FRAME, lw=0.7, zorder=3)
            continue
        x, y, depth = proj[i]
        layer = 2 if depth < 0 else 4
        ax.plot([0, x], [0, y], color=FRAME, lw=1.5, zorder=layer)
        ax.scatter(
            x, y, s=68, c=COLORS["pink"], edgecolors=FRAME, lw=0.6, zorder=layer + 0.1
        )
        ax.scatter(
            x - 0.035, y + 0.035, s=10, c="white", alpha=0.65, lw=0, zorder=layer + 0.2
        )
    idx = int(np.argmax(proj[:, 0]))
    target = proj[idx, :2] * 0.62
    ax.annotate(
        f"{neighbors[idx][0]:.2f} Å",
        xy=target,
        xytext=(2.0, 1.78),
        arrowprops={"arrowstyle": "-", "color": FRAME, "lw": 0.65},
        ha="center",
    )
    ax.text(-2, -1.8, "AlO₆", ha="left")
    ax.set(aspect="equal", xlim=(-2.5, 2.7), ylim=(-2.05, 2.05))
    ax.axis("off")


def pressure_schematic(ax):
    ax.set(xlim=(0, 10), ylim=(0, 2))
    ax.axis("off")
    for x, label, shade in [
        (0.20, "Pressure, P\nPa", Z),
        (3.58, "Reference, P₀\n4540 Pa", E),
        (7.05, "Relative pressure\nP/P₀", COLORS["gold"]),
    ]:
        patch = box(ax, (x, 0.58), 2.65, 0.82)
        patch.set_facecolor("none")
        patch.set_zorder(2)
        transparent_wash(
            ax, (x, 0.58, 2.65, 0.82), shade, (0.04, 0.26), clip=patch, zorder=1
        )
        ax.text(x + 1.325, 0.99, label, ha="center", va="center")
    ax.text(3.21, 0.99, "÷", ha="center", va="center")
    arrow(ax, (6.33, 0.99), (6.98, 0.99), color=FRAME)
    ax.set_aspect("equal", adjustable="box")


def instrument_sheet(no, co):
    records = water_records()
    structures = {
        key: gemmi.read_small_structure(str(DATA / (key + ".cif")))
        for key, *_ in CONFIGS
    }
    fig, axes = layout("tuvwxyz", 8.35)
    cumulative(axes[0], no, co)
    difference(axes[1], no, co)
    powder(axes[2], structures)
    isotherm(axes[3], records)
    intervals(axes[4], records)
    coordination(axes[5], structures["zus"])
    pressure_schematic(axes[6])
    save(fig, OUT / "atlas-t-z", pdf=False)


if __name__ == "__main__":
    reference_sheet(CROPS[:6], "abcdef", [2.7, 1.85, 2.35])
    reference_sheet(CROPS[6:], "ghijklm", [2.8, 2.1, 2.85, 2.15])
    no, co = simulated_loadings()
    population_sheet(no, co)
    instrument_sheet(no, co)
