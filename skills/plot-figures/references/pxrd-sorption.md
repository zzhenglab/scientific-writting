# PXRD and sorption figures

For these two measurement families, follow the visual conventions in the cited Yaghi-group panels. Select the reference that answers the same scientific question. The physical stroke settings below are laboratory defaults for reproducing that hierarchy at publication size.

## Select the comparison

| Published figure | What the reader can distinguish | What to carry into a new drawing |
| --- | --- | --- |
| [COF-284 and COF-285, Figure 2](https://yaghi.berkeley.edu/pdfPublications/24CarbonCOF.pdf#page=2) | Corresponding reflections in two Pawley refinements | Place equal-width frames side by side on a common angular scale. Overlay observed and calculated profiles, offset the difference below, and give Bragg ticks their own row. Label only indexed reflections used in the argument. |
| [Hydrazine and hydrazide COFs, Figure 2](https://doi.org/10.1021/acscentsci.2c00398) | A shift in pore filling at one temperature | Overlay samples on the same axes. Keep one color per material across both branches. Filled circles denote adsorption and open circles denote desorption. |
| [COF-1000, Figure 2a–f](https://yaghi.berkeley.edu/pdfPublications/26COF1000.pdf#page=2) | Crystal order, accessible porosity and dilute-gas uptake | Put the diffraction profile alongside the nitrogen isotherm. Use an inset for the low-pressure portion of the carbon dioxide isotherm. Give cycling its own axis because the independent variable changes. |

## Draw and proof at publication width

Use a white field, a closed 0.7 pt frame, 3 pt major ticks and aligned plot interiors. Begin with 1.2 pt isotherm lines and 4 pt markers. In a dense refinement, try a 0.7 pt calculated profile and a 0.6 pt difference trace. Inspect the closest pair of peaks and an open desorption symbol at final size. Both the peak separation and the white marker center should survive export. Keep the legend in open space away from the uptake step. [Shared plotting settings](../../../examples/figure_style.py)

**PXRD.** Give the horizontal axis as 2θ in degrees and specify the radiation. State normalization or offsets when comparing patterns. In Scheme 1, an indigo experimental trace, dark calculated profile, teal difference trace and short mauve Bragg ticks provide four distinct roles. Experimental points over a continuous calculated profile can reveal small discrepancies. For a measured pattern compared with a simulation, identify the simulated model. Reserve fit statistics and refinement residuals for an actual fit.

**Sorption.** Preserve acquisition order within each measured branch. Label gas, temperature, uptake basis and the pressure variable. Water vapor commonly uses relative pressure; a dilute gas comparison may require absolute pressure in mbar. Connect points within each measured branch only. Plot isolated pressure calculations as individual symbols. Where the two materials nearly coincide, assign a second marker shape to one material and keep the filled/open branch convention. If comparing temperatures for one sample, give temperature the color channel and state it in the legend.

## Choose the sentence that the figure supports

**Results.** “At 25 °C, oxidation shifted the water-filling step from approximately 52% to 42% relative humidity, while the plateau uptake decreased from 0.75 to 0.70 g g⁻¹.” The step position and the plateau describe different properties. Naming both gives the reader the chemical consequence of the modification. [Nguyen et al., Figure 2](https://doi.org/10.1021/acscentsci.2c00398)

**Caption.** “Water sorption isotherms of Py-COF-2D and COF-482-hydrazide at 25 °C, with filled and open circles denoting adsorption and desorption, respectively.” Use the Results paragraph for interpretation. For PXRD, name the preparation and fit in the caption and explain in the Results which reflections discriminate the structural models.
