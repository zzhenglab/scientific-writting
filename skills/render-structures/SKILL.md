---
name: render-structures
description: Prepare COFdraw building-block and pore schemes in ACS or Nature chemical style, and render MOF, molecular and biomolecular evidence from identified structures.
---

# From crystal coordinates to chemical illustrations

For any manuscript figure, including a short preprint or redesign request, apply the [figure composition, revision and placed-page procedure](../../figure-examples/manuscript-figures.md) before choosing the layout and after assembly.

Start with the chemical comparison. Record the source DOI, CIF or PDB identifier, specimen preparation, occupancy or disorder choice, coordinate model, unit cell, assembly or chain, and the viewing direction. Save the selection and camera with the figure script. The same nominal material can have multiple coordinate models.

![Matched space-filling and chemical drawings of three COF pore fragments](../../assets/pore-wall.png)

**Same pore, two representations.** In Nguyen and colleagues’ Figure 1, the upper row shows the surface encountered by a guest. The lower row exposes the bonds and donor or acceptor groups responsible for that environment. The three columns preserve material identity. For a new figure, draw the bond network first, align the space-filling projection, and check that the distinctive group occupies the same sector in both views. [Original Figure 1](https://yaghi.berkeley.edu/pdfPublications/25Pinpoint.pdf) · [Credits](../../assets/CREDITS.md)

![Precursors and coordination units connected to MOF and COF products](../../assets/chemical-synthesis.png)

**Show the bond that creates the framework.** In Zheng and colleagues’ Figure 1, discrete linkers and coordination units sit above the extended MOF products, while the COF row traces the transformation between organic precursors and the product pore. Before adding a synthesis arrow, check denticity, orientation, stoichiometry and the state of the drawn functional group. [Original Figure 1](https://yaghi.berkeley.edu/pdfPublications/23GPTGroup.pdf)

**MOFs.** Inspect the CIF in Mercury, VESTA or a periodic viewer. Expand the lattice through the adjacent cells before cropping coordination shells. Verify bond lengths and coordination number against the source. Draw the metal polyhedron and one complete secondary building unit. Use an aperture-normal camera for the pore cross-section. Fade the surrounding periodic network and retain full opacity on the local site. Label a distance only between atoms actually present in that coordinate set.

**COFs.** Use the [COFdraw publication workflow](references/cofdraw-schemes.md) for building-block, linkage and pore schemes. Match the monomers and source recipe, keep the returned chemical export, and select the journal’s ChemDraw settings before panel layout. Use an identified CIF for a three-dimensional layer. Show the precursor and the incorporated linkage with their respective bonds. For stacked layers, use an oblique projection, one opaque front layer and paler rear layers. Match camera and scale across variants. For an electrostatic intervention show the original atoms, affected bonds and direction of charge change. Keep equivalent nitrogens the same size. Derive guest positions from simulation frames or insertion maps, identifying the selection rule.

![Local COF charge environments](../../assets/cof-fragments.png)

**Molecules.** RDKit can verify a free molecular graph and support small-molecule comparisons. For a precursor paired with a COF pore, use the same chemical drawing settings for both structures. Check bond order, formal charge, isotope, radical and stereochemistry. A SMILES for a free linker precursor and a periodic residue represent different species. Use ball-and-stick for coordination geometry, space filling for steric access and an ordinary chemical drawing for a covalent transformation.

**Proteins.** Select the experimental PDB model, chain, heme, iron, deposited ligand and proximal coordinating residue. Check alternate conformers and occupancies. In PyMOL or ChimeraX render a pale ribbon surrounding a detailed binding pocket. Align comparable sites by porphyrin atoms, keep the camera and atomic radii consistent, and annotate the measured ligand–iron distance. State the probe radius for an accessibility calculation. A coordination distance describes geometry. Binding affinity requires its own evidence.

![Three deposited heme environments](../../assets/heme-sites.png)

For new structures the lab often uses light gray carbon, pink oxygen, green nitrogen and yellow sulfur. Give every additional metal its actual displayed color. Specify which hydrogens were hidden. Retain explicit hydrogen atoms when they explain the orientation of a gas. Preserve deposited identities, drawing scale and annotations when cropping an image. Export the artwork on a white or transparent background with enough surrounding space to keep a complete chemical object.


The [PyMOL scene](../../examples/heme.pml) fetches the deposited 1DWR structure and selects the heme and its local coordination environment. Inspect the deposited residue and chain labels before adding a distance. For a comparative panel, save the aligned camera and use the same crop for each site. [PDB entry 1DWR](https://www.rcsb.org/structure/1DWR) · [COFdraw](https://github.com/zzhenglab/COFdraw)


## From chemical structure to a spatial result

![Calculated adsorption sites in three chemically identified COFs](../../assets/guest-sites.png)

In Nguyen and colleagues’ Figure 3 the reader can count and locate computed sites within each pore. The associated onset humidity is a separate experimental observable. Preserve that distinction when annotating a site with a measured material property. [Original Figure 3](https://yaghi.berkeley.edu/pdfPublications/25Pinpoint.pdf)

![Two selected guest configurations with distances to a nitro oxygen](../../assets/guest-pair.png)

The two local views use the same host, camera and atom radii. The selection rule is the Boltzmann-weighted median insertion energy within the nitro shell. A distance joins the guest center of mass to its nearest nitro oxygen. Pale framework atoms retain context while the guest and nitro group stay legible.

![H₂S and CO insertion density in the same pore section](../../assets/pore-map.png)

A configuration illustrates one placement. The map summarizes many insertions relative to uniform density. Read the shared length scale and normalization before comparing the two guests. Placing the map beside the molecular view gives the reader a way to distinguish local geometry from the distribution of sampled states.

## Reproduce a coordinate view

Run the [periodic and heme rendering script](../../examples/structures.py) with a cache directory. It expands the CIF symmetry, builds neighbor lists across adjacent cells, retains complete local groups and renders deposited heme coordinates. The COF is centered on an in-plane void and shown again as a stack with perspective. Inspect the [finished coordinate plate](../../assets/gallery/coordinate-views.svg). CrystalMaker or Mercury can supply the same views when licensed locally. Gemmi and Matplotlib reproduce the gallery without either program. The [ChimeraX ribbon recipe](../../examples/pocket.cxc) identifies chain A, His93 and the deposited CO component in 1DWR.

For a stereochemical or conformational comparison, preserve the molecular graph and identify how each conformer was found. The [matched molecular example](../../examples/molecular_comparisons.py) embeds explicit-hydrogen butane, initializes two torsional basins and minimizes each separately. Compare its ball-and-stick and space-filling views using one coordinate frame. The same script places real skeletal graphs beneath distributions of calculated descriptors. The [cobalt and heme plate](../../assets/gallery/coordination-environments.svg) shows which local coordination features survive a change in scale from an extended structure. [Worked examples with captions](../../figure-examples/README.md)

The PyMOL recipe was run against the deposited 1DWR coordinates. The local selection contains 55 atoms, including ten atoms from the proximal residue and both atoms of the carbon monoxide ligand. The ChimeraX file provides an alternative scene specification. [ChimeraX command reference](https://github.com/RBVI/ChimeraX/tree/develop/docs/user/commands)

## Draw a chemically complete COF pore

Use the [COFdraw procedure and journal settings](references/cofdraw-schemes.md) for a named material or a new design. Study the [COF-999 source figure](https://www.nature.com/articles/s41586-024-08080-x/figures/1) for building-unit colors, skeletal strokes and pendant-group labels. The [earlier TpPa counterexample](../../figure-examples/README.md#counterexample-in-the-earlier-tppa-plate) shows the loss of atom lettering and bond weight when individual structures are fitted separately.

For a new COF, get the named monomers, attachment sites, reported linkage and source conditions. Compare the precursor graph with the incorporated residue on both sides of the new bond. Preserve the complete motif when cropping a local view. Draw a layer spacing only from coordinates or the reported diffraction model. In a periodic or protein projection, use consistent element colors and radii and keep both atoms of an annotated distance visible. The [coordination examples](../../examples/coordination_environments.py) retain an intact shell and compare deposited heme sites.
