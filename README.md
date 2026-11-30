# Scientific writing and visualization for chemistry

Give an agent the [master skill](SKILL.md), your latest manuscript, and the data or coordinates behind its figures. This handbook covers research articles, Supporting Information, chemical illustrations and quantitative figures. [Browse the handbook](https://zzhenglab.github.io/scientific-writting/).

| A supplied COF design reference | A published research workflow |
| --- | --- |
| [![Building units carried through a COF transformation](assets/inspiration/cof999-route.png)](figure-examples/design-boards.md) | [![Published workflow relating a research model to crystallization experiments](assets/published/crystallinity-2.png)](figure-examples/published-figures.md) |

The left image comes from the laboratory design collection. The right is Figure 2 of Zheng and colleagues, *ACS Central Science* (2023), reproduced under CC BY 4.0. [Original figure and article](https://doi.org/10.1021/acscentsci.3c01087).

For “turn these data into a preprint” and “the figures are not impressive,” start with the [manuscript figure procedure](figure-examples/manuscript-figures.md). It follows a figure from the reader’s comparison through two revision passes and the printed page. See the [workflow audit](figure-examples/figure-workflow-audit.md) and [nine-page proof at publication width](templates/figure-workflow-proofs.pdf).

## Give the agent a task

> Read the master skill. Preserve the author's edited prose. Trace each changed claim to the underlying result. Open a supplied design reference and a published figure suited to the chemistry, then rebuild the requested panels from my files. Inspect the editable artwork at publication width and in the compiled manuscript. Return the edited document, figures, sources, and any unresolved scientific discrepancy.

| Material in hand | Read first | Deliverable |
| --- | --- | --- |
| Observations and a draft | [Writing](skills/write-manuscript/SKILL.md), [connected paragraph examples](writing-examples/research-sequences.md), [vocabulary](writing-examples/vocabulary.md) | An evidence-led Abstract, two-paragraph Introduction, Results and Concluding Remarks |
| A personally edited article | [Revision](skills/revise-paper/SKILL.md), [language editing](skills/edit-language/SKILL.md), [verification](skills/verify-manuscript/SKILL.md) | A minimal revision with live citations and documented changes to claims |
| Measurements or simulations | [Quantitative plates](figure-examples/README.md), [plotting skill](skills/plot-figures/SKILL.md), [seven palettes](examples/palettes.json) | An editable SVG, 600 dpi PNG and concise caption |
| Graphs, CIFs, PDBs or instrument records | [Structures](skills/render-structures/SKILL.md), [schematics](skills/draw-schematics/SKILL.md), [COFdraw workflow and ACS/Nature settings](skills/render-structures/references/cofdraw-schemes.md) | Identifiable molecules, crystals, local environments or a research workflow |
| Word article, SI and references | [Captions](skills/caption-and-cite/SKILL.md), [Zotero](skills/manage-references/SKILL.md), [Word templates](templates/supporting-information.md) | Linked citations, section contents, callouts and publication proofs |

## Color schemes and graphic examples

Use the **a–z graphic atlas** to choose a comparison before choosing its colors. Panels **a–m** are crops from four Yaghi-group papers in *ACS Central Science* and *Nature Synthesis*. Panels **n–z** are new drawings from framework screening data, deposited water-isotherm calculations and crystal coordinates. Select a plate to inspect it at full size. The [panel-by-panel guide](figure-examples/graphic-atlas.md) identifies every source, variable, color and drawing treatment.

### Published figures, a–m

[![Published panels a–f. Stacked PXRD, water adsorption branches, synthesis radar, log-scale bars, temperature isobars and cycling.](assets/gallery/atlas-a-f.png)](assets/gallery/atlas-a-f.svg)

**a–f.** Put the preparation label at the quiet end of its diffraction trace (**a**). Use filled and open symbols for the branches of an isotherm and reserve the same color for the same preparation (**b**). In the isobars, direct material labels and a separate pressure key let the reader decode two variables at once (**e**). [Zheng et al., Figures 3 and 5](https://doi.org/10.1021/acscentsci.3c01087) and [Hanikel et al., Figure 2](https://doi.org/10.1021/acscentsci.3c00018).

[![Published panels g–m. Pore surfaces and molecular graphs, coordination environments, layered nets, reward curves, linker space, crystal microscopy and molecular density insets.](assets/gallery/atlas-g-m.png)](assets/gallery/atlas-g-m.svg)

**g–m.** Align the skeletal pore drawing with its space-filling view (**g**). Keep the same projection when comparing aluminum–linker environments (**h**). The reward plot puts the quantitative reference above the curves (**j**). Compare two placements of the chemistry: outside a crowded scatter plot (**k**) and inside the empty portion of each density plot (**m**). All published crops retain their original colors. [Nguyen et al., Figure 1](https://doi.org/10.1021/acscentsci.4c01878), [Hanikel et al., Figure 3](https://doi.org/10.1021/acscentsci.3c00018), [Rong et al., Figures 2–4](https://doi.org/10.1038/s44160-025-00939-9), [attribution and CC BY 4.0 terms](figure-examples/graphic-atlas.md#reading-published-artwork).

### New drawings, n–z

[![New panels n–s. A Sankey, ring, lollipops, radar comparison, annotated count heatmap and half-violin with box and individual points.](assets/gallery/atlas-n-s.png)](assets/gallery/atlas-n-s.svg)

**n–s.** Six views of the same 1,581 frameworks answer different questions. Follow the 29 frameworks that move from low NO to high CO loading and the 33 that move the other way (**n**). Read the absolute difference as a population fraction (**o**) or retain its sign on a common zero baseline (**p**). Inspect individual classification metrics (**q**), quartile counts (**r**) or the spread within each gas (**s**). Only the dots in **s** are subsampled. [Data](examples/paired-loadings.csv) and [panel definitions](figure-examples/graphic-atlas.md#drawing-from-data).

[![New panels t–z. Cumulative curves and inset, paired differences, simulated PXRD, water sorption, pressure intervals, aluminum coordination and a pressure-normalization scheme.](assets/gallery/atlas-t-z.png)](assets/gallery/atlas-t-z.svg)

**t–z.** An inset enlarges the low-loading region (**t**), while plotting each paired difference against its mean reveals outliers (**u**). Two configurations of MOF-LA2-1 give similar calculated diffraction patterns (**v**), yet their simulated water loadings cross 0.30 g/g at distinct pressures (**w, x**). The colored intervals show the spacing of the sampled pressures. A local Al–O view uses the deposited coordinates (**y**), and the normalization scheme identifies the pressure reference used in these calculations (**z**). [Source data and terms](https://doi.org/10.1021/acscentsci.3c00018.s002) and [rebuild script](examples/graphic_atlas.py).

### Palette roles and drawing details

| Element | Choice at manuscript size | Example |
| --- | --- | --- |
| Background and text | White field, charcoal ink `#283038`, 0.7 pt frame `#4D535B`. Keep the darkest marks for quantities or chemical identities. | a, v |
| Curve and symbol | A condition keeps its color in both curves and interval endpoints. Circle/square or full/open symbols give a second visual cue. | b, w, x |
| Fill and edge | Use a pale fill beneath a darker mark. Use a white edge between sectors and neutral stems beneath percentile endpoints. | o, p |
| Quantitative color | Give counts one light-to-dark scale with a labeled colorbar. Switch text to white where dark cells require it. | r |
| Shade and transparency | Distinguish a statistical envelope, overlap of individual points, a pressure-grid interval and the transparent face of a polyhedron. State the meaning in the caption. | j, u, w, y |
| Annotation and inset | Anchor a leader to the measured feature. Place a chemical key outside dense data or a magnified view inside genuinely empty plot space. | k, t, y |
| Box, arrow and gradient | In the normalization scheme, blend 4% to 26% pigment from upper left to lower right inside a 0.7 pt outline. Keep the operation and its direction legible in dark ink. | z |

The same paired NO and CO loadings appear in four additional palette examples. **(a)** Each point represents one framework. **(b)** The cumulative curves show the fraction below a given uptake. **(c)** Boxes compare the medians and interquartile ranges. **(d)** Bin counts reveal where points overlap. Panels a–d use Schemes 1–4, respectively. [Framework-level data](examples/paired-loadings.csv).

[![Paired framework loadings shown as a scatter plot, cumulative curves, box plots and a count map](assets/gallery/paired-palette-comparison.png)](assets/gallery/paired-palette-comparison.svg)

| Scheme and editable example | Hex codes in palette order |
| --- | --- |
| [1. Soft pastel](assets/gallery/palette-example-1.svg) | `#F5DDB5` `#F5CCBC` `#F5B5BF` `#CEA2B5` `#9A9AB9` `#728AB9` `#56669E` `#50B9AE` |
| [2. Bright warm](assets/gallery/palette-example-2.svg) | `#F9DB64` `#EFC8B9` `#ED867C` `#DD808A` `#794E83` |
| [3. Blue, gold and rose](assets/gallery/palette-example-3.svg) | `#80AFBF` `#608595` `#DFC286` `#C07A92` `#E2C3C9` |
| [4. Orange, teal and gray](assets/gallery/palette-example-4.svg) | `#E0977B` `#D17E5E` `#C0D7D6` `#9EC7C5` `#EFEEF1` `#D9D9D9` `#BBBABA` |
| [5. Scientific AI and experimental automation](assets/gallery/palette-example-5.svg) | `#DCE4F2` `#90AAD3` `#5C80B8` `#F4C9C3` `#B4D9D6` `#D8DDE3` `#566180` |
| [6. Molecular reactivity and chemical selectivity](assets/gallery/palette-example-6.svg) | `#FCE7AA` `#93B5D5` `#F3B0A1` `#A5C9C7` `#687DB4` `#D98A99` `#858585` |
| [7. Reticular chemistry and chemical transformations](assets/gallery/palette-example-7.svg) | `#E9C6E5` `#CADDF3` `#83C9DE` `#79BDA7` `#F7E6A2` `#B9B9BE` `#414141` |

## PXRD and sorption examples

| Stacked PXRD profiles, Figure 3b | Nitrogen and water sorption, Figure 5 |
| --- | --- |
| [![Selected diffraction patterns labeled by experiment](assets/published/crystallinity-3.png)](assets/published/crystallinity-3.png) | [![MOF-321 and MOF-322 preparations compared across four isotherm panels](assets/published/crystallinity-5.png)](assets/published/crystallinity-5.png) |

Both plates are from Zheng and colleagues’ *ChatGPT Research Group for Optimizing the Crystallinity of MOFs and COFs* (CC BY 4.0). Follow individual preparations from their diffraction profiles to their nitrogen and water uptake. For mixed-linker water harvesting, use the LAMOF comparison with parent materials and the calculated mixture. [ACS Central Science paper](https://doi.org/10.1021/acscentsci.3c01087), [JACS water-harvesting figures](https://yaghi.berkeley.edu/pdfPublications/23WaterGPT.pdf#page=7) and [drawing instructions](skills/plot-figures/references/pxrd-sorption.md).

## Find a reference

Browse [15 original design boards](figure-examples/design-boards.md), [published figures with page-level credits](figure-examples/published-figures.md), [earlier supplied references](figure-examples/submissions.md), [35 published writing examples](reading/README.md), or [before-and-after sentences](writing-examples/README.md). Each visual entry identifies its scientific purpose, required inputs and reproduction workflow. Search the collection offline from the repository root. Use `--kind counterexample` to examine a rejected rendering and its diagnosis.

```sh
python examples/resource_catalog.py "COFdraw ChemDraw bond thickness" --kind skill --limit 1
python examples/resource_catalog.py "COF pore cross-section" --kind published --limit 3
python examples/resource_catalog.py "paired CO NO loading" --kind worked --limit 2
python examples/resource_catalog.py "reactivity" --kind design --json
python examples/check_manuscript.py templates/worked-report.md --full-article
```

For editable Word delivery, start with the [main article master](templates/acs-manuscript.docx) and [SI master](templates/supporting-information.docx). Run the [paired Word workflow](templates/supporting-information.md) and inspect the [completed main article](examples/word/Main_Text.docx) and [completed SI](examples/word/Supporting_Information.docx). Use the [41-paper annotated collection](reading/chemical-arguments.md) to choose a comparison and the [original writing examples](writing-examples/chemical-judgment.md) to develop it.

For the earlier single-article example, use `python examples/worked_report.py --pdf` to rebuild both plots, Word article and PDF from the [worked report](templates/worked-report.md) and its [paired adsorption data](examples/paired-loadings.csv). The [credits](assets/CREDITS.md) give reuse terms for the artwork.
