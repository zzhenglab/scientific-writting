# Scientific figure gallery

The [a–z guide](graphic-atlas.md) pairs thirteen published crops with thirteen original plots and structural examples. Open the [four illustrated plates](../README.md#color-schemes-and-graphic-examples) to compare marks, curves, shading, insets and legends.

Choose a plate by the evidence in hand. Start with a [published figure](published-figures.md) for the chemical comparison or an [original laboratory design board](design-boards.md) for its palette, layout and structural detail. The executable plates below connect those decisions to measurements, molecular graphs and coordinates. The [submitted reference collection](submissions.md) preserves the original order, source and corresponding public artwork for every supplied image. The [source credits](../assets/CREDITS.md) identify published material. Use the exported SVG for editing and the 600 dpi PNG for placement.

## Reproduce a plate

Use Python 3.11 or newer and install the packages listed in [requirements](../examples/requirements.txt). For the gallery plots run `python examples/gallery_plots.py`. For the inferential examples run `python examples/statistics_plate.py`. For the workflow and small-molecule plates run `python examples/diagrams.py`. For a COF pore, run the [upstream COFdraw skill and inspect the chemistries at journal scale](../skills/render-structures/references/cofdraw-schemes.md). For coordinate scenes run `python examples/structures.py --cache coordinates`. The last command fetches the source CIFs on its first run and reuses the local files thereafter. [Plotting style module](../examples/figure_style.py)

## Plotting and atom colors

![Seven laboratory palettes and an independent element key for three-dimensional structures](../assets/gallery/palettes.png)

Scheme 1 is the default. Reserve strong indigo and teal for foreground traces, with pale fills for secondary structure. Use shape for MOF/COF comparisons. For the GasoPhore demonstration use indigo for NO, mauve for CO and teal for H₂S. A gradient carrying a measured value needs its normalization and colorbar. A schematic wash carries no quantitative scale. [Editable palette card](../assets/gallery/palettes.svg) and [source](../examples/palettes.py).

### The same chemistry in seven palettes

![Empirical loading distributions, paired-density map, structure-selection workflow, organic precursor and zinc coordination environment in Scheme 1](../assets/gallery/palette-example-1.png)

**Figure.** Color assignments across quantitative data and chemical illustrations. (a) Empirical loading distributions for 1,581 prepared structures at 298 K and 0.30 bar. (b) Counts for the same paired NO and CO calculations in bins of 0.05 mmol per gram. (c) The selection that connects a periodic CIF to its coordination shell. (d) The free triformylphloroglucinol precursor with its ring highlighted. (e) Four oxygen neighbors coordinate zinc in IRMOF-1. Zinc is slate blue, oxygen pink and carbon gray. Hydrogen atoms are omitted from the coordination view.

Only the graphical encoding varies across these seven editions. Select an editable plate by palette: [Scheme 1](../assets/gallery/palette-example-1.svg) / [Scheme 2](../assets/gallery/palette-example-2.svg) / [Scheme 3](../assets/gallery/palette-example-3.svg) / [Scheme 4](../assets/gallery/palette-example-4.svg) / [Scheme 5](../assets/gallery/palette-example-5.svg) / [Scheme 6](../assets/gallery/palette-example-6.svg) / [Scheme 7](../assets/gallery/palette-example-7.svg). In a new figure, select a dark outline separately from the light interior of each group. Preserve the atom key across related structures. Run `python examples/palette_applications.py --scheme 4 --cache coordinates` to apply a chosen scheme. [Plotting source](../examples/palette_applications.py), [palette definitions](../examples/palettes.json) and [input loadings](../examples/paired-loadings.csv).

## Population comparisons

![Population comparisons, six labeled examples](../assets/gallery/population-methods.png)

The released paired data contain 1,581 prepared structures with calculated NO and CO loadings at 298 K and 0.30 bar. One row is one preparation. The sample is the same in panels a–e. All rescaling and units refer to those input fields. [Editable plate](../assets/gallery/population-methods.svg) and [reproduction source](../examples/gallery_plots.py).

| Panel and example | Data and independent unit | Encoding and reproduction decision |
| --- | --- | --- |
| **a** Joint scatter and marginals | A pair of gas loadings in the same host | Put one point per preparation in the main axes and use identical bin boundaries and scale for the top and right marginals. |
| **b** Hexagonal density | The same paired observations at high density | Color occupied bins by their counts on a logarithmic scale. The inset scale names two count levels. A sparse bin can still contain a consequential outlier. |
| **c** Grouped boxes and individual observations | One loading per gas per preparation | Show median and quartiles with 1.5-IQR whiskers. Overlay every 25th input row for legibility and report that thinning. The next panel restores pairing. |
| **d** Signed paired differences | One CO minus NO value per preparation | Keep the zero reference visible. A shift in the center and a tail of extreme differences answer separate questions. |
| **e** Cumulative loading distributions | Empirical fractions over preparations | Use common support and identify the gas in the legend. Close agreement in the marginal curves can coexist with differences in the paired results. |
| **f** Connected observations | Ten deterministic rows spanning the input order | Trace each host across the two gases. The examples illustrate pairing. The full population distribution remains in the earlier panels. |

## Adsorption, diffraction and spectroscopy

![Adsorption, diffraction and spectroscopy, six labeled examples](../assets/gallery/measurement-methods.png)

Panel a replots eight independently reported condition values (two materials at four humidities) from Chen et al. Panels b–f use defined analytical models or synthetic signals. The curves and peaks in those panels are illustrations. The [published data source](https://doi.org/10.1021/jacs.3c14125) gives distinct static and breakthrough measurements. [Editable plate](../assets/gallery/measurement-methods.svg) and [reproduction source](../examples/gallery_plots.py).

| Panel and example | Data and independent unit | Encoding and reproduction decision |
| --- | --- | --- |
| **a** Humidity and breakthrough uptake | One named material at each inlet humidity | Plot measured condition values with a connecting guide and distinct material markers. No precision interval is available for these eight reported values. |
| **b** Equilibrium isotherm | One occupancy model at each pressure for each affinity constant | Use a shared pressure axis and identify the affinity constants. Display gas pressure and fractional occupancy in their own units. |
| **c** Profile fit and diffraction residual | One simulated pattern with a known generating profile | Draw the synthetic observations, fitted reference shape, vertically offset residual and reflection ticks. Use this layout with a real refinement only when all four inputs are available. |
| **d** Stacked chemical shifts | Two illustrative spectra with shared chemical-shift axis | Use vertical offsets and reverse the ppm axis. Source-specific assignments require isotopic, reference or orthogonal evidence. |
| **e** Breakthrough and deficit | A constructed outlet trace for one bed | Shade the deficit between inlet-normalized outlet concentration and unity. State the flow and sample mass before converting that area into an experimental capacity. |
| **f** Cumulative integral | Time-dependent integral of exactly the trace in e | Pair a response with its derived quantity. The integral has units of time until multiplied by the appropriate feed rate and concentration. |

## Chemical comparisons and kinetic identifiability

![Chemical comparisons and kinetic identifiability, six labeled examples](../assets/gallery/chemical-methods.png)

These examples use generated teaching data or analytical functions. Panel c illustrates a smooth relative spatial weight. Panel d is an assigned energy profile. The two-step model in e,f conserves a unit initial inventory. [Editable plate](../assets/gallery/chemical-methods.svg) and [reproduction source](../examples/gallery_plots.py).

| Panel and example | Data and independent unit | Encoding and reproduction decision |
| --- | --- | --- |
| **a** Distributions by functionality | Twenty-four independent synthetic values per group | Retain the individual points inside each violin and identify the group by its chemical annotation. For sparse measurements use points alone. |
| **b** Signed chemical intervention | One paired change per labeled calculation | Use a zero-centered lollipop for direction and magnitude. Identify the intact and modified calculation in the caption before interpreting the sign. |
| **c** Spatial density contours | A relative weight field evaluated on a two-dimensional grid | Use equal coordinate scale and an explicit 0–1 colorbar. An insertion weight depends on its sampling and normalization and differs from an experimentally resolved guest site. |
| **d** Reaction-coordinate diagram | One prescribed path through model free energy | Label the coordinate and energy units. A sketched or assumed barrier cannot establish a kinetic rate. |
| **e** Intermediate concentration | Two specific sequential rate assignments | Plot the free intermediate on the same time axis for both scenarios. Dissolved-intermediate sampling can distinguish the assignments. |
| **f** Superposed product histories | Terminal observable for the same two rate assignments | Use one solid and one dashed curve where the calculated endpoints and time histories coincide. Show the intermediate separately to explain identifiability. |

## Acquisition and independent evaluation

![Acquisition and independent evaluation, six labeled examples](../assets/gallery/evaluation-methods.png)

All values in this plate are synthetic. Policies P and Q have 15 generated campaigns each. Shading shows between-campaign variation. The two-objective example uses a single population of 21 simulated candidates. The source contains the seed and the objective directions. [Editable plate](../assets/gallery/evaluation-methods.svg) and [reproduction source](../examples/gallery_plots.py).

| Panel and example | Data and independent unit | Encoding and reproduction decision |
| --- | --- | --- |
| **a** Acquisition trajectories | Independent campaigns for each policy | Use light individual histories and a distinct median line. Keep the integer query round on the horizontal axis. |
| **b** Regret at matched cost | The same individual campaign outcomes as panel a | Subtract each score from the same reference score of one and multiply rounds by the same per-round cost. The bands span the 25th to 75th percentiles. |
| **c** Pareto set through acquisition | Twenty-one candidates with two objectives to maximize | Keep the full population visible. Show the nondominated staircases after six and 21 queries with a common direction of improvement. |
| **d** Hypervolume over queries | The candidates acquired in panel c in their actual simulated order | Integrate the nonoverlapping rectangles above the reference point (0,0). A step occurs when a newly acquired candidate enlarges the dominated region. |
| **e** Coverage calibration | Two hundred synthetic standardized forecast errors | Compare nominal two-sided Gaussian coverage with observed containment. The diagonal is a calibration reference. |
| **f** Paired ablation | Fourteen independently generated tasks under two configurations | A line joins two scores for the same task. Retain ties, favorable effects and unfavorable effects before summarizing the paired difference. |

## Statistical evidence

![Statistical evidence, six labeled examples](../assets/gallery/statistical-methods.png)

All six panels use numerical teaching data. The model, independent units, missing entry, denominators and uncertainty definitions are in the script. [Editable plate](../assets/gallery/statistical-methods.svg) and [reproduction source](../examples/statistics_plate.py).

| Panel and example | Data and independent unit | Encoding and reproduction decision |
| --- | --- | --- |
| **a** Physically interpretable fit | Twelve independent curves simulated from a Langmuir isotherm | Show the fit to the mean. Resample whole curves for a pointwise 95% percentile band across 500 bootstrap draws. |
| **b** Normalized heatmap | Site occupancy under four specified conditions | Use one continuous 0–1 scale across all entries and gray for the missing entry. Reserve a separate symbol or explanation for a measured zero. |
| **c** Stacked proportions | A three-component count vector for each preparation | Normalize within each row. From left to right indigo, mauve and teal denote components 1, 2 and 3. Size of each preparation belongs with the source counts. |
| **d** Residual distribution | One standardized model error per case | Compare the histogram with the zero reference. Preserve the sign so systematic bias remains visible. |
| **e** Grouped means and dispersion | Fifteen independent synthetic repeats per preparation and group | Group columns around a common category tick. Bars show means and whiskers one sample standard deviation. Use a dot plot for a smaller number of observations. |
| **f** Descriptor clusters | Seventy-five simulated observations per Gaussian population | Match both shape and fill to the group. These are two generated descriptors. A real UMAP needs its input, preprocessing and fit parameters. |

## Evidence and process schematics

![Evidence and process schematics, six labeled examples](../assets/gallery/scientific-schematics.png)

Each diagram describes an operation or a conceptual relation. Solid arrows indicate transfers or decisions. The dashed arrow in panel a returns evaluation to the model. The original submitted figure catalog gives the full publication context. [Editable plate](../assets/gallery/scientific-schematics.svg) and [reproduction source](../examples/diagrams.py).

| Panel and example | Data and independent unit | Encoding and reproduction decision |
| --- | --- | --- |
| **a** Scientific research loop | One question and one evidence-dependent decision cycle | Place the reasoning model, execution harness, instrument and evaluator in one loop. Name the act of selecting a skill and the evidence returned to the evaluator. |
| **b** Solid to solution to reporter | One gas–liquid assay and its three observables | Follow the contribution of each compartment. Inventory belongs to the starting solid and bound fraction to the assay. |
| **c** Surface association versus a threaded chain | Two schematic configurations of a polymer and porous particle | Draw the two paths through a common cross-section. Treat the representation as a model until supported by structural measurements. |
| **d** Two-compartment collection device | A generic sorption and collection cycle | Draw the sorbent, transfer direction and collection compartment. Replot field output only when specimen, cycle and weather conditions are known. |
| **e** Phase evidence and revised experiment | One physical observation changing an assay | Connect a change in the recovered solid with the decision to examine both phase and solution in the next investigation. |
| **f** Structure to activity | A proposed local site and its macroscopic readout | Treat host identification, site assignment and rate measurement as distinct links. Attach a chemically informative representation or measured trace to each when data are available. |

## Periodic crystals and heme environments

![Periodic crystals and heme environments, six labeled examples](../assets/gallery/coordinate-views.png)

Coordinates come from the pinned RASPA2 prepared CIFs and deposited horse myoglobin–CO structure 1DWR. Gemmi expands symmetry operations and SciPy constructs the local neighborhoods. Panel boundaries are finite windows into periodic models. Carbon is light gray, oxygen pink, nitrogen green, boron lavender, zinc periwinkle, copper teal and iron orange. Hydrogen atoms are omitted here. [Editable plate](../assets/gallery/coordinate-views.svg) and [reproduction source](../examples/structures.py).

| Panel and example | Data and independent unit | Encoding and reproduction decision |
| --- | --- | --- |
| **a** Zinc coordination polyhedron | One symmetry-expanded IRMOF-1 zinc and its four oxygen neighbors | Render the convex hull of the four oxygen positions, then fade the rest of the local node. Keep the Zn site and the connectivity visible. |
| **b** Copper paddlewheel | The paired Cu centers in one Cu-BTC secondary building unit | Center the view between the measured coordinates of the Cu pair and retain neighboring carboxylate oxygens. The illustration identifies Cu-BTC and its own modeled preparation. |
| **c** Layer-normal pore cross-section | One periodic COF-1 layer | Center the camera at an in-plane void and render an extended patch with van der Waals radii. A drawn opening is distinct from a calculated probe-accessible diameter. |
| **d** Perspective on stacked COF sheets | Neighboring layers of the same COF-1 model | Rotate the periodic coordinates and fade the lower layer. Use a generous crop to keep the foreground pore recognizable. |
| **e** Deposited heme and axial ligands | Chain A, heme 154, His93 and CMO in PDB 1DWR | View the pocket in a coordinate frame defined by porphyrin nitrogens. Keep the heme environment in context and distinguish ligand identity from measured binding affinity. |
| **f** Local iron environment | Subset of the same coordinates within 4.4 Å of Fe | Retain the camera from panel e while changing the spatial extent. Distances in the drawing follow the coordinate file and have no thermodynamic interpretation. |

## Molecular graphs and building blocks

![A published COF linkage drawn before and after oxidation with the four continuation marks visible](../assets/published/hydrazide-s1.jpg)

Nguyen and colleagues use the same skeletal scale for both structures. The carbonyl oxygens and N–H labels identify the product. Four wavy connection marks show where the two fragments continue into their frameworks. Scheme 1, © 2022 the authors, reproduced in full. [Article](https://doi.org/10.1021/acscentsci.2c00398) and [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).

In the published COF-999 scheme, a reader can follow each building unit from the free precursor to the pore and locate the pendant group after conversion. Use that figure to judge the balance of dark skeletal bonds, pale ring fills and selective color. [Zhou et al., Figure 1](https://www.nature.com/articles/s41586-024-08080-x/figures/1) and [Nguyen et al., Scheme 1](https://yaghi.berkeley.edu/pdfPublications/22COFWater.pdf#page=1)

For a new drawing, select the source recipe or construct an explicit design in COFdraw. Compare the native chemical export with the final journal-size placement. [Agent workflow and journal settings](../skills/render-structures/references/cofdraw-schemes.md)

### Counterexample in the earlier TpPa plate

The earlier plate used a COFdraw pore graph, then redrew its bonds and atom symbols with RDKit and sized each panel separately. The precursor labels remained readable while the pore nitrogens and internal double lines became faint. Its connectivity is useful for checking the chemistry. Use the two published schemes above as visual references. [Inspect the rejected rendering](../assets/gallery/molecular-graphs.png) and [inspect its source graph](../examples/tppa-pore.mol).

### Matched small-molecule structures

![Six chemically identified pairs with dark bonds, subdued ring fills and explicit functional groups](../assets/gallery/species-pairs.png)

These six comparisons use typed molecular graphs. Follow the formal charge, connectivity, stereochemistry and state of incorporation before using a fragment beneath a distribution or beside a reaction step. [Editable species pairs](../assets/gallery/species-pairs.svg) and [source graphs](../examples/diagrams.py).

| Panel and example | Data and independent unit | Encoding and reproduction decision |
| --- | --- | --- |
| **a** Pendant-group transformation | Two explicitly attached residue motifs | Show the azide and amine at the end of the same chain. The wildcard is its connection to the rest of a structure. |
| **b** Free precursor identity | L-lysine and tris(3-aminopropyl)amine | Retain the stereocenter in lysine and all three branches in TAPA. A coordinate structure is needed for the actual metal-bound state. |
| **c** Protonation changes | Carbamic acid and carbamate model species | Retain the formal charge and the oxygen carrying the proton, using equivalent drawing orientation. |
| **d** Free gas and inorganic product | Carbon dioxide and bicarbonate | Show carbon valence, explicit anionic oxygen and the hydroxyl group. A species diagram alone cannot assign a resonance. |
| **e** Heteroatom substitution | Benzoic acid and isonicotinic acid | Keep the carboxylic acid and ring orientation legible while identifying the changed ring atom. |
| **f** Free molecular precursors | A para-diboronic acid and a para-dicarboxylic acid | Compare the terminal functional groups on the same aromatic backbone. Do not call either the incorporated linkage or a complete metal node. |

## Molecular properties beside their chemical structures

![Grouped octanol–water descriptors with molecular structures beneath their categories, and two butane conformers in matched views](../assets/gallery/molecular-comparisons.png)

**Figure.** Molecular descriptors and conformations in chemically defined series. (a) RDKit Crippen log P for 30 neutral aromatic compounds, with the same ten para substituents in each series. Each dot represents a unique graph. The box spans the middle half, the line marks the median and whiskers extend to the most distant point within 1.5 interquartile ranges. The graph beneath each category shows its para-methoxy member. (b, c) Anti and gauche butane after separate MMFF minimizations, shown with bonds and with van der Waals radii in the same central-bond coordinates. Carbon is light gray and hydrogen is white.

The medians are 1.74 for the phenols, 2.35 for the toluenes and 1.91 for the benzonitriles. These values describe a specified matched set of molecular graphs and use a calculated descriptor. The two torsional minima are 180° and 65°. Their relative abundances require separate thermodynamic evidence. Run `python examples/molecular_comparisons.py` to reproduce the descriptors, minimizations and editable structure paths. [Editable figure](../assets/gallery/molecular-comparisons.svg) and [source and chemical graphs](../examples/molecular_comparisons.py).

## Coordination in periodic solids and protein pockets

![The Co-DOBDC unit cell with a highlighted coordination shell, and deposited heme sites with nitric oxide and sulfide](../assets/gallery/coordination-environments.png)

**Figure.** Coordination environments in a porous solid and two experimental protein structures. (a) One Co-DOBDC cell viewed along the crystallographic c direction, with a dashed cell outline. (b) Oxygen coordination around one cobalt center in the same periodic structure. (c) Heme B/1002 with nitric oxide B/1003 in 8HBH. (d) Heme B/201 with the sulfide component B/202 in 5UCU. Cobalt is slate blue, iron orange, oxygen pink, nitrogen green, sulfur yellow and carbon light gray. Hydrogen atoms are omitted.

A transparent polyhedron connects the cobalt donor positions. Heme porphyrin nitrogens define comparable viewing axes across the two proteins. The sphere positions describe deposited geometries. The source component code H2S in 5UCU supplies a ligand identity while the coordinate model leaves solution protonation unresolved. Run `python examples/coordination_environments.py --cache coordinates` to fetch the input files. [Editable figure](../assets/gallery/coordination-environments.svg), [coordinate and selection code](../examples/coordination_environments.py), [8HBH](https://www.rcsb.org/structure/8HBH) and [5UCU](https://www.rcsb.org/structure/5UCU).

## From a guest configuration to a protein pocket

![Computed guest positions and their local pore environments](../assets/guest-sites.png)

A sampled molecular pose describes an individual configuration. An optimized pose is a stationary point under a named model. A weighted spatial map integrates configurations and requires the temperature, sampling rule and normalization. Show a highlight circle or an annotated distance only where the source coordinates support it. For a local view, retain the intact interacting groups, fade the surrounding host and keep equal radii for equivalent atoms. Pair the local site with a pore-scale map. [Structure skill](../skills/render-structures/SKILL.md) and [published source credits](../assets/CREDITS.md).

![Deposited gas-binding environments compared with their local heme surroundings](../assets/heme-sites.png)

Use the pale protein ribbon to orient the reader. Use detailed heme, metal and ligand atoms to identify the site. The linked examples identify the deposited components as NO in 8HBH, CMO in 1DWR and H2S in 5UCU. A deposited component label alone cannot resolve its protonation in solution. [PyMOL scene](../examples/heme.pml), [ChimeraX scene](../examples/pocket.cxc) and [source records](../assets/CREDITS.md).

For reference matching, open the [actual submitted plates](submissions.md). Use their fills, outlines, color assignments and visual hierarchy to inform the new figure. The private gallery also contains the laboratory icon artboards.
