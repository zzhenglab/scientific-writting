---
name: verify-manuscript
description: Check scientific claims, source attribution, caption-to-panel correspondence, publication artwork and compiled manuscript or SI before delivery.
---

# Verify the manuscript and artwork

For a Word delivery, reopen both files and run the [paired document and rendered-page checks](../../templates/supporting-information.md). Verify the exact earlier comparison that supports *hitherto*. Review any missing third contribution with the author. Preserve the scientific scope when the available evidence supports fewer claims.

For any manuscript figure, including a short preprint or redesign request, apply the [figure composition, revision and placed-page procedure](../../figure-examples/manuscript-figures.md) before choosing the layout and after assembly.

Follow the two most consequential findings back to their measurements. Check other numerical claims against the corresponding table, pairing, units and uncertainty. Recalculate a reported comparison. Trace committee, model and investigator decisions to the actor that made them. Verify a deposited structure's component and chain identity against the input file.

Run `python examples/check_manuscript.py manuscript.md` or pass a Word document. The checker produces line- or paragraph-level editorial leads. Resolve them against the science and author's wording. Run `python examples/check_artwork.py path/to/figure --panels ab` on the SVG and PNG pair. The graphic test checks physical dimensions, text, letters and output resolution. Inspect the actual artwork to judge overlap, cropping, chemistry and hierarchy.

In Word, inspect Print Layout and export a PDF. Read at final size, including legends and page one of the SI. Verify caption placement, subscripts, superscripts, page breaks, table headings, numerical citation order and live Zotero fields where available. Log the file and page actually inspected. For a portable worked proof see the [example report](../../templates/worked-report.md).

In the worked report, “Herein” introduces three comparisons that reappear in the same order in the figures. The released table supplies all 1,581 pairs. At 0.010 mmol per gram, 286 preparations favor CO and 248 favor NO. At 0.050 mmol per gram, those counts fall to seven and 61. Recalculate them from the table before accepting the sentence about the reversal. The abstract gives a population count without a citation, so the checker flags it for a human check against the data. Inspect the two plots and their captions in the compiled report. The current paired demonstration also verifies the article and supplement against different masters. [Worked report and input data](../../templates/worked-report.md)

## Editorial assessment of the final article

1. Read the Abstract and Introduction without the methods. State the chemical relationship, the evidence capable of distinguishing alternatives, and what the work makes possible. Match those elements to the actual Results and Concluding Remarks.
2. Read successive closing and opening sentences as pairs. Identify the observation that leads from one paragraph to another. Search for repeated reservations, lists of familiar methods and preemptive reviewer rebuttals that displace the distinctive scientific contribution.
3. Compare every consequential qualification, null result and tie to the corresponding experiment or independent evaluation. Retain a boundary where it affects the interpretation. Check that a claim of generality or priority has the requisite comparison.
4. Locate **hitherto** inside the prose of every **Concluding Remarks** section. Identify its earlier comparator. Check its meaning even when the automatic presence test passes.
5. Inspect Word and the exported PDF. In the article, verify **#294FA4** for main and supporting figure/table callouts and the full **(Supporting Information, Section S1)** phrase. In the SI, verify black callouts, S-prefixed page numbers, dot leaders on the first-page contents, new-page sections and a bold identifier followed by regular caption text. Check Associated Content, the available files, the actual deposit links and live Zotero fields. [Editable templates](../../templates/supporting-information.md).
6. Read the original reference plate alongside the final publication-size export. Confirm what a washed edge, an uncertainty band, an element color or a highlighted site encodes. Use the [source-plate index](../../figure-examples/submissions.md).

## Full-article delivery

Run `python examples/check_manuscript.py article.docx --full-article --continuity`. Review the expected Herein paragraph, the ordered enumeration and the closing use of hitherto. The report also summarizes vocabulary use and paragraph boundaries. Match the scientific claims against the evidence first, then apply the [separate stylistic proof](../../writing-examples/editorial-standard.md).

For a figure, compare the complete exported molecular graph with its source. Confirm preserved chemical bond order and stereo labels, uncropped COF continuation bonds, independent panel letters and the physical export width. For COF schemes, trace the free precursor into the incorporated linkage and compare equivalent bonds and atom labels at final size across the precursor, pore and detail. Check aromatic double lines over every fill and reopen the editable source to examine the boundary atoms. Apply the [chemical drawing settings for the target journal](../render-structures/references/cofdraw-schemes.md). Compare the final Word page or PDF at 100% with the submitted design and the [published reference](../../figure-examples/published-figures.md).
