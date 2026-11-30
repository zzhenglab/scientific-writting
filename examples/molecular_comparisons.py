"""Connect molecular drawings to matched descriptor values and resolved conformers."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem, Crippen, rdMolTransforms

from diagrams import molecular_graph, save_with_molecular_graphs
from figure_style import COLORS, frame, panel, set_style
from structures import scene


OUT = Path(__file__).resolve().parents[1] / "assets/gallery"
GROUPS = [("O", "Phenols"), ("C", "Toluenes"), ("N#C", "Benzonitriles")]
# The same ten para substituents occur in every series. Each resulting graph is distinct.
PARA = ["F", "Cl", "Br", "I", "OC", "CC", "C(=O)N", "C(=O)OC", "S(=O)(=O)C", "OC(F)(F)F"]


def graph(substituent, para):
    return f"{substituent}c1ccc({para})cc1"


def render_distributions(ax, fragments):
    frame(ax)
    panel(ax, "a", x=-.13, y=1.03)
    seen = set()
    colors = [COLORS["pink"], COLORS["teal"], COLORS["periwinkle"]]
    vectors = []
    for position, ((group, name), fill) in enumerate(zip(GROUPS, colors), start=1):
        values = []
        for substituent in PARA:
            mol = Chem.MolFromSmiles(graph(group, substituent))
            key = Chem.MolToSmiles(mol)
            if key in seen:
                raise ValueError(f"Duplicate graph {key}")
            seen.add(key)
            values.append(Crippen.MolLogP(mol))
        ax.boxplot([values], positions=[position], widths=.48, showfliers=False,
                   patch_artist=True, boxprops={"facecolor":fill, "alpha":.48, "linewidth":.75},
                   medianprops={"color":"#303746"}, whiskerprops={"linewidth":.75},
                   capprops={"linewidth":.75})
        # Fixed positions match the same para substituent across the three series.
        ax.scatter(position + np.linspace(-.14,.14,len(values)), values,
                   s=11, c=fill, edgecolors="#394454", linewidths=.45, zorder=3)
        subax = fragments[position-1]
        subax.set(xlim=(0,1),ylim=(0,1))
        subax.axis("off")
        box = (0,.10,1,.84)
        artist, svg, _ = molecular_graph(subax, graph(group,"OC"), box)
        key = f"para-methoxy-{position}"
        artist.set_gid(key)
        vectors.append((subax,key,svg,box))
    ax.set(xlim=(.45,3.55), ylabel="Calculated log P", xticks=[1,2,3],
           xticklabels=[name for _,name in GROUPS])
    if len(seen) != 30:
        raise ValueError("Expected ten distinct molecules per series")
    return vectors


def optimized_butane(angle):
    mol = Chem.AddHs(Chem.MolFromSmiles("CCCC"))
    embed = AllChem.ETKDGv3()
    embed.randomSeed = 42
    if AllChem.EmbedMolecule(mol, embed) != 0:
        raise ValueError("Butane conformer embedding failed")
    conf = mol.GetConformer()
    rdMolTransforms.SetDihedralDeg(conf, 0, 1, 2, 3, angle)
    if AllChem.MMFFOptimizeMolecule(mol, maxIters=500) != 0:
        raise ValueError("MMFF minimization failed")
    theta = rdMolTransforms.GetDihedralDeg(conf, 0, 1, 2, 3)
    if abs(abs(theta) - angle) > 10:
        raise ValueError(f"Optimization left the specified torsional basin: {theta}")
    positions = conf.GetPositions()
    origin = positions[[1,2]].mean(axis=0)
    horizontal = positions[2] - positions[1]
    horizontal /= np.linalg.norm(horizontal)
    vertical = positions[0] - positions[1]
    vertical -= np.dot(vertical,horizontal)*horizontal
    vertical /= np.linalg.norm(vertical)
    normal = np.cross(horizontal,vertical)
    view = np.vstack([horizontal, .90*vertical+.436*normal, -.436*vertical+.90*normal])
    elements = np.array([atom.GetSymbol() for atom in mol.GetAtoms()])
    return (positions-origin)@view.T, elements, theta


def render():
    set_style()
    plt.rcParams["image.composite_image"] = False
    fig = plt.figure(figsize=(6.5,3.63))
    grid = fig.add_gridspec(1,2,width_ratios=[1.12,1],left=.085,right=.98,
                            bottom=.11,top=.90,wspace=.22)
    left = grid[0].subgridspec(2,3,height_ratios=[3.5,1],hspace=.25,wspace=0)
    ax = fig.add_subplot(left[0,:])
    fragments = [fig.add_subplot(left[1,i]) for i in range(3)]
    vectors = render_distributions(ax,fragments)
    right = grid[1].subgridspec(2,2,hspace=.32,wspace=.02)
    models = [optimized_butane(angle) for angle in (180,60)]
    for row, (letter, spacefill) in enumerate([("b",False),("c",True)]):
        for col, (xyz,elements,angle) in enumerate(models):
            ax = fig.add_subplot(right[row,col])
            scene(ax,xyz,elements,radius=4,view=np.eye(3),spacefill=spacefill)
            if col == 0:
                panel(ax,letter,x=-.13,y=1.05)
            if row == 1:
                label = "Anti" if col == 0 else "Gauche"
                ax.text(.5,-.07,f"{label}, {abs(angle):.0f}°",ha="center",
                        transform=ax.transAxes)
    save_with_molecular_graphs(fig,OUT/"molecular-comparisons",vectors)


if __name__ == "__main__":
    render()
