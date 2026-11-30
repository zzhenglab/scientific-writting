---
name: plot-figures
description: Choose plots, draw scientific schematics, apply Scheme 1 and export aligned vector and print artwork.
---

# Plot selection and scientific schematics

Write the comparison and independent unit above the data table before opening a plotting tool. A scatter plot shows association, a paired plot shows change within a specimen, a spatial map locates an interaction, and an acquisition trajectory shows what was known after each round.

| Scientific question | Figure and encoding | Verification |
| --- | --- | --- |
| Does pore size explain uptake? | Scatter first, marginal histograms with shared bin edges, MOF circles and COF triangles | Count plotted preparations after filtering both coordinates. Label pressure, units and any nonlinear scale. |
| Does a functional group shift loading? | Individual publication-level estimates with median and quartiles. Place the molecular fragment beneath its group. | Report independent source families. Use a vertical box plot when a meaningful distribution exists. |
| Does a perturbation transfer? | Paired points for matched controls, a heatmap for replicate ratios or a lollipop plot for individual effects | Identify the reference state, interval definition and independent hosts. |
| Does acquisition improve discovery? | Best objective or regret versus round or core-hours. Show faint individual trajectories, a clear aggregate and a translucent band when repeats exist. | Define the band and resampling unit. Align separate area and frontier-member panels horizontally on the same percentage scale. |
| Where did the guest interact? | Spatial density map and a matched local structural view | Give the normalization, shell radius, orientation and coordinate source. |

Use a white 6.5-inch canvas, Arial 8 pt text, independent bold lowercase 12 pt panel letters, 0.7 pt axis frames and 3 pt major ticks. Place letters at a consistent inset. Keep descriptive panel titles, explanatory headlines and decorative text out of plotting areas. Put measurement conditions in a legend or axis when they help interpretation. Align the actual plot boxes, including colorbars and marginal distributions. Use a common physical figure width across the article and SI.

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
