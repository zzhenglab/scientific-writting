# Composing and revising manuscript figures

Apply this procedure at the first figure decision in a preprint, when changing a single panel, and again after placement. Source slides can supply data, labels and experimental order. Their slide titles and narration belong to the presentation.

## What survives a revision

**Firm laboratory rule.** Omit figure-wide title blocks, panel headlines, subtitles and takeaway sentences from the artwork, in regular and bold type alike. Apply this to outer composition layers as well as individual panels. Keep independent lowercase letters and the identifiers needed to read the evidence, including compound, condition, axis, unit, peak or short action on a schematic arrow. Put explanations in the caption. “MeOH reapplied” can identify a trace. “Methanol restores the diffraction pair” interprets it.

**Figure-specific decisions.** Read the latest user corrections, approved export and editable source before changing anything. With the figure source, keep a short figure record in the existing project notes or configuration. Record the placed width, identity and role of each panel, source, approved labels, removed headings, element and condition mappings, camera or orientation, crop and reference panel. A revision changes only the named choices. Retain the record across turns and compare it with the placed version after every rebuild. If the starting artwork is unapproved, record inherited choices separately from explicit approvals.

**Ordinary defaults.** Use the laboratory plot settings and Scheme 1 when a figure has no assigned palette. A specific figure instruction governs the named choice. “Polish,” “redesign,” “more impressive” and “publication-ready” preserve standing requirements and prior decisions. Improve the obscured comparison, enlarge the strongest evidence or recover a more faithful structure. Add an arrow, icon, box or accent only when its role can be named.

## Before drawing

Write the reader's task as a verb with an object. For a treatment sequence, place each intervention over its own measurement on a shared horizontal alignment. For a structural comparison, expose the distinguishing substituent or aperture at matched scale. Give a synthesis scheme room for the changed bond, reagents and side groups. Allocate panel area by the smallest meaningful feature the reader must resolve. Align plot interiors, molecule centers and contact sites after trimming empty margins. A molecular comparison can occupy two thirds of a row when its quantitative companion needs only one third. Determine the ratio from a placed proof.

## Choose the reference by its job

