---
name: verify-manuscript
description: Check scientific claims, source attribution, caption-to-panel correspondence, publication artwork and compiled manuscript or SI before delivery.
---

# Verify the manuscript and artwork

Follow the two most consequential findings back to their measurements. Check other numerical claims against the corresponding table, pairing, units and uncertainty. Recalculate a reported comparison. Trace committee, model and investigator decisions to the actor that made them. Verify a deposited structure's component and chain identity against the input file.

Run `python examples/check_manuscript.py manuscript.md` or pass a Word document. The checker produces line- or paragraph-level editorial leads. Resolve them against the science and author's wording. Run `python examples/check_artwork.py path/to/figure --panels ab` on the SVG and PNG pair. The graphic test checks physical dimensions, text, letters and output resolution. Inspect the actual artwork to judge overlap, cropping, chemistry and hierarchy.

In Word, inspect Print Layout and export a PDF. Read at final size, including legends and page one of the SI. Verify caption placement, subscripts, superscripts, page breaks, table headings, numerical citation order and live Zotero fields where available. Log the file and page actually inspected. For a portable worked proof see the [example report](../../templates/worked-report.md).

In the worked report, “Herein” introduces three comparisons that reappear in the same order in the figures. The released table supplies all 1,581 pairs. At 0.010 mmol per gram, 286 preparations favor CO and 248 favor NO. At 0.050 mmol per gram, those counts fall to seven and 61. Recalculate them from the table before accepting the sentence about the reversal. The abstract gives a population count without a citation, so the checker flags it for a human check against the data. The two-page PDF places the prose on page one and the two plots with their captions and data reference on page two. [Worked report and input data](../../templates/worked-report.md)
