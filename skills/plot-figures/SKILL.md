---
name: plot-figures
description: Choose plots, draw scientific schematics, apply Scheme 1 and export aligned vector and print artwork.
---

# Plot selection and scientific schematics

For any manuscript figure, including a short preprint or redesign request, apply the [figure composition, revision and placed-page procedure](../../figure-examples/manuscript-figures.md) before choosing the layout and after assembly.

For a short figure request, open the [a–z graphic atlas](../../figure-examples/graphic-atlas.md). Match one observable comparison to a source panel or a runnable drawing. For diffraction and isotherms, use the [instrument conventions](references/pxrd-sorption.md) before placing the legend.

Write the comparison and independent unit above the data table before opening a plotting tool. A scatter plot shows association, a paired plot shows change within a specimen, a spatial map locates an interaction, and an acquisition trajectory shows what was known after each round.

| Scientific question | Figure and encoding | Verification |
| --- | --- | --- |
| Does pore size explain uptake? | Scatter first, marginal histograms with shared bin edges, MOF circles and COF triangles | Count plotted preparations after filtering both coordinates. Label pressure, units and any nonlinear scale. |
| Does a functional group shift loading? | Individual publication-level estimates with median and quartiles. Place the molecular fragment beneath its group. | Report independent source families. Use a vertical box plot when a meaningful distribution exists. |
| Does a perturbation transfer? | Paired points for matched controls, a heatmap for replicate ratios or a lollipop plot for individual effects | Identify the reference state, interval definition and independent hosts. |
| Does acquisition improve discovery? | Best objective or regret versus round or core-hours. Show faint individual trajectories, a clear aggregate and a translucent band when repeats exist. | Define the band and resampling unit. Align separate area and frontier-member panels horizontally on the same percentage scale. |
| Where did the guest interact? | Spatial density map and a matched local structural view | Give the normalization, shell radius, orientation and coordinate source. |

Use a white 6.5-inch canvas, Arial 8 pt text, independent bold lowercase 12 pt panel letters, 0.7 pt axis frames and 3 pt major ticks. Place letters at a consistent inset. Put measurement conditions in a legend or axis when they help interpretation. Align the actual plot boxes, including colorbars and marginal distributions. Use a common physical figure width across the article and SI.

**Scheme 1** uses indigo #56669E, periwinkle #728AB9, lavender #9A9AB9, teal #50B9AE, mauve #CEA2B5, pink #F5B5BF, peach #F5CCBC and gold #F5DDB5. Retain MOF/COF marker identity across figures. In the GasoPhore example use NO indigo, CO mauve and H₂S teal. Small pale symbols need a darker edge. Check a grayscale print. Use gradients for subtle grouping or depth. Reserve uncertainty shading for a defined interval supported by data.

![Population scatter and marginals](../../assets/population.png)

**Research schematic.** Trace one question through skill selection, specimen identity, applicability, verified result retrieval or fresh computation, independent evaluation and hypothesis revision. Label arrows with actions. Use separate visual roles for memory, scientific tools and decision makers. Show the return arrow and its destination. Place the example next to the stage it changes. A subtle box fill can group related operations without competing with the arrow labels.

![A question, a selected skill and the route back from independent evaluation](../../assets/decision-loop.png)

**Follow one decision.** Start at the question and cover the box labels with your hand. Read only the arrows. A reader should still be able to describe what the agent requests, what the harness returns and where the hypothesis changes. Retrieval and computation have different costs and converge at independent evaluation.

![Measured crystallinity, diffraction patterns and changes in synthesis conditions](../../assets/experiments.png)

