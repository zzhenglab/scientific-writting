# Preparing a COF scheme for publication

Start with the precursor identities, the reported linkage and the figure in the primary paper. The COFdraw skill supplies an editable chemical graph. The journal template sets the physical dimensions of the drawing. Check both in the file that will appear in the article. [Current COFdraw skill](https://github.com/zzhenglab/COFdraw/blob/main/skills/cofdraw/SKILL.md) and [tested revision](https://github.com/zzhenglab/COFdraw/tree/fd0f658538d86988e2214d3b99b2710ed2c9c969/skills/cofdraw)

## Choose the source of the drawing

| What the author supplied | What the agent should do |
| --- | --- |
| A named COF and a publication | Query `library`, inspect `source_registry_errors`, then match the recipe, paper, monomers and linkage. Use `source` with the returned ID. Preserve the source layout, including an irregular or tilted pore. Read `recipe.coordinate_provenance` and `recipe.source_registered` before describing its relationship to the published figure. |
| Precursor SMILES, a COFex string or a proposed modification | For COFex, resolve the record and inspect the offered constructions. For a design, match the pair of feed molecules to a supported linkage and template. Compare the changed atoms and bond orders in the incorporated residue. An edit to chemistry or connectivity creates a designed variant requiring its own identity. |
| A layer spacing, binding site, pore diameter or three-dimensional crystal view | Retrieve the corresponding CIF and identify the coordinate model. Use a finite drawing for covalent connectivity. A perspective view made from that drawing illustrates layers. Use the matched crystal coordinates for quantitative annotations. |

For a source checkout with its dependencies installed, run these commands from the COFdraw repository. On Windows, the helper also accepts `--exe path/to/COFdraw.exe` in place of `--repo .` with the complete extracted release. Give each call a fresh output directory. [Runtime and drawing API](https://github.com/zzhenglab/COFdraw/blob/fd0f658538d86988e2214d3b99b2710ed2c9c969/skills/cofdraw/references/local-api.md)

```sh
python skills/cofdraw/scripts/cofdraw_client.py --repo . --output outputs/catalog library
python skills/cofdraw/scripts/cofdraw_client.py --repo . --output outputs/tppa source tppa-pore-v1 --style source --size 1800
```

Read `audit.drawing_status`, `audit.continuation_ports` and `audit.layout_diagnostics` in the returned `drawing.json`. Inspect any flagged crossings or close contacts in the actual SVG. Place that native vector artwork when it meets the journal settings. For chemical editing or a different journal template, open the returned CDXML in ChemDraw and export the composed scheme. Keep the COFdraw geometry through either route. RDKit can check the connectivity separately. Check the feed and incorporated structures, bond orders, charges, specified stereochemistry and continuation ports against the paper. A wavy external connection marks a cut through the network. Preserve the master CDXML when editing those ends in ChemDraw. Saving back through MOL can remove them. A presentation-only boundary cut can also show fewer atoms in the SVG than in the molecular export. Compare the recorded figure and model boundaries before interpreting that difference.

For TpPa, the tested source export returned **126 graph nodes including six continuation sites, and 138 bonds**. The audit returned `source_bound_provisional` for this source-informed layout. It preserved the recipe coordinates and reported zero nonbonded overlap pairs and zero nonincident bond crossings. The export recorded `audit.chemical_exports.ChemDraw_desktop_import_tested = false`. The free Tp aldehydes and Pa amines form a ketoenamine junction in the product. Inspect that change at a representative site, including the carbonyl oxygen, the enamine nitrogen and its hydrogen. Keep unassigned alkene geometry as supplied. These checks establish what the graph depicts. The printed bond weight and atom lettering require a separate proof. [TpPa-1 chemistry](https://doi.org/10.1021/ja308278w)

## Set the chemical drawing scale

| At final placement | ACS Document 1996 | Nature Research chemical structures |
| --- | --- | --- |
| Ordinary atom labels | 10 pt Arial or Helvetica, regular | 6 pt Arial or Helvetica, regular |
| Nominal bond length | 14.4 pt | 0.381 cm (10.8 pt) |
| Ordinary bond stroke | 0.6 pt | 0.021 cm (about 0.60 pt) |
| Multiple-bond spacing and nominal chain angle | 18% and 120° | 18% and 120° |

Use the template for the target journal. The laboratory's 8 pt general annotations and independent 12 pt bold lowercase panel letters have separate roles. Lay out the precursors, complete pore and local junction at a common chemical scale. If the pore crowds the page, give it more space or show a chemically identified segment with explicit continuation marks. Resizing an entire pore to fit a small plotting box also shrinks every nitrogen label and bond in it. [ACS chemical structure settings](https://pubsapp.acs.org/paragonplus/submission/general/graphics_prep.html) and [Nature chemical structure guide, p. 4](https://www.nature.com/documents/nr-chemical-structures-guide.pdf#page=4)

Use dark skeletal bonds with pale building-unit fills underneath. Trace one unit through the precursor, incorporated residue and pore. Keep aromatic double lines, carbonyls, formal charges, subscripts and stereochemical marks visible over every fill. In the COF-999 scheme, two ring tints identify the building units and a stronger accent follows the pendant group. In the hydrazide scheme, the local change in bonding remains recognizable across the transformation. [Zhou et al., Figure 1](https://www.nature.com/articles/s41586-024-08080-x/figures/1) and [Nguyen et al., Scheme 1](https://yaghi.berkeley.edu/pdfPublications/22COFWater.pdf#page=1)

## Inspect the deposited figure

Open the returned CDXML in the chemical editor when available. Compare the native SVG and final Word or PDF placement at the intended width, 6.5 inches for the laboratory plate. Select the same type of bond and atom label in the precursor and pore. Check their physical stroke and type size, a complete aromatic ring, an N–H or NH₂ label and every cut connection. Check the source and final file after any layout or export step. Outlined letters require visual inspection even when a file-level font check passes.

Keep the source recipe/audit, the returned editable molecular file and the inspected exports together. Record which editor and output were actually checked. If CDXML is unavailable, retain the returned MOL/SDF and SVG with the export diagnostic. The [rejected TpPa plate](../../../figure-examples/README.md#counterexample-in-the-earlier-tppa-plate) illustrates why a correct input graph and a 600 dpi PNG can still yield a poor chemical scheme.
