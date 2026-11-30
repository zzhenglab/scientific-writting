---
name: revise-paper
description: Polish a chemistry manuscript or redesign its scientific graphics from supplied measurements, figure sources and verified structures. Coordinate the writing and graphics specialists and check the exported article and SI.
---

# Revise the paper and its figures

For Word revisions, copy the author's most recent article and SI with the [paired Word workflow](../../templates/supporting-information.md). Edit the affected runs, artwork and native fields in those copies. A later request to polish preserves approved sentences, molecular views, color assignments and the original section geometry. Keep tracked changes when requested.

For any manuscript figure, including a short preprint or redesign request, apply the [figure composition, revision and placed-page procedure](../../figure-examples/manuscript-figures.md) before choosing the layout and after assembly.

Start with the author's latest saved edition. Locate the actual figure embedded in each document and compare it with the source export. An older Markdown draft may contain passages the author has already removed. For a graphics-only request, edit the specified artwork and update its caption when the figure changes the meaning of a panel.

## Choose the unit of revision

For each affected figure, record the chemical comparison in one sentence. Identify the independent unit, conditions, measured or calculated observable and comparator. In an acquisition study the independent unit might be a source-disjoint panel. In a release study it might be a separately prepared specimen. Two coordinate refinements of one nominal crystal supply a sensitivity comparison within that material.

| Evidence in hand | Action and output |
| --- | --- |
| Paired measurements from a screen | Preserve pairing, units, gas identity and uncertainty. Draw the joint distribution and a second view that answers a different question. Use the [plotting skill](../plot-figures/SKILL.md). |
| Scientific decision history | Label the arrows with what the actor did. Show the observation, choice of instrument, returned evidence and revised experiment. Place budget, reuse and applicability inside the execution harness. |
| Verified CIF, molecular graph or PDB | Choose the view that explains the comparison. Use a periodic pore cross-section for accessibility, a coordination polyhedron for metal geometry or a pale ribbon and detailed heme pocket for ligand identity. Follow the [structure skill](../render-structures/SKILL.md). |
| An existing paragraph and a new result | Locate the sentence whose scientific meaning changed. Preserve the surrounding argument and author terminology. Apply [manuscript structure](../write-manuscript/SKILL.md) and [language editing](../edit-language/SKILL.md). |
| Word manuscript, captions or bibliography | Match every panel letter, condition and atom color to the exported figure. Preserve native formula formatting and editable Zotero fields. Apply the [caption and citation skill](../caption-and-cite/SKILL.md). |

## Worked revision from a real figure

![Paired adsorption measurements and within-framework differences](../../examples/paired-loadings.png)

**Figure 1.** Paired NO and CO inventories in porous frameworks. (a) Calculated loadings in 1,581 chemically admitted frameworks at 298 K and 0.30 bar. (b) Distribution of the CO minus NO loading for the same preparations.

**Results paragraph.** Across the 1,581 frameworks, NO and CO loadings followed a common trend at 0.30 bar (Pearson r = 0.974). Pairing the gases within each preparation revealed a small displacement within that trend. CO loading exceeded NO loading in 1,003 frameworks, with a median paired difference of 0.00194 mmol/g across the population. Resolving this difference for an individual candidate would require its sampling uncertainty.

**Editorial decision.** The joint plot supports a population association. The signed difference answers which gas has the larger calculated inventory within the same host. The count describes the signs of the point estimates. Use individual error estimates before assigning a resolved gas preference to a particular material. Reproduce the comparison from the [paired data](../../examples/paired-loadings.csv) and [plot source](../../examples/plot.py).

## Make the deliverable usable

1. Export each revised figure at 6.5 inches as editable SVG and 600 dpi PNG. At this width the PNG is 3,900 pixels across. Inspect each axis, tick label, legend, molecule and structural inset at print size. Confirm distinct 12 pt panel letters and 8 pt Arial labels.
2. Check the rendering against the coordinates. Identify the metal, ligand and selected atoms, preserve periodic bonds where shown, and label any spatial weighting. Use the same radius for equivalent atoms. Check layered COFs in perspective for clipping.
3. Read the caption alongside the exported panels. Give the scientific subject in a one-sentence noun-phrase title, then describe the panels in order. Place source citations in the body at the supported claims.
4. Inspect the compiled article and SI. Keep figures with captions and numbered table headings above tables. Compare the revised Word paragraphs with the author copy. Check that an existing Zotero field remains editable after the revision.
5. Return the editable source, final artwork and edited document. Report the number of observations used, any altered numerical claim, and any missing measurement that affects the interpretation. Leave the scientific conclusion open when two explanations fit the observations.

## Using published examples

Select a passage or figure that addresses the same rhetorical task. Follow its sequence of decisions using the current study's materials, data and original wording. The [reading collection](../../reading/README.md) locates published passages by section and PDF page. The [illustration credits](../../assets/CREDITS.md) identify the source and reuse terms for gallery crops.

Check whether a new result changes the scientific relationship that connects the Abstract, Introduction and Concluding Remarks. Preserve personally revised sentences while updating the affected observation, boundary or reference. Apply the [final editorial assessment](../verify-manuscript/SKILL.md) and its required **hitherto** check to the revised prose.

Apply the architecture in the [laboratory manuscript standard](../../writing-examples/editorial-standard.md) to a comprehensive revision. For a requested numerical update, preserve the author’s existing prose wherever its evidence holds. The [paired passage examples](../../writing-examples/research-sequences.md) connect an altered observation to its consequence without rewriting the surrounding section.
