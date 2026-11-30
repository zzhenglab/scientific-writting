# Editable manuscript and Supporting Information templates

Download the [ACS manuscript in Word](acs-manuscript.docx) and [MOFinder-style Supporting Information in Word](supporting-information.docx). The [article proof](acs-manuscript.pdf) and [SI proof](supporting-information.pdf) show their pagination. Start a new document from a copy. For an existing article, apply the relevant styles to the latest author-edited file and preserve its live Zotero citations.

## Article and associated material

The manuscript uses the lab’s ACS Perspective as its typographic exemplar. The page is US Letter with one-inch margins. The 22-point Times New Roman title, italic author line, 12-point affiliations and double-spaced body reproduce the hierarchy of the supplied Word file. Affiliation numbers and the correspondence mark use native superscript runs. Use sentence case for descriptive subsection headings and **Concluding Remarks** for the final scientific section. Include *hitherto* once in its prose, identifying the earlier measurement, assumption or state of knowledge to which it refers.

After Concluding Remarks, include **■ ASSOCIATED CONTENT**, the **Supporting Information** subheading and the free-of-charge statement with the actual ACS article link. Describe each deposited file in its own paragraph, ending with its format. A PDF entry can name the synthesis, characterization and computational sections actually supplied. A ZIP entry can name the structure coordinates, force-field inputs or machine-readable isotherms actually deposited. Follow with **Data Availability Statement**, **■ AUTHOR INFORMATION** (Corresponding Author, Authors, Author Contributions and Notes), **■ ACKNOWLEDGMENT** and **■ REFERENCES**. Populate funding, author roles and disclosures from the authors’ approved information. The MOF-LA2-1 paper provides a published example of the PDF and ZIP descriptions. [ACS article and associated files](https://doi.org/10.1021/acscentsci.3c00018).

A data statement should identify where the reader can obtain the data and code supporting the findings. Cite a release, DOI or accession after verifying that its files resolve. The electrochemistry article illustrates this pairing of supplementary data and code. Its published GitHub link resolves to EChem-Explorations. [Published Data Availability Statement](https://pmc.ncbi.nlm.nih.gov/articles/PMC11795713/) and [study code and datasets](https://github.com/zach-zhiling-zheng/EChem-Explorations).

## Body cross-references in Word

| Location | Example | Run color |
| --- | --- | --- |
| Main article, main or supporting figure/table | Figure 1, Figures 2a–c, Table 3, Figure S100, Table S2 | **#294FA4** |
| Main article, named SI section | (Supporting Information, Section S1) | **#294FA4**, including both parentheses |
| Supporting Information, main or supporting figure/table and section | Figure 1, Figure S1, Table S2, Section S3 | **#000000** |
| Caption or table identifier | **Figure S1.** or **Table S1.** | Black, bold identifier followed by regular black text |

Write the full parenthetical reference in the article before applying the color. Color belongs to the complete reference, including the number, range and panel suffix. A Zotero citation number serves a different purpose and retains its citation style. Use the [cross-reference formatter](../examples/word_references.py) on a copy when the correction affects an entire Word document.

```sh
python examples/word_references.py article.docx article-proof.docx --kind main
python examples/word_references.py supplement.docx supplement-proof.docx --kind si
python examples/word_references.py article-proof.docx --kind main --check
```

## Supporting Information

Place the centered title block, authors, affiliations, correspondence and linked Table of Contents on page S1. Main text is 12-point Times New Roman, justified, at 1.15 line spacing with 6 points after each paragraph. Underline descriptive method subheads. Begin every numbered section on a new page. The centered footer combines a literal S with a native PAGE field. Page labels in the dotted contents combine S with PAGEREF fields linked to the section bookmarks. To update an existing document, select the body in Word and press F9. A repagination test moved the third section from S4 to S5 and changed its heading. Both the title and page in the contents followed the edit. When adding a section, bookmark its heading, duplicate a contents row and point its REF and PAGEREF fields to the new bookmark. Keep the document’s actual page numbers.

| Section in the editable template | Content |
| --- | --- |
| Section S1. General Methods and Materials | Chemicals, Analytical Techniques, Computational Methods. Identify newly measured, retrieved and calculated evidence. |
| Section S2. Synthetic Procedures | Sample preparation, identity, isolation, activation and yield. |
| Section S3. Computational Study of [Framework] | Coordinates, chemical state, numerical methods, relevant physical controls and convergence. |
| Section S4. Scanning Electron Microscopy | Specimen preparation, imaging conditions and scale. |
| Section S5. Single-Crystal X-Ray Diffraction Analysis | Collection, refinement, disorder and structure deposition. |
| Section S6. Powder X-Ray Diffraction Analysis | Wavelength, specimen state, angular interval, assignments and model comparison. |
| Section S7. Thermogravimetric Analysis | Atmosphere, mass basis, flow, heating program and transitions. |
| Section S8. Nitrogen Sorption Analysis | Activation, temperature, pressure and pore analysis. |
| Section S9. Water Sorption Analysis | Water activity, calibration, equilibration, cycling and normalization. |
| Section S10. References | Sources actually cited in the SI, in the selected journal style. |

For a computational study, keep its scientific sequence legible by naming sections for structure preparation, adsorption methods, numerical controls, molecular or biochemical models, independent evaluation, data availability and references, as applicable. Include input conditions that govern replication. For periodic calculations this can include the coordinate source, atoms or cell fixed during relaxation, electronic method, boundary conditions and convergence thresholds. In a simulation of vapor uptake, identify the ensemble, treatment of the reservoir, guest model, framework charges, equilibration and derivation of uncertainty. An experimentally established structure, a modeled preparation and a refined structure need separate identifiers when they describe different objects. Source-specific functional choices, instrument models and sweep ranges belong only to the study that used them. [Published SI, Sections S1–S3](https://knowledge.uchicago.edu/record/5686/files/oc3c00018_si_001.pdf).

Place a formal **Table Sx.** heading above each table and each figure at the end of its section. Begin the caption with a concise noun phrase or identifying sentence, followed by (a), (b) and subsequent panel descriptions in order. Bold only the identifier. Keep captions free of citations and place source attribution in the adjacent text or an appropriate credit line when required. State atom colors and any omitted atoms when a structural image requires a key. Use native superscripts and subscripts for isotopes, formulas, affiliations and exponents.

**Figure S1.** Powder diffraction patterns for the paired preparations. (a) Activated material. (b) Recovered material measured under the same conditions.

**Table S1.** Identity and preparation of the specimens used for characterization.

The [generator](../examples/word_templates.py) reproduces the two editable files using the measured lab styles. The teaching [report with figures](worked-report.md) illustrates a paper developed from released observations.
