# Editable manuscript and Supporting Information templates

Download the [ACS manuscript in Word](acs-manuscript.docx) and [MOFinder-style Supporting Information in Word](supporting-information.docx). The [article proof](acs-manuscript.pdf) and [SI proof](supporting-information.pdf) show their pagination. Start a new document from a copy. For an existing article, apply the relevant styles to the latest author-edited file and preserve its live Zotero citations.

## Start a pair or revise the author's files

The two public DOCX files are content-cleared laboratory masters cut from the Predictive Synthesis Perspective and the MOFinder supplement. Both are lab exemplars. The main file incorporates ACS Word styles from the supplied article. The SI implements the laboratory’s Supporting Information layout. The [provenance record](word-masters.json) identifies each original, its SHA-256 and the separate hash of its public master. The original Perspective carries 105 Word styles and the supplied SI carries 263. The main master preserves the article style part, both running footers, and the left-aligned title. The SI preserves its source styles and adds names for reusable direct formatting. Public masters omit the source articles’ prose, figure media and personal reference fields. A clean checkout contains the binary assets. Copying and verification require no original drafts, personal citation database, or template download.

```sh
python examples/word_templates.py draft
python examples/word_templates.py revision --main Author_Main.docx --si Author_SI.docx
python examples/preprint_pair.py teaching-demo --pdf
python examples/check_manuscript.py teaching-demo/Main_Text.docx --si teaching-demo/Supporting_Information.docx --full-article --proofs
```

Choose an unused output directory. Each file in the revision command is copied byte-for-byte before editing. If only one file has been supplied, its partner starts from its own master. Replace instructional text only on the new-document path. In a revision, change the smallest affected Word runs or objects. Preserve tracked revisions, native subscripts, superscripts, footnotes, bibliography fields and their item metadata. For journal submissions use the actual author list and approved end matter.

The [editable teaching article](../examples/word/Main_Text.docx) and [editable SI](../examples/word/Supporting_Information.docx) use two deposited MOF-LA2-1 simulations at 298 K. The [article proof](../examples/word/Main_Text.pdf) and [SI proof](../examples/word/Supporting_Information.pdf) show the actual placement. Their source citations use portable Word REF fields to a named bibliography entry. An author’s Zotero documents retain their existing ADDIN fields. Refresh those fields through Zotero in the author's library.

## Article and associated material

The manuscript uses the lab’s ACS Perspective as its typographic exemplar. The page is US Letter with one-inch margins. The named article styles retain the Perspective’s 22-point Times New Roman title and double-spaced body. The source overrides its centered title style with a left-aligned paragraph and justifies the author and affiliation paragraphs. Preserve the actual title block when filling a copy. The main master begins the title, Abstract and Introduction on separate pages as in the supplied Perspective. Its running page number sits at the right. The SI uses a centered S-prefixed footer. Affiliation numbers and the correspondence mark use native superscript runs. Use sentence case for descriptive subsection headings and **Concluding Remarks** for the final scientific section. Include *hitherto* once in its prose, identifying the earlier measurement, assumption or state of knowledge to which it refers.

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

Place the centered SI title, article title and author line above the left-aligned affiliations and correspondence on page S1. The public SI names the title-block formats that the supplied MOFinder file applied directly to individual paragraphs. Use its own Heading 1 and Heading 2 hierarchy. Each numbered section begins on a new page. Keep only relevant sections. The footer carries an S prefix and a native PAGE field. Each contents row has a dot leader, a REF for the section title and a PAGEREF for its page. After reorganizing sections, check bookmarks, refresh the section and page references in Word, save, then reopen. Limit field updates to the relevant native references when a document also contains citation-manager fields.

**Delivery proof.** Compare the saved style definitions, paper size, columns, title-block overrides and margins with the corresponding master. Review any intentional journal or landscape-section override. Reopen both DOCX files and export both using Word or LibreOffice. Compare each cached SI contents entry with the rendered heading and page. Read the first and last running page labels and the first caption of every object type. Match all article callouts with the actual SI objects. Inspect each page for clipping, reflow, stranded headings and captions split from artwork. Inspect molecular orientation, small chemical labels, white space, transparency, panel alignment and legend at the actual placed size, then enlarge the page to inspect bonds and rendering. Record renderer, pages inspected, intentional overrides and any citation fields still requiring refresh.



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

The [copy command](../examples/word_templates.py) verifies both committed master hashes before initializing a new pair. The [source-to-Word example](../examples/preprint_pair.py) writes only to a new directory. The teaching [report with figures](worked-report.md) illustrates a paper developed from released observations.

## House practice and publisher requirements

The Herein paragraph, bounded use of *hitherto*, blue article callouts and S-prefixed SI are laboratory requirements. A published figure or phrase illustrates an authorial choice. Check the current instructions for the journal and article type separately. For JACS, list each SI file with a brief description of its actual contents and extension. The main template offers PDF and ZIP examples. Remove unused entries and attach only the described files. [JACS Author Guidelines](https://researcher-resources.acs.org/publish/author_guidelines?coden=jacsat)