**Connect the metric to physical evidence.** In Zheng and colleagues’ Figure 3, the experiment-number trace gives the order of the acquisitions. Selected diffraction patterns let the reader inspect the measurement behind a favorable crystallinity index. The bottom row follows synthesis variables through the search. For an adsorption study, an independently repeated isotherm can play the same evidentiary role. [Original Figure 3](https://yaghi.berkeley.edu/pdfPublications/23GPTGroup.pdf) · [Credits](../../assets/CREDITS.md)

![Repeated acquisition trajectories in three crystal populations](../../assets/recovery.png)

**Show repeatability.** Give all three panels the same round axis and recovery scale. The pale bands show the range of panel means across two starting conditions. They describe sensitivity to initialization. A confidence interval for independent material families would require a different analysis. Keep a numerical baseline visible even when it wins.

Run the [plotting example](../../examples/plot.py) from its directory after installing Matplotlib, NumPy and Pillow and making Arial available. It writes an editable SVG, a 3900-pixel-wide PNG at 600 dpi and a PDF. Inspect the final exported images and the actual Word or PDF placement. Confirm that labels survive reduction, marginal axes align and structures fit inside their panels.

For a new plate, select an [illustrated example by data type](../../figure-examples/README.md). The [schematic skill](../draw-schematics/SKILL.md) covers research and chemical arrows. The [export checker](../../examples/check_artwork.py) measures the delivered pair at publication width. Inspect the installed regular and bold Arial faces. If a substitute is authorized, record the actual typeface and inspect the new text extents.

## Read fill and edge from the original

Open the exact submitted example by number through the [source index](../../figure-examples/submissions.md). Pick one visual variable per scientific distinction. A darker edge can keep a low-opacity categorical fill legible. Opposed hues identify categories, ordered lightness encodes an ordered quantity, and a translucent band encodes an interval only if its definition follows from the data. Reserve element and charge colors for their chemical meaning. Check the selected outline on white and on the actual fill. Inspect overlap, legend keys, axes and isolated panel letters at 6.5 inches. Plate 20 demonstrates a faint method-colored background, and plate 8 fills an experimentally defined area. The caption identifies the quantity encoded by each fill.

## Color pairings in the supplied figures

| Scientific use | How to draw it in the lab palette | Original to inspect |
| --- | --- | --- |
| Identify MOF and COF observations | Pair indigo #56669E with teal #50B9AE. Pair hue with circle and triangle so both classes remain distinguishable in grayscale. | Submitted plate 1, scheme board |
| Place an apparatus or domain inside a workflow | Use periwinkle #728AB9 for its outline and a light tint of the same hue for its interior. Keep the label in dark ink. Use a slightly darker side face only for a surface receding in depth. | Plate 18, reactor, and plate 19, task rows |
| Compare method trajectories | Keep the method color on the measured line and vary its dash or marker independently. A white-to-tint background can identify a panel. A data-derived band needs its own definition and independent units. | Plate 20, acquisition histories |
| Trace a chemical change | Carry a single hue from the actual edited atom or bond to the corresponding label. Keep unchanged atoms and bonds neutral. Retain formal charge signs. A pale region can locate a site without implying a concentration field. | Plates 5, 7 and 9, molecule-to-framework and species diagrams |
| Identify an integrated quantity | Use a thin edge on the measured trace and a lower-opacity fill only between the trace and the stated baseline or inlet level. Preserve a common scale. | Plate 8, breakthrough curves |
| Compare a dilute region with a crowded region | Use a monotonic lightness scale for density and a labeled colorbar. Preserve the sign and zero of a difference with a diverging map when the measurements support that interpretation. | Plate 1, heatmap and contours |

For a test rendering on white, a 15% sRGB tint of #56669E gives #E6E8F0 and a 25% tint of #50B9AE gives #D3EEEB when each channel is rounded to its nearest integer. These values are lab examples. The supplied works have their own palettes. Keep a solid stroke when a pale fill crosses another region. Alpha compositing changes the visible result at overlaps. The existing `transparent_wash` function in the [shared style module](../../examples/figure_style.py) creates an editable vector tint from white. Read the [original plate](../../figure-examples/submissions.md) before choosing the effect.

In a ball-and-stick scene, distinguish categorical chart colors from elemental color conventions. Oxygen is often red, nitrogen blue and sulfur yellow. The lab also uses oxygen pink, carbon light gray, nitrogen green and sulfur yellow when identified in the caption. Use the palette actually rendered, specify the metal and hydrogen treatment when relevant, and retain the same radii and element key across a structural comparison.

## Applying a palette

Select one of the [seven registered schemes](../../examples/palettes.json) for the scientific comparison. Scheme 1 is the default, Schemes 2–4 offer alternative contrasts, and Schemes 5–7 cover automation, reaction selectivity and reticular building units. Call `set_style(scheme=4)` and `palette(4)` from the [shared style module](../../examples/figure_style.py). The [seven worked editions](../../figure-examples/README.md#the-same-chemistry-in-seven-palettes) show identical data, a process, a molecular graph and a real metal coordination shell under each scheme. Preserve line and marker distinctions in grayscale. Keep colored atom identities fixed when a categorical fill changes. The [supplied boards](../../figure-examples/design-boards.md) preserve the examples exactly as delivered.

For PXRD and sorption, apply the [published figure conventions and laboratory stroke settings](references/pxrd-sorption.md). Proof the measured and calculated traces, marker interiors, pressure units and panel alignment at final size.
