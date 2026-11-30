# Scientific writing and visualization for chemistry

Give an agent the [master skill](SKILL.md), your latest manuscript, and the data or coordinates behind its figures. This handbook covers research articles, Supporting Information, chemical illustrations and quantitative figures. [Browse the handbook](https://zzhenglab.github.io/scientific-writting/).

| A supplied COF design reference | A published research workflow |
| --- | --- |
| [![Building units carried through a COF transformation](assets/inspiration/cof999-route.png)](figure-examples/design-boards.md) | [![Published workflow relating a research model to crystallization experiments](assets/published/crystallinity-2.png)](figure-examples/published-figures.md) |

The left image comes from the laboratory design collection. The right is Figure 2 of Zheng and colleagues, *ACS Central Science* (2023), reproduced under CC BY 4.0. [Original figure and article](https://doi.org/10.1021/acscentsci.3c01087).

## Give the agent a task

> Read the master skill. Preserve the author's edited prose. Trace each changed claim to the underlying result. Open a supplied design reference and a published figure suited to the chemistry, then rebuild the requested panels from my files. Inspect the editable artwork at publication width and in the compiled manuscript. Return the edited document, figures, sources, and any unresolved scientific discrepancy.

| Material in hand | Read first | Deliverable |
| --- | --- | --- |
| Observations and a draft | [Writing](skills/write-manuscript/SKILL.md), [connected paragraph examples](writing-examples/research-sequences.md), [vocabulary](writing-examples/vocabulary.md) | An evidence-led Abstract, two-paragraph Introduction, Results and Concluding Remarks |
| A personally edited article | [Revision](skills/revise-paper/SKILL.md), [language editing](skills/edit-language/SKILL.md), [verification](skills/verify-manuscript/SKILL.md) | A minimal revision with live citations and documented changes to claims |
| Measurements or simulations | [Quantitative plates](figure-examples/README.md), [plotting skill](skills/plot-figures/SKILL.md), [seven palettes](examples/palettes.json) | An editable SVG, 600 dpi PNG and concise caption |
| Graphs, CIFs, PDBs or instrument records | [Structures](skills/render-structures/SKILL.md), [schematics](skills/draw-schematics/SKILL.md), [COFdraw workflow and ACS/Nature settings](skills/render-structures/references/cofdraw-schemes.md) | Identifiable molecules, crystals, local environments or a research workflow |
| Word article, SI and references | [Captions](skills/caption-and-cite/SKILL.md), [Zotero](skills/manage-references/SKILL.md), [Word templates](templates/supporting-information.md) | Linked citations, section contents, callouts and publication proofs |

## PXRD, sorption and color choice

| Laboratory Scheme 1 in use | Published water sorption comparison |
| --- | --- |
| ![Soft pastel palette applied to scientific graphics](assets/gallery/palette-example-1.png) | ![Water sorption branches of two frameworks at 25 °C](assets/published/hydrazide-2.jpg) |

For a diffraction refinement, give the measured profile, fit, difference and Bragg positions distinct visual roles. For sorption, use color for material identity and marker fill for branch. The published example at right uses this distinction to reveal a shift in pore filling. [Nguyen et al., Figure 2](https://doi.org/10.1021/acscentsci.2c00398) and [image credits](assets/CREDITS.md).

Use Scheme 1 indigo and teal for two materials. For a third series in a crowded panel, add a distinct marker and reserve pale colors for supporting marks. For comparisons against a neutral reference, Scheme 4 pairs orange and teal with gray. [Scheme 4 examples](assets/gallery/palette-example-4.png) and [PXRD and sorption drawing guide with wording examples](skills/plot-figures/references/pxrd-sorption.md).

## Find a reference

Browse [16 original design boards](figure-examples/design-boards.md), [published figures with page-level credits](figure-examples/published-figures.md), [earlier supplied references](figure-examples/submissions.md), [35 published writing examples](reading/README.md), or [before-and-after sentences](writing-examples/README.md). Each visual entry identifies its scientific purpose, required inputs and reproduction workflow. Search the collection offline from the repository root. Use `--kind counterexample` to examine a rejected rendering and its diagnosis.

```sh
python examples/resource_catalog.py "COFdraw ChemDraw bond thickness" --kind skill --limit 1
python examples/resource_catalog.py "COF pore cross-section" --kind published --limit 3
python examples/resource_catalog.py "paired CO NO loading" --kind worked --limit 2
python examples/resource_catalog.py "reactivity" --kind design --json
python examples/check_manuscript.py templates/worked-report.md --full-article
```

For a complete practice run, use `python examples/worked_report.py --pdf` to rebuild both plots, Word article and PDF from the [worked report](templates/worked-report.md) and its [paired adsorption data](examples/paired-loadings.csv). The [credits](assets/CREDITS.md) give reuse terms for the artwork.
