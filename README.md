# Scientific writing and figures for materials chemistry

Use this collection to revise an existing chemistry manuscript, its supporting information and its figures in one agent session. Give the agent the latest author-edited document, figure sources and measurements. The [revision skill](skills/revise-paper/SKILL.md) routes each edit to the appropriate specialist and defines the final checks.

## One prompt

> Use the scientific-writting revision skill on the attached manuscript and figures. Preserve my wording wherever the science permits. Improve the figures from the supplied data and coordinates, align each caption with the exported panels, and verify the final Word or PDF at publication width. Return the edited files and identify any claim you could not verify.

For a graphics-only request, specify the figure numbers and supply the plotting scripts, data and available CIF or PDB files. The agent can open [the revision instructions directly](skills/revise-paper/SKILL.md) from a local checkout.

![Three population comparisons using the same visual encoding](assets/population.png)

| Revision task | Worked skill |
| --- | --- |
| Turn a chemical problem into an abstract, two-paragraph introduction and Concluding Remarks | [Manuscript structure and original example paragraphs](skills/write-manuscript/SKILL.md) |
| Choose verbs, revise transitions and edit a paragraph without losing the author’s voice | [Scientific language and line editing](skills/edit-language/SKILL.md) |
| Select the right comparison, draw a workflow and export publication-size artwork | [Scientific plotting and schematics](skills/plot-figures/SKILL.md) |
| Explain coordination, pore geometry, linker chemistry and a heme environment | [Structural illustration workshop](skills/render-structures/SKILL.md) |
| Write a one-sentence caption title, label individual panels and preserve editable citations | [Captions, SI and Zotero](skills/caption-and-cite/SKILL.md) |

## Visual studio

![Paired space-filling and bond representations of COF pores](assets/pore-wall.png)

The [structure workshop](skills/render-structures/SKILL.md) juxtaposes coordination units and linkers, occupied volume and bond connectivity, individual guest positions and spatial density, and protein ribbons and their local ligands. The [plotting workshop](skills/plot-figures/SKILL.md) follows a scientific decision through a schematic, physical diffraction evidence and repeated acquisition trajectories. [Published illustration credits](assets/CREDITS.md)

## Read a paper with a pencil

The [reading workshop](reading/README.md) pairs **21 Yaghi-group publications** with brief attributed excerpts, links to the original passages and a specific editing exercise. Study how authors connect a material, a measurement and an inference. Write your own account from the evidence in your study. The [reference shelf](references/README.md) includes five additional articles on scientific agents, synthesis and reticular chemistry.

## Practice on released data

Run the [two-panel plotting example](examples/plot.py) with Python, Matplotlib, NumPy, Pillow and Arial. It uses 1,581 chemically admitted framework preparations with paired NO and CO measurements at 298 K and 0.30 bar. Panel a shows the joint loading distribution. Panel b preserves pairing and displays the within-framework difference. Inspect the [editable SVG](examples/paired-loadings.svg), [600 dpi PNG](examples/paired-loadings.png) or [print PDF](examples/paired-loadings.pdf).

[Illustration sources and reuse terms](assets/CREDITS.md) · [GasoPhore source data](https://github.com/zzhenglab/GasoPhore/tree/v1.1.0/data)
