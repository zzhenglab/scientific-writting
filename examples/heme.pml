# Run in PyMOL with network access. Save the scene before changing the camera.
fetch 1dwr, myoglobin, async=0
remove solvent
hide everything
show cartoon, myoglobin and polymer.protein
color gray85, myoglobin and polymer.protein
set cartoon_transparency, 0.65
select pocket, byres ((myoglobin and polymer.protein) within 3 of (myoglobin and resn HEM and elem Fe))
select co_ligand, myoglobin and resn CMO+CO
select site_atoms, (myoglobin and resn HEM) or pocket or co_ligand
show sticks, site_atoms and not elem H
show spheres, site_atoms and not elem H
set sphere_scale, 0.24, site_atoms
color gray70, site_atoms and elem C
color lightpink, site_atoms and elem O
color palegreen, site_atoms and elem N
color yellow, site_atoms and elem S
color tv_orange, site_atoms and elem Fe
bg_color white
set orthoscopic, on
orient site_atoms
zoom site_atoms, 4
