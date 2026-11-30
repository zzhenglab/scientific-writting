# PXRD and sorption figures

Use the following published panels as the laboratory models for synthesis-series diffraction and sorption. Select the comparison first, then assign color to the experimental preparation consistently across its panels.

## PXRD across a synthesis series

![Crystallinity search and stacked experimental diffraction profiles](../../../assets/published/crystallinity-3.png)

In Figure 3b, each selected experiment occupies one horizontal trace on a shared 2θ axis. Vertical offsets reveal weak reflections as well as changes in the dominant peak. Put the experiment identifier at the right of its own trace, away from the peaks. Use slender continuous strokes, a white interior, a closed frame and consistent angular limits. State the radiation, intensity basis and any normalization or offsets. Use the same preparation colors when returning to the crystallinity trajectory. Only introduce a calculated profile, residual or Bragg markers when the figure reports a structural fit. [Zheng et al., Figure 3b](https://yaghi.berkeley.edu/pdfPublications/23GPTGroup.pdf#page=4)

## Sorption across preparations

![Nitrogen and water isotherms for two MOFs](../../../assets/published/crystallinity-5.png)

Figure 5 contains four aligned axes. Read a row across to compare nitrogen at 77 K with water at 298 K for preparations of one MOF. Read down a column to compare MOF-321 and MOF-322 for the same adsorbate. Overlay the measured preparations within each box, retain the experiment or crystallinity key and keep the adsorption and desorption symbols distinguishable. Match limits across panels comparing the same quantity. Label the uptake basis for each adsorbate. In the caption, state which materials occupy the rows and which measurements occupy the columns. [Zheng et al., Figure 5](https://doi.org/10.1021/acscentsci.3c01087)

## Water harvesting across linker compositions

In the JACS LAMOF study, Figure 4a,b compares single-linker parents, an observed multivariate framework and a calculated physical mixture. Preserve the measured markers and give the calculated mixture a continuous line. A narrow, pale vertical band draws attention to the humidity interval over which pore filling changes. Place a verified rod-unit inset in an empty corner when its configuration explains the comparison. Figure 5a,b then separates capacity and operational humidity from heat of adsorption. Choose that second comparison when the chemical question concerns regeneration. [Zheng et al., Figures 4 and 5](https://yaghi.berkeley.edu/pdfPublications/23WaterGPT.pdf#page=7)

## Color, stroke and wording

For the laboratory adaptation start with a 0.7 pt four-sided frame, 3 pt ticks, 0.8 pt stacked diffraction traces and 1.2 pt isotherm lines with 4 pt markers. These are handbook settings. Inspect the weakest peak, open marker centers and right-hand experiment labels at the final 6.5-inch plate width. Use indigo and teal for two preparations, or distinct marker shapes and a darker outline when additional pastel series overlap. Keep a shaded humidity window lighter than the observations. [Shared plotting style](../../../examples/figure_style.py) and [color panels](../../../README.md#color-schemes-and-graphic-examples)

## Drawing positions and branch conventions

| Element | Laboratory default at 6.5 inches | Scientific check |
| --- | --- | --- |
| Axes | Four-sided 0.7 pt frame, 3 pt outward major ticks, white interior and 8 pt Arial. Match axes rectangles and x limits across comparable preparations. | State angular range and radiation for diffraction. Distinguish pressure in bar, relative pressure P/P₀ and relative humidity in percent. Give the adsorbate, temperature and uptake basis in the labels or caption. |
| Stacked PXRD | Plot in 0.8 pt strokes. Keep offsets explicit. Start the trace identifier at x = 0.97 in axes coordinates, right-aligned just above its baseline. Preserve the angular positions of all reflections. | Reserve space past the final peak or label outside the frame if a weak reflection lies under the identifier. State the normalization. Keep intensity counts on a numerical axis when absolute intensity is being compared. |
| Isotherm symbols | Start with 1.2 pt connectors, 4 pt markers and 0.6 pt marker edges. For measured branches of one preparation use the same hue and shape, filled on adsorption and open on desorption. Preserve acquisition order. | Show the branches actually acquired. For calculated samples with reported uncertainties, use a separate marker/line key and identify the method. A calculated mixture in the LAMOF example is a continuous comparison curve. |
| Isotherm key | Start at (0.03, 0.98) in axes fractions, frameless and anchored upper left. A low-pressure step or plateau may occupy this area. In w the empty lower-right corner (0.97, 0.03) fits the two-entry key. For crowded series use a shared key outside the data rectangle. | Inspect all markers and both endpoints at final placed size. With several preparations and two branches, a small shared branch key plus preparation colors or short labels reduces repetition. |
| Inset and shaded interval | Use an inset only where it explains a configuration, model or pressure interval. Keep structural drawings clear of both branches. Use a bounded, pale vertical interval behind the data with a stated definition. | In atlas w the 13% tints cover only the two sampled pressures bracketing a specified loading. A comparison of model and experiment must identify each separately. |

The [source-to-drawing atlas](../../../figure-examples/graphic-atlas.md) pairs published panels a and b with new calculated panels v and w. Use the [PXRD and sorption artists](../../../examples/diffraction_sorption.py) to apply trace, branch and legend conventions directly. The four-sided frame and export settings come from the [shared style module](../../../examples/figure_style.py).

For two measured branches of one preparation, give the artist the original pressure and loading arrays in acquisition order. With the shared style active and `ax` prepared, the following two calls produce one keyed pair.

```python
from diffraction_sorption import corner_key, isotherm_trace

for branch, pressure, loading in [
    ("adsorption", p_ads, q_ads),
    ("desorption", p_des, q_des),
]:
    isotherm_trace(ax, pressure, loading, branch=branch, label=branch.capitalize(),
                   color="#56669E", marker="o")
corner_key(ax, "upper left")
```

**Example Results wording.** “Preparations with similar crystallinity indices gave different water uptakes, prompting a comparison of the pore volume accessible to nitrogen.” Use this wording when the paired measurements establish the comparison. **Example caption wording.** “Nitrogen and water sorption isotherms of MOF-321 and MOF-322 prepared under the indicated synthesis conditions.” Add the temperatures and branch key wherever the axes and legend leave them unspecified.
