# Published figures from reticular chemistry

41 figures and schemes open as images, and 17 open on the cited PDF page. The sources are *ACS Central Science* and *Nature Synthesis* papers in the [Yaghi group collection](https://yaghi.berkeley.edu/publications.html).

Each example links the chemical question to a skill, a procedure and the original figure credit. [Figure index](published-figures.json) and [extraction code](../examples/extract_published_figure.py).

## Algorithmic iterative reticular synthesis of zeolitic imidazolate framework crystals

Z. Rong, Z. Chen, F. Luong, S. Chheda, H. T. N. Luong, Z. Zheng, K. Greco, A. A. Alghamdi, K. H. Bui, T. Jaffrelot Inizan, T. Nguyen-Dang, H. H. Pham, D. D. Le, J. Sauer, V. B. T. Phung, J. T. Chayes, C. Borgs, M. Boley, L. El Ghaoui, O. M. Yaghi. *Nature Synthesis* (2026). [Published article](https://doi.org/10.1038/s44160-025-00939-9).

### Figure 1. Workflow for iterative crystal discovery

![Workflow for iterative crystal discovery](../assets/published/aires-1.png)

Identify which instrument returns the observation used to propose the next synthesis.

**Required inputs.** A registered objective, proposal rule, synthesis and characterization records, and feedback direction.

Original figure region cropped from the source page. © 2025 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 2](https://yaghi.berkeley.edu/pdfPublications/25AIRES.pdf#page=2). [Agent skill](../skills/draw-schematics/SKILL.md) and [example implementation](../examples/diagrams.py).

### Figure 2. Linker structures beside the initial ZIF population

![Linker structures beside the initial ZIF population](../assets/published/aires-2.png)

Carry a linker abbreviation from its molecular graph to the distribution of initial observations.

**Required inputs.** Verified free linkers, conditions and starting outcomes before acquisition.

Original figure region cropped from the source page. © 2025 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 4](https://yaghi.berkeley.edu/pdfPublications/25AIRES.pdf#page=4). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

### Figure 3. Discovery trajectories and the experiments that explain them

![Discovery trajectories and the experiments that explain them](../assets/published/aires-3.png)

Read the acquisition curves together with their molecular descriptors and sampled conditions.

**Required inputs.** Panel membership, starting experiments, round, acquired observations and the stated baseline.

Original figure region cropped from the source page. © 2025 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 5](https://yaghi.berkeley.edu/pdfPublications/25AIRES.pdf#page=5). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 4. Topology and crystal identity of newly discovered frameworks

![Topology and crystal identity of newly discovered frameworks](../assets/published/aires-4.png)

Pair the recognizable crystal, its solved framework and its abstract net while retaining the same identity.

**Required inputs.** Crystal identity, coordinates, coordination topology and source characterization.

Original figure region cropped from the source page. © 2025 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 7](https://yaghi.berkeley.edu/pdfPublications/25AIRES.pdf#page=7). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

## Pinpointing the Onset of Water Harvesting in Reticular Frameworks from Structure

Ha L. Nguyen, Andrea Darù, Saumil Chheda, Ali H. Alawadhi, S. Ephraim Neumann, Lifen Wang, Xuedong Bai, Majed O. Alawad, Christian Borgs, Jennifer T. Chayes, Joachim Sauer, Laura Gagliardi, Omar M. Yaghi. *ACS Central Science* (2025). [Published article](https://pubs.acs.org/doi/10.1021/acscentsci.4c01878).

### Figure 1. From the molecular graph to a pore cross-section

![From the molecular graph to a pore cross-section](../assets/published/water-onset-1.png)

Use a pore-normal projection to carry a chemically identified site from a bond diagram into the periodic solid.

**Required inputs.** Framework coordinates, layer orientation and the chemical identity of the pore wall.

Complete embedded figure. © 2025 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 2](https://yaghi.berkeley.edu/pdfPublications/25Pinpoint.pdf#page=2). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

### Figure 2. Uptake steps compared across three water sorbents

![Uptake steps compared across three water sorbents](../assets/published/water-onset-2.png)

Read the onset on a common relative-pressure axis while keeping adsorption and desorption distinct.

**Required inputs.** Measured isotherms, temperature, adsorbent identity and branch labels.

Complete embedded figure. © 2025 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 3](https://yaghi.berkeley.edu/pdfPublications/25Pinpoint.pdf#page=3). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 3. Local water sites within three distinct frameworks

![Local water sites within three distinct frameworks](../assets/published/water-onset-3.png)

Fade the extended solid while preserving each calculated water geometry and its neighboring atoms.

**Required inputs.** Guest coordinates, source calculation, host coordinates and viewing direction.

Complete embedded figure. © 2025 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 3](https://yaghi.berkeley.edu/pdfPublications/25Pinpoint.pdf#page=3). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/coordination_environments.py).

### Figure 4. A pore hydrophilicity index against the onset of filling

![A pore hydrophilicity index against the onset of filling](../assets/published/water-onset-4.png)

Treat measured onset humidity and the index derived from pore chemistry as separate quantities and identify each crystal.

**Required inputs.** The paper’s definition of its hydrophilicity index and measured onset humidity for each labeled crystal.

Complete embedded figure. © 2025 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 4](https://yaghi.berkeley.edu/pdfPublications/25Pinpoint.pdf#page=4). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

## ChatGPT Research Group for Optimizing the Crystallinity of MOFs and COFs

Zhiling Zheng, Oufan Zhang, Ha L. Nguyen, Nakul Rampal, Ali H. Alawadhi, Zichao Rong, Teresa Head-Gordon, Christian Borgs, Jennifer T. Chayes, Omar M. Yaghi. *ACS Central Science* (2023). [Published article](https://pubs.acs.org/doi/10.1021/acscentsci.3c01087).

### Figure 1. From the syntheses to phase identification

![From the syntheses to phase identification](../assets/published/crystallinity-1.png)

Follow each chemical identity from the reagents to its crystal characterization.

**Required inputs.** Verified reagent graphs, named products, sample histories and diffraction measurements.

Complete embedded figure. © 2023 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 2](https://yaghi.berkeley.edu/pdfPublications/23GPTGroup.pdf#page=2). [Agent skill](../skills/draw-schematics/SKILL.md) and [example implementation](../examples/diagrams.py).

### Figure 2. Responsibilities and feedback within a research team

![Responsibilities and feedback within a research team](../assets/published/crystallinity-2.png)

Trace which step is proposed, executed, observed and returned to the research model.

**Required inputs.** Actor assignments, data passed at each handoff and the recorded feedback.

Complete embedded figure. © 2023 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 3](https://yaghi.berkeley.edu/pdfPublications/23GPTGroup.pdf#page=3). [Agent skill](../skills/draw-schematics/SKILL.md) and [example implementation](../examples/diagrams.py).

### Figure 3. Iteration, diffraction and the changing synthesis conditions

![Iteration, diffraction and the changing synthesis conditions](../assets/published/crystallinity-3.png)

Connect a point on the experimental history to its individual diffraction pattern and reaction parameters.

**Required inputs.** Experiment identifiers, profile data, acquisition order and the crystallinity measure.

Complete embedded figure. © 2023 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 4](https://yaghi.berkeley.edu/pdfPublications/23GPTGroup.pdf#page=4). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 4. Neighborhoods in a synthesis search space

![Neighborhoods in a synthesis search space](../assets/published/crystallinity-4.png)

Compare the embedding legend with the experimental classes before interpreting a cluster.

**Required inputs.** One recipe per observation, its original features, embedding procedure and class labels.

Complete embedded figure. © 2023 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 5](https://yaghi.berkeley.edu/pdfPublications/23GPTGroup.pdf#page=5). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 5. Porosity compared across routes to the same material

![Porosity compared across routes to the same material](../assets/published/crystallinity-5.png)

Match both sorption branches for each preparation and keep the normalization visible.

**Required inputs.** Activated sample identities, isotherms, branch labels, gas and temperature.

Complete embedded figure. © 2023 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 6](https://yaghi.berkeley.edu/pdfPublications/23GPTGroup.pdf#page=6). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

## MOF Linker Extension Strategy for Enhanced Atmospheric Water Harvesting

Nikita Hanikel, Daria Kurandina, Saumil Chheda, Zhiling Zheng, Zichao Rong, S. Ephraim Neumann, Joachim Sauer, J. Ilja Siepmann, Laura Gagliardi, Omar M. Yaghi. *ACS Central Science* (2023). [Published article](https://pubs.acs.org/doi/10.1021/acscentsci.3c00018).

### Figure 1. How linker extension changes the geometry available to water

![How linker extension changes the geometry available to water](../assets/published/linker-extension-1.png)

Use corresponding views and color the same building unit consistently before comparing water arrangements.

**Required inputs.** Periodic coordinates, equivalent viewing directions and identified water sites.

Complete embedded figure. © 2023 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 2](https://yaghi.berkeley.edu/pdfPublications/23LAX.pdf#page=2). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

### Figure 2. Structural identity and the measured sorption response

![Structural identity and the measured sorption response](../assets/published/linker-extension-2.png)

Place the structural comparison next to the property that changes upon linker extension.

**Required inputs.** Sample preparation, diffraction and gas or water sorption with conditions.

Complete embedded figure. © 2023 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 3](https://yaghi.berkeley.edu/pdfPublications/23LAX.pdf#page=3). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 3. Water sorption across alternative linker configurations

![Water sorption across alternative linker configurations](../assets/published/linker-extension-3.png)

Keep the modeled configurations and their independent experimental reference distinguishable at the isotherm step.

**Required inputs.** Specific configurations, calculated isotherms and the measured comparison.

Complete embedded figure. © 2023 the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF p. 5](https://yaghi.berkeley.edu/pdfPublications/23LAX.pdf#page=5). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

## Hydrazine-Hydrazide-Linked Covalent Organic Frameworks for Water Harvesting

Ha L. Nguyen, Cornelius Gropp, Nikita Hanikel, Anna Möckel, Alicia Lund, Omar M. Yaghi. *ACS Central Science* (2022). [Published article](https://pubs.acs.org/doi/10.1021/acscentsci.2c00398).

### Scheme 1. Linkage transformation in a COF synthesis scheme

![Linkage transformation in a COF synthesis scheme](../assets/published/hydrazide-s1.jpg)

Carry the changed atoms through the reaction and leave the rest of the building unit legible.

**Required inputs.** Explicit precursor, incorporated linkage and product graphs.

Complete embedded figure. © 2022 the authors. [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). [PDF p. 1](https://yaghi.berkeley.edu/pdfPublications/22COFWater.pdf#page=1). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

### Scheme 2. One transformation across three network topologies

![One transformation across three network topologies](../assets/published/hydrazide-s2.jpg)

Trace the same chemical transformation across hcb, sql and dia networks at a comparable visual scale.

**Required inputs.** Building-block graphs, reported topology and connectivity for each network.

Complete embedded figure. © 2022 the authors. [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). [PDF p. 2](https://yaghi.berkeley.edu/pdfPublications/22COFWater.pdf#page=2). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

### Figure 1. Water adsorption and desorption at several temperatures

![Water adsorption and desorption at several temperatures](../assets/published/hydrazide-1.jpg)

Identify which series changes temperature and which changes material within the same plot.

**Required inputs.** Two preparations, branch identities, temperature and pressure normalization.

Complete embedded figure. © 2022 the authors. [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). [PDF p. 3](https://yaghi.berkeley.edu/pdfPublications/22COFWater.pdf#page=3). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 2. Hydrazine and hydrazide water isotherms compared

![Hydrazine and hydrazide water isotherms compared](../assets/published/hydrazide-2.jpg)

Keep branch direction and material identity legible where the curves cross.

**Required inputs.** Reported water isotherms and preparation identities at the common temperature.

Complete embedded figure. © 2022 the authors. [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). [PDF p. 4](https://yaghi.berkeley.edu/pdfPublications/22COFWater.pdf#page=4). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 3. Interpenetration, linkage oxidation and powder diffraction

![Interpenetration, linkage oxidation and powder diffraction](../assets/published/hydrazide-3.jpg)

Carry the interpenetration model into the diffraction comparison before assigning the extent of interlocking.

**Required inputs.** Candidate periodic models, oxidation state, measured diffraction and calculated patterns.

Complete embedded figure. © 2022 the authors. [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). [PDF p. 5](https://yaghi.berkeley.edu/pdfPublications/22COFWater.pdf#page=5). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

## Standard Practices of Reticular Chemistry

Cornelius Gropp, Stefano Canossa, Stefan Wuttke, Felipe Gándara, Qiaowei Li, Laura Gagliardi, Omar M. Yaghi. *ACS Central Science* (2020). [Published article](https://pubs.acs.org/doi/10.1021/acscentsci.0c00592).

**ACS AuthorChoice.** These figure extracts are shared for noncommercial research and education. This is an unofficial adaptation of an article that appeared in an ACS publication. ACS has not endorsed the content of this adaptation or the context of its use. [Publisher terms](https://pubs.acs.org/page/policy/authorchoice/index.html).

### Figure 1. Geographical spread of reticular chemistry research

![Geographical spread of reticular chemistry research](../assets/published/reticular-practice-1.png)

Compare institution locations across years under the same search and affiliation rules.

**Required inputs.** Dated publications, search terms, corresponding-author affiliations and geographical units.

Complete embedded figure. © 2020 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 2](https://yaghi.berkeley.edu/pdfPublications/20Standard.pdf#page=2). [Agent skill](../skills/draw-schematics/SKILL.md) and [example implementation](../examples/diagrams.py).

### Figure 2. From building blocks to structural and property evidence

![From building blocks to structural and property evidence](../assets/published/reticular-practice-2.png)

Follow a branch from a named chemical operation to the measurement that establishes its outcome.

**Required inputs.** Chemical operations, expected evidence and actual characterization.

Complete embedded figure. © 2020 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 3](https://yaghi.berkeley.edu/pdfPublications/20Standard.pdf#page=3). [Agent skill](../skills/draw-schematics/SKILL.md) and [example implementation](../examples/diagrams.py).

### Figure 3. Experimental and modeled diffraction patterns

![Experimental and modeled diffraction patterns](../assets/published/reticular-practice-3.png)

Distinguish observations, model and residual in the same diffraction coordinates.

**Required inputs.** Measured pattern, structural or profile model, wavelength and equivalent horizontal scales.

Complete embedded figure. © 2020 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 7](https://yaghi.berkeley.edu/pdfPublications/20Standard.pdf#page=7). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 4. Spatial characterization of composition in mixed-metal ZIFs

Read the original paper's figure-specific Royal Society of Chemistry credit.

**Required inputs.** Recorded samples, compositional map and original image credit.

Original artwork and figure credit at the linked source. [PDF p. 8](https://yaghi.berkeley.edu/pdfPublications/20Standard.pdf#page=8). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

### Figure 5. Electron microscopy and simulated projections

Read the separate Royal Society of Chemistry image credit alongside the published figure.

**Required inputs.** Experimental image, crystal orientation, scale and source permission.

Original artwork and figure credit at the linked source. [PDF p. 9](https://yaghi.berkeley.edu/pdfPublications/20Standard.pdf#page=9). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

### Figure 6. Adsorption data and selection of an analysis interval

![Adsorption data and selection of an analysis interval](../assets/published/reticular-practice-6.png)

Keep the primary isotherm and the transformation used to fit its selected pressure interval together.

**Required inputs.** Gas, temperature, sorbent, measured pressures and selection rule.

Complete embedded figure. © 2020 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 10](https://yaghi.berkeley.edu/pdfPublications/20Standard.pdf#page=10). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 7. Building blocks, an extended pore and a net

![Building blocks, an extended pore and a net](../assets/published/reticular-practice-7.png)

Carry one color and attachment through the molecular building unit, extended structure and abstract topology.

**Required inputs.** Typed building blocks, periodic coordinates and net assignment.

Complete embedded figure. © 2020 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 14](https://yaghi.berkeley.edu/pdfPublications/20Standard.pdf#page=14). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

### Figure 8. Representations of a single ZIF framework

![Representations of a single ZIF framework](../assets/published/reticular-practice-8.png)

Choose a representation by the chemical question and hold the structure identity fixed across views.

**Required inputs.** ZIF-8 coordinates, camera, atom-visibility rule and coordinated nodes.

Complete embedded figure. © 2020 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 15](https://yaghi.berkeley.edu/pdfPublications/20Standard.pdf#page=15). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

## Metal–Organic Frameworks for Water Harvesting from Air, Anywhere, Anytime

Wentao Xu, Omar M. Yaghi. *ACS Central Science* (2020). [Published article](https://pubs.acs.org/doi/10.1021/acscentsci.0c00678).

**ACS AuthorChoice.** These figure extracts are shared for noncommercial research and education. This is an unofficial adaptation of an article that appeared in an ACS publication. ACS has not endorsed the content of this adaptation or the context of its use. [Publisher terms](https://pubs.acs.org/page/policy/authorchoice/index.html).

### Figure 1. Air conditions on a psychrometric chart

![Air conditions on a psychrometric chart](../assets/published/water-climate-1.png)

Read the effect of changing temperature on a stated humidity variable from a physical state diagram.

**Required inputs.** Humidity definition, dry-bulb temperature and reference conditions.

Complete embedded figure. © 2020 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 2](https://yaghi.berkeley.edu/pdfPublications/20WaterOutlook.pdf#page=2). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 2. The adsorption step and operating humidity

![The adsorption step and operating humidity](../assets/published/water-climate-2.png)

Connect a steep step in a sorption curve to the humidity available in an operating cycle.

**Required inputs.** Gas temperature, isotherm branch and operating relative humidity.

Complete embedded figure. © 2020 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 3](https://yaghi.berkeley.edu/pdfPublications/20WaterOutlook.pdf#page=3). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 3. Development of atmospheric water harvesters

Inspect labeled photographs and diagrams in their published context.

**Required inputs.** Original device images, operating principles and credits.

Original artwork and figure credit at the linked source. [PDF p. 3](https://yaghi.berkeley.edu/pdfPublications/20WaterOutlook.pdf#page=3). [Agent skill](../skills/draw-schematics/SKILL.md) and [example implementation](../examples/diagrams.py).

### Figure 4. Geography of modeled harvesting productivity

Read the climate inputs alongside the geographical productivity estimate.

**Required inputs.** Temperature and humidity data, geographic attribution and productivity assumptions.

Original artwork and figure credit at the linked source. [PDF p. 5](https://yaghi.berkeley.edu/pdfPublications/20WaterOutlook.pdf#page=5). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

## Rapid Cycling and Exceptional Yield in a Metal-Organic Framework Water Harvester

Nikita Hanikel, Mathieu S. Prévot, Farhad Fathieh, Eugene A. Kapustin, Hao Lyu, Haoze Wang, Nicolas J. Diercks, T. Grant Glover, Omar M. Yaghi. *ACS Central Science* (2019). [Published article](https://pubs.acs.org/doi/10.1021/acscentsci.9b00745).

**ACS AuthorChoice.** These figure extracts are shared for noncommercial research and education. This is an unofficial adaptation of an article that appeared in an ACS publication. ACS has not endorsed the content of this adaptation or the context of its use. [Publisher terms](https://pubs.acs.org/page/policy/authorchoice/index.html).

### Figure 1. Sorption response and a dynamic loading and unloading experiment

![Sorption response and a dynamic loading and unloading experiment](../assets/published/rapid-water-1.png)

Locate the humidity step in the isotherm and follow the corresponding gain and loss of water in the layer.

**Required inputs.** Thin-layer sample, water isotherm and time-resolved humidity and temperature conditions.

Complete embedded figure. © 2019 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 2](https://yaghi.berkeley.edu/pdfPublications/19RapidWaterHarvest.pdf#page=2). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 2. Water isotherms of competing adsorbents

![Water isotherms of competing adsorbents](../assets/published/rapid-water-2.png)

Compare the shapes of filling steps at one temperature before interpreting the rankings.

**Required inputs.** Identified adsorbents and water isotherms with uniform units.

Complete embedded figure. © 2019 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 2](https://yaghi.berkeley.edu/pdfPublications/19RapidWaterHarvest.pdf#page=2). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 3. Measured sorption traces and an exponential fit

![Measured sorption traces and an exponential fit](../assets/published/rapid-water-3.png)

Follow an adsorption transient to the range used for the fit and retain the trace whose uptake could not support a fit.

**Required inputs.** Raw mass-change traces, fit range, adsorption humidity and desorption temperature.

Complete embedded figure. © 2019 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 3](https://yaghi.berkeley.edu/pdfPublications/19RapidWaterHarvest.pdf#page=3). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 4. A device cycle connected to its instrument readings

![A device cycle connected to its instrument readings](../assets/published/rapid-water-4.png)

Track the bed through adsorption and desorption, then identify the sensor reading corresponding to each stage.

**Required inputs.** Device layout, sensor locations, operating sequence and timing.

Complete embedded figure. © 2019 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 4](https://yaghi.berkeley.edu/pdfPublications/19RapidWaterHarvest.pdf#page=4). [Agent skill](../skills/draw-schematics/SKILL.md) and [example implementation](../examples/diagrams.py).

### Figure 5. Field cycles connected to changing ambient conditions

![Field cycles connected to changing ambient conditions](../assets/published/rapid-water-5.png)

Keep ambient conditions and the water-collection record on the same clock.

**Required inputs.** Field timestamps, temperature, humidity and collected water.

Complete embedded figure. © 2019 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 6](https://yaghi.berkeley.edu/pdfPublications/19RapidWaterHarvest.pdf#page=6). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

## Conceptual Advances from Werner Complexes to Metal–Organic Frameworks

Christian S. Diercks, Markus J. Kalmutzki, Nicolas J. Diercks, Omar M. Yaghi. *ACS Central Science* (2018). [Published article](https://pubs.acs.org/doi/10.1021/acscentsci.8b00677).

**ACS AuthorChoice.** These figure extracts are shared for noncommercial research and education. This is an unofficial adaptation of an article that appeared in an ACS publication. ACS has not endorsed the content of this adaptation or the context of its use. [Publisher terms](https://pubs.acs.org/page/policy/authorchoice/index.html).

### Figure 1. Timeline of coordination chemistry

Inspect the historical figures and their placement on the original page.

**Required inputs.** Primary chronology and any separately sourced portraits.

Original artwork and figure credit at the linked source. [PDF p. 2](https://yaghi.berkeley.edu/pdfPublications/WernertoMOF.pdf#page=2). [Agent skill](../skills/draw-schematics/SKILL.md) and [example implementation](../examples/diagrams.py).

### Figure 2. Node connectivity and reticular synthesis

![Node connectivity and reticular synthesis](../assets/published/coordination-2.png)

Match the attachment geometry of the metal building unit to the connectivity of the depicted net.

**Required inputs.** Coordination geometry, linker connectivity and verified network identity.

Complete embedded figure. © 2018 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 3](https://yaghi.berkeley.edu/pdfPublications/WernertoMOF.pdf#page=3). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/coordination_environments.py).

### Figure 3. Organic and metal-centered postsynthesis chemistry

![Organic and metal-centered postsynthesis chemistry](../assets/published/coordination-3.png)

Draw changes to the linker and changes at the metal as distinct chemical operations.

**Required inputs.** Original and modified ligands, connection points and metal coordination.

Complete embedded figure. © 2018 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 4](https://yaghi.berkeley.edu/pdfPublications/WernertoMOF.pdf#page=4). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/coordination_environments.py).

### Figure 4. Spatial alignment of pore-bound functional groups

![Spatial alignment of pore-bound functional groups](../assets/published/coordination-4.png)

Locate the interacting groups within the extended framework so their relative positions carry the argument.

**Required inputs.** Functional-group identities, framework structure and neighboring positions.

Complete embedded figure. © 2018 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 5](https://yaghi.berkeley.edu/pdfPublications/WernertoMOF.pdf#page=5). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/coordination_environments.py).

### Figure 5. Chemical heterogeneity within reticular frameworks

![Chemical heterogeneity within reticular frameworks](../assets/published/coordination-5.png)

Preserve the distinction between a mixed building unit and a distribution of units through the solid.

**Required inputs.** Metal and linker identities, site model and evidence of positional order.

Complete embedded figure. © 2018 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 6](https://yaghi.berkeley.edu/pdfPublications/WernertoMOF.pdf#page=6). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/coordination_environments.py).

## Molecular Retrofitting Adapts a Metal−Organic Framework to Extreme Pressure

Eugene A. Kapustin, Seungkyu Lee, Ahmad S. Alshammari, Omar M. Yaghi. *ACS Central Science* (2017). [Published article](https://pubs.acs.org/doi/10.1021/acscentsci.7b00169).

**ACS AuthorChoice.** These figure extracts are shared for noncommercial research and education. This is an unofficial adaptation of an article that appeared in an ACS publication. ACS has not endorsed the content of this adaptation or the context of its use. [Publisher terms](https://pubs.acs.org/page/policy/authorchoice/index.html).

### Figure 1. From an architectural analogy to molecular retrofitting

Inspect the original combination of a building photograph and molecular illustrations.

**Required inputs.** Original image credits and specific chemical correspondence.

Original artwork and figure credit at the linked source. [PDF p. 2](https://yaghi.berkeley.edu/pdfPublications/Girders.pdf#page=2). [Agent skill](../skills/draw-schematics/SKILL.md) and [example implementation](../examples/diagrams.py).

### Figure 2. Framework reinforcement by an additional strut

![Framework reinforcement by an additional strut](../assets/published/retrofitting-2.png)

Place the added strut relative to the complete metal cluster in matched framework views.

**Required inputs.** Unmodified and retrofitted structures, matched camera and building-unit graphs.

Complete embedded figure. © 2017 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 3](https://yaghi.berkeley.edu/pdfPublications/Girders.pdf#page=3). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/coordination_environments.py).

### Figure 3. Unit-cell response to applied pressure

![Unit-cell response to applied pressure](../assets/published/retrofitting-3.png)

Compare directional cell-parameter changes with the pressure history of each crystal.

**Required inputs.** Pressure, cell dimensions, individual crystal or branch identities and uncertainty.

Complete embedded figure. © 2017 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 4](https://yaghi.berkeley.edu/pdfPublications/Girders.pdf#page=4). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

## Crystalline coumarin-linked covalent organic frameworks

Heyang Zhang, Zihui Zhou, Chenhui Zhu, Omar M. Yaghi. *Nature Synthesis* (2025). [Published article](https://doi.org/10.1038/s44160-025-00859-8).

### Figure 1. Building units and a coumarin linkage transformation

See how a new ring closure is located in both a small-molecule model and a framework.

**Required inputs.** Confirmed precursor and transformed linkage graphs.

Original artwork and figure credit at the linked source. [PDF p. 2](https://yaghi.berkeley.edu/pdfPublications/25Coumarin.pdf#page=2). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

### Figure 2. Diffraction refinement and structural assignment

Read the proposed layer model with the measured profile and residual.

**Required inputs.** Measured diffraction, candidate structure and refinement.

Original artwork and figure credit at the linked source. [PDF p. 3](https://yaghi.berkeley.edu/pdfPublications/25Coumarin.pdf#page=3). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 3. Independent evidence for conversion of a linkage

Compare complementary spectra on matched samples before assigning conversion.

**Required inputs.** Material-specific spectra, assignments and independent evidence.

Original artwork and figure credit at the linked source. [PDF p. 4](https://yaghi.berkeley.edu/pdfPublications/25Coumarin.pdf#page=4). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

### Figure 4. Isoreticular comparison of four coumarin COFs

Keep common structural features aligned so the altered building unit is clearly visible.

**Required inputs.** Building units, linkage identities and topology.

Original artwork and figure credit at the linked source. [PDF p. 5](https://yaghi.berkeley.edu/pdfPublications/25Coumarin.pdf#page=5). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

### Figure 5. Matched structural measurements across a COF series

Inspect the sample identity and model attached to each experimental pattern.

**Required inputs.** Chemical identity, diffraction data, model and acquisition conditions.

Original artwork and figure credit at the linked source. [PDF p. 6](https://yaghi.berkeley.edu/pdfPublications/25Coumarin.pdf#page=6). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

## Catenated covalent organic frameworks constructed from polyhedra

Tianqiong Ma, Yi Zhou, Christian S. Diercks, Junpyo Kwon, Felipe Gándara, Hao Lyu, Nikita Hanikel, Pilar Pena-Sánchez, Yuzhong Liu, Nicolas J. Diercks, Robert O. Ritchie, Davide M. Proserpio, Osamu Terasaki, Omar M. Yaghi. *Nature Synthesis* (2023). [Published article](https://doi.org/10.1038/s44160-022-00224-z).

### Figure 1. Interlocking polyhedra and a catenation strategy

Identify the discrete ring or polyhedron before tracing an interlock across neighboring units.

**Required inputs.** Verified component graphs, network connectivity and structural model.

Original artwork and figure credit at the linked source. [PDF p. 3](https://yaghi.berkeley.edu/pdfPublications/23catenatedCOF.pdf#page=3). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

### Figure 2. Crystal structure of catena-COF-805 from several directions

Keep a local crossing identifiable as the viewing direction and extent change.

**Required inputs.** Crystal structure, selected polyhedra and camera directions.

Original artwork and figure credit at the linked source. [PDF p. 4](https://yaghi.berkeley.edu/pdfPublications/23catenatedCOF.pdf#page=4). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

### Figure 3. Projections and microscopy of catena-COF-805

Match a recorded zone-axis image with the structural projection for that axis.

**Required inputs.** Experimental images, scale and corresponding projections.

Original artwork and figure credit at the linked source. [PDF p. 5](https://yaghi.berkeley.edu/pdfPublications/23catenatedCOF.pdf#page=5). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

### Figure 4. Projections and microscopy of catena-COF-806

Compare the distinct material using the same rules for scale and projection.

**Required inputs.** Experimental images, material identity, orientation and scale.

Original artwork and figure credit at the linked source. [PDF p. 6](https://yaghi.berkeley.edu/pdfPublications/23catenatedCOF.pdf#page=6). [Agent skill](../skills/render-structures/SKILL.md) and [example implementation](../examples/reticular_drawing.py).

### Figure 5. Refined diffraction profiles and 3D catenated models

Connect each profile to its identifiable model and retain the residual and reflection indicators.

**Required inputs.** Powder patterns, refined models, wavelengths and residuals.

Original artwork and figure credit at the linked source. [PDF p. 7](https://yaghi.berkeley.edu/pdfPublications/23catenatedCOF.pdf#page=7). [Agent skill](../skills/plot-figures/SKILL.md) and [example implementation](../examples/gallery_plots.py).

## The Development of Global Science

Kyle E. Cordova, Hiroyasu Furukawa, Omar M. Yaghi. *ACS Central Science* (2015). [Published article](https://pubs.acs.org/doi/10.1021/acscentsci.5b00028).

**ACS AuthorChoice.** These figure extracts are shared for noncommercial research and education. This is an unofficial adaptation of an article that appeared in an ACS publication. ACS has not endorsed the content of this adaptation or the context of its use. [Publisher terms](https://pubs.acs.org/page/policy/authorchoice/index.html).

### Figure 1. Scientific mentorship and historical lineage

Inspect the historical portraits at the publication.

**Required inputs.** Dated relationships and individual portrait credits.

Original artwork and figure credit at the linked source. [PDF p. 2](https://yaghi.berkeley.edu/pdfPublications/15-globalscience.pdf#page=2). [Agent skill](../skills/draw-schematics/SKILL.md) and [example implementation](../examples/diagrams.py).

### Scheme 1. Distribution of research and mentoring roles

![Distribution of research and mentoring roles](../assets/published/global-science-s1.png)

Follow the direction of exchange between participating laboratories.

**Required inputs.** Roles, shared research activities and mentoring relationships.

Complete embedded figure. © 2015 American Chemical Society. [ACS AuthorChoice](https://pubs.acs.org/page/policy/authorchoice/index.html). [PDF p. 3](https://yaghi.berkeley.edu/pdfPublications/15-globalscience.pdf#page=3). [Agent skill](../skills/draw-schematics/SKILL.md) and [example implementation](../examples/diagrams.py).