| Reader's task | Reference to open | Transfer into the new artwork |
| --- | --- | --- |
| Trace a building unit into a COF | [COFdraw and journal settings](../skills/render-structures/references/cofdraw-schemes.md) | Carry the unit tint behind dark bonds, preserve explicit bond order and stereo, orient matched residues by conserved atoms, keep heteroatoms clear of annotation and use one chemical scale. Verify attached versus free state. |
| Compare coordination, pores or packing | [Coordinate plates and rendering code](../examples/structures.py) | Use the identified CIF, expand neighboring cells, view the aperture along its normal and use a second tilted view for stacking. Preserve Å per panel inch, camera, depth selection and crop for comparisons. Inspect the entire set for occlusion. |
| Locate a bound ligand | [1DWR heme scene](../examples/heme.pml) and [matched camera transforms](../examples/heme-camera.json) | Pale ribbon provides context. Use explicit sticks and small spheres for ligand, metal and coordinating residue. Keep the ligand visible against the ribbon, retain the atom key and record chain and residue. |
| Follow experimental work or an instrument | [Submitted experimental and workflow references](submissions.md) | Place operations in physical or time order. Align the measurement with the specimen or operation. Label a connector only when its meaning is ambiguous. |
| Compare diffraction and sorption | [Zheng laboratory Figures 3 and 5 and LAMOF references](../skills/plot-figures/references/pxrd-sorption.md) | Carry experiment identity across stacked traces and matched isotherm boxes. Keep the diagnostic peak or filling step clear of text. |
| Compare measured spectra | [Spectra and breakthrough plate](README.md#adsorption-diffraction-and-spectroscopy) | Align the chemical-shift or diffraction axes and keep vertical offsets explicit. Identify a trace at its unoccupied end. Mark only the peaks used in the assignment. |
| Locate an outlier in a population | [Population methods, panels a and b](README.md#population-comparisons) | Link the two measurements on one point. Match marginal bins to their shared axis and keep extreme values visible when magnifying the dense region. A count map needs bounds and a scale. |
| Distinguish a rate or a chemical intervention | [Chemical comparisons](README.md#chemical-comparisons-and-kinetic-identifiability) | Hold common conditions and units fixed. Put the isolated intervention beside the corresponding result. Show a response landscape when a broad range of parameter pairs explains the same observation. |
| Interpret variability or an inferred effect | [Statistical evidence plate](README.md#statistical-evidence) | Give the independent unit, display individual observations where legible, and name the interval. A shade between measurements must have a defined statistical or physical meaning. |
| Compare acquisition strategies | [Acquisition and independent evaluation](README.md#acquisition-and-independent-evaluation) | Give compared strategies a common budget axis, plot the baseline and retain ties. Show individual runs beneath an aggregate only when genuine repetitions exist. |
| Follow evidence across panels | [Crystallization search, Figure 3](../assets/published/crystallinity-3.png) | Pair selected diffraction profiles with their places in the search. Use aligned identifiers to connect observations; reserve space in proportion to the evidence. |

### Drawing and camera settings

In a molecular comparison, align the conserved subgraph first and lock the scale. Show a stereocenter with the correct wedge or hash, place substituents in free space and keep the aromatic representation consistent between precursor and product. A change of ring tint identifies a building unit; element labels and formal charges remain legible above the tint. Use the COFdraw native graph for framework schemes. For discrete matched molecules, [RDKit examples](../examples/molecular_comparisons.py) give a starting layout. The [paired species plate](../assets/gallery/species-pairs.svg) uses the Nature dimensions across twelve molecules. The [renderer](../examples/diagrams.py) measures the bonds during export. If the longest substituent exceeds its box, change the orientation of both matched drawings or enlarge the box. Verify the final chemical scale against the journal template after assembly.

For an IRMOF-1 local site the coordinate example uses 0.29 Å display radii for C, N and O, 0.44 Å for Zn, 0.85 pt bonds and a 6.4 Å half-field. The COF-1 apertures use van der Waals radii and a 16 Å half-field. The stacking view rotates the same coordinates by 61° and 9° around the indicated x and z axes in the script. Use this as a reproducible COF-1 example. A different lattice requires resolving the actual layer normal. For a comparison of a substituent or guest, align on the common fragment, project the atoms, then check the rendered site for masking. Keep its neighbours in frame. Preserve the assembly, altloc, occupancy and explicit coordination in the source record.

## Color and depth at final size

Choose the manuscript width first. The [shared style](../examples/figure_style.py) supplies exact laboratory sizes for plot text, letters, frames, ticks and marks. The [chemical drawing table](../skills/render-structures/references/cofdraw-schemes.md) supplies target-specific physical dimensions for chemical labels and bonds. Compound identifiers use the general annotation scale. Match labels after importing vectors from other tools.

Assign element colors independently of treatment colors. Preserve every meaning across panels and the caption. Map a measured quantity to a declared continuous scale with fixed limits, units and normalization. Use flat fills for observational categories. Reserve variations of lightness for a named quantity, physical depth or a defined highlight.

At 6.5 inches, check a trace and a heteroatom label side by side with their neighbors. The shared settings give ordinary plot labels and ticks 8 pt, independent letters 12 pt bold, a 0.7 pt frame, 3 pt outward major ticks and a 1.2 pt default trace. Keep a condition label level with its trace. Leave an additional gap where a label could be mistaken for a bond or a peak. Treat the apparent white space, object-to-label proportions and lighting in raster references as visual estimates.

The following values come from editable teaching sources. They describe reproducible starting settings. Exact light positions and opacities in publisher rasters remain unmeasured.

- In the [orthographic renderer](../examples/structures.py), each atom has an upper-left highlight centered at (−0.30r, +0.34r), radius 0.26r. The outline is 0.35 pt and the coordination polyhedron has opacity 0.20. Foreground atoms retain their element color. The surrounding framework fades toward white. A three-dimensional pore surface requires an identified probe and surface definition. Select opacity by checking visibility of the far wall on white; a single approved pore-surface opacity across all tools is still unknown.
- In the [PyMOL example](../examples/heme.pml), cartoon transparency is 0.65 and the site sphere scale is 0.24. Switch to orthographic projection, orient the reference once, then transfer its camera after aligning the other structure. Keep foreground ligand bonds opaque.
- In the [scientific plotting examples](../examples/gallery_plots.py), a replicate trace is 0.4 pt at opacity 0.22. The [wash helper](../examples/figure_style.py) mixes pigment with white between two supplied strengths, brightest at the upper left and deepest at the lower right. For a reproducible illustration, pigment #56669E mixed with white at strengths 0.02 and 0.12 gives corner colors #FCFCFD and #EBEDF3. The color interpolation spans the object. The fill is opaque with no edge of its own. Keep any object boundary a separate stroke. This recipe is an example, with independently chosen strengths. Clip a wash to the object or selected interval and keep measured strokes above it. A wash behind an entire adsorption plot can imply a pressure dependence that the measurements do not establish. Use a flat field there.
- A default face-on porphyrin can hide an axial ligand behind iron. A tilt about an in-plane axis exposes the metal–ligand direction. Apply the identical transform to the comparison and inspect the axial bond at placed size. A pore-normal view serves a different purpose and should preserve its normal.

## Proof the composed page

Inspect the **assembled** canvas and embedded Word or PDF page at actual width. Check that each important molecular group, trace and legend is identifiable with the caption covered. Compare the outer text and all overlays against the figure record. Check for headline-like text regardless of its weight. Inspect again enlarged for crossed bonds, stereo, cropped continuation markers, occluded sites, seams and clipped letters. Reconcile panel order, atom colors, treatments and uncertainty with the caption. Automated checks cover known title slots, font sizes and export dimensions. A free-positioned phrase, a hidden substituent or a misleading gradient still requires inspection of the rendered page.


See the [workflow audit](figure-workflow-audit.md) and [placed examples](../templates/figure-workflow-proofs.pdf) for the preprint, revision and molecular-view trials.

## Carry an approval into the next export

Maintain the figure record next to the source, where the next agent will find it. For example, record “MeOH trace indigo, fixed sample order, holder above the corresponding trace, approved view along a, no explanatory heading.” For machine checks give the trace a stable SVG artist ID, such as `trace.set_gid("methanol")`. Use one SVG mark per color check. The following is a sample record for a figure with this approval.

```json
{
  "required_text": ["MeOH"],
  "removed_text": ["Return of the weaker reflection"],
  "marks": [{"id": "methanol", "property": "stroke", "color": "#56669E"}]
}
```

Run `python examples/check_artwork.py PATH/figure --panels abc --decisions PATH/decisions.json`. The checker examines the assembled SVG, including text outside its axes. To check a later PDF composition, pass `--placed-pdf PATH/article.pdf --page 2 --figure-box 72 100 540 430`, replacing the page and rectangle with the actual artwork bounds in points from the top left. The caption lies outside that box. These checks flag named removals and color changes on explicitly styled SVG marks. Outlined text, raster lettering, newly worded headlines and camera changes require visual comparison. For an intentional user change, update that decision and retain the rest.
