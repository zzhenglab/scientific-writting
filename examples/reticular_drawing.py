"""Reproduce the archived TpPa style counterexample. For new figures, use the COFdraw workflow in the structure skill."""
from io import BytesIO
from pathlib import Path
import xml.etree.ElementTree as ET

import matplotlib.pyplot as plt
import numpy as np
import pymupdf
from PIL import Image
from rdkit import Chem
from rdkit.Chem import rdDepictor, rdMolDescriptors
from rdkit.Chem.Draw import rdMolDraw2D

from figure_style import ROOT, palette, panel_at, set_style

SVG = "{http://www.w3.org/2000/svg}"
TP = "O=Cc1c(O)c(C=O)c(O)c(C=O)c1O"
PA = "Nc1ccc(N)cc1"
TP_COLOR, PA_COLOR, _, _, _, _, BOND = palette(7)
O_INK = "#99465A"
N_INK = "#276377"


def colored_graph(mol, size, ring_colors, *, existing_coords=False, spotlight=False,
                  nature_units_per_pt=None, rotation_deg=0):
    """Keep atom and bond data intact. Ring fills are separate editable paths below the bonds."""
    molecule = Chem.Mol(mol)
    if not existing_coords:
        rdDepictor.Compute2DCoords(molecule)
    drawer = rdMolDraw2D.MolDraw2DSVG(*size)
    opt = drawer.drawOptions()
    opt.clearBackground = False
    opt.useBWAtomPalette()
    def rgb(value):
        return tuple(int(value[i:i+2], 16)/255 for i in (1,3,5))
    opt.updateAtomPalette({6:rgb(BOND), 7:rgb(N_INK), 8:rgb(O_INK)})
    opt.bondLineWidth = 2.3
    opt.padding = .045
    opt.dummiesAreAttachments = True
    opt.addStereoAnnotation = False
    if nature_units_per_pt is not None:
        from matplotlib import font_manager
        # Nature's nominal 10.8 pt bond uses the 1.5-unit RDKit depiction bond.
        target_bond = 10.8 * nature_units_per_pt
        opt.fixedBondLength = target_bond / 1.5
        opt.fixedFontSize = round(6 * nature_units_per_pt)
        opt.fontFile = font_manager.findfont("Arial", fallback_to_default=False)
        opt.bondLineWidth = 0.60 * nature_units_per_pt
        opt.padding = 0.02
        opt.rotate = rotation_deg
    drawer.DrawMolecule(molecule)
    if nature_units_per_pt is not None and molecule.GetNumBonds():
        bond = molecule.GetBondWithIdx(0)
        a = drawer.GetDrawCoords(bond.GetBeginAtomIdx())
        b = drawer.GetDrawCoords(bond.GetEndAtomIdx())
        if abs(np.hypot(a.x-b.x, a.y-b.y) - target_bond) > target_bond * .01:
            raise ValueError("The molecular box cannot accommodate the selected bond length.")
    drawer.FinishDrawing()
    root = ET.fromstring(drawer.GetDrawingText())
    fills = ET.Element(SVG+"g", {"class":"building-unit-fills"})
    for ring, color in ring_colors(molecule):
        points = [drawer.GetDrawCoords(i) for i in ring]
        xy = " ".join(f"{p.x:.2f},{p.y:.2f}" for p in points)
        ET.SubElement(fills, SVG+"polygon", {"points":xy, "fill":color, "stroke":"none"})
    if spotlight:
        for element, tint in ((8,TP_COLOR),(7,PA_COLOR)):
            for atom in molecule.GetAtoms():
                if atom.GetAtomicNum() != element:
                    continue
                pt=drawer.GetDrawCoords(atom.GetIdx())
                bond=drawer.GetDrawCoords(atom.GetNeighbors()[0].GetIdx())
                radius=.45*np.hypot(pt.x-bond.x,pt.y-bond.y)
                ET.SubElement(fills, SVG+"circle", {"cx":str(pt.x), "cy":str(pt.y), "r":str(radius),
                                                    "fill":tint, "fill-opacity":".55"})
    root.insert(0, fills)
    return ET.tostring(root, encoding="unicode")


def six_rings(molecule):
    return [r for r in molecule.GetRingInfo().AtomRings() if len(r)==6]


def pore_colors(molecule):
    # Aromatic Pa rings and quinoid Tp rings encode different incorporated building units.
    for ring in six_rings(molecule):
        phenylene = all(molecule.GetAtomWithIdx(i).GetIsAromatic() for i in ring)
        yield ring, PA_COLOR if phenylene else TP_COLOR


def place_graph(fig, gid, bounds, mol, color_rule, *, existing=False, spotlight=False):
    ax = fig.add_axes(bounds)
    ax.set(xlim=(0,1), ylim=(0,1))
    ax.axis("off")
    w, h = fig.get_size_inches()*np.array(bounds[2:])
    size = (round(350*w), round(350*h))
    svg = colored_graph(mol, size, color_rule, existing_coords=existing, spotlight=spotlight)
    with pymupdf.open(stream=svg.encode(), filetype="svg") as doc:
        pixels = doc[0].get_pixmap(matrix=pymupdf.Matrix(2,2), alpha=True)
        with Image.open(BytesIO(pixels.tobytes("png"))) as img:
            artist = ax.imshow(np.array(img), extent=(0,1,0,1),aspect="auto", interpolation="lanczos")
    artist.set_gid(gid)
    return ax, gid, svg, (0,0,1,1)


def chemistry():
    tp, pa = (Chem.MolFromSmiles(s) for s in (TP, PA))
    pore = Chem.MolFromMolFile(str(Path(__file__).with_name("tppa-pore.mol")),removeHs=False)
    if not pore or [rdMolDescriptors.CalcMolFormula(m) for m in (tp,pa)] != ["C9H6O6", "C6H8N2"]:
        raise ValueError("The reference precursors or COFdraw graph could not be identified")
    rings = list(pore_colors(pore))
    if [sum(c==color for _,c in rings) for color in (TP_COLOR,PA_COLOR)] != [6,6]:
        raise ValueError("The finite pore must contain six Tp and six Pa building units")
    if sum(a.GetAtomicNum()==0 for a in pore.GetAtoms()) != 6:
        raise ValueError("The outer six connections define the finite drawing boundary")
    motif=Chem.MolFromSmarts("[O]=[C]1[C](=[CH][NH][c]2[cH][cH][c]([NH])[cH][cH]2)[C](=[O])[C](=[CH])[C](=[O])[C]1=[CH]")
    match = pore.GetSubstructMatch(motif)
    if not match:
        raise ValueError("The carbonyl, enamine nitrogen and phenylene must share the same junction")
    # Cut at matched bonds, then keep the connected central motif with dummy continuation atoms.
    selected=set(match)
    boundary=[b.GetIdx() for b in pore.GetBonds()
              if (b.GetBeginAtomIdx() in selected) != (b.GetEndAtomIdx() in selected)]
    fragments=Chem.GetMolFrags(Chem.FragmentOnBonds(pore,boundary),asMols=True,sanitizeFrags=True)
    detail=next(m for m in fragments if m.HasSubstructMatch(motif))
    for atom in detail.GetAtoms():
        if atom.GetAtomicNum()==0:
            atom.SetIsotope(0)
    return tp, pa, pore, detail


def render():
    from diagrams import save_with_molecular_graphs
    set_style()
    plt.rcParams["image.composite_image"] = False
    fig=plt.figure(figsize=(6.5,4.35))
    tp,pa,pore,detail=chemistry()
    vectors=[]
    same=lambda pigment: lambda mol: [(ring,pigment) for ring in six_rings(mol)]
    panel_at(fig,"a",.018,.987)
    vectors.append(place_graph(fig,"tp-precursor",(.035,.59,.262,.32),tp,same(TP_COLOR)))
    vectors.append(place_graph(fig,"pa-precursor",(.046,.385,.239,.15),pa,same(PA_COLOR)))
    fig.text(.164,.566,"Triformylphloroglucinol (Tp)",ha="center")
    fig.text(.165,.535,"+",ha="center",va="center")
    fig.text(.164,.365,"p-Phenylenediamine (Pa-1)",ha="center")
    ax=fig.add_axes((.287,.52,.178,.21));ax.axis("off")
    ax.annotate("",(.97,.53),(.02,.53),xycoords="axes fraction",
                arrowprops=dict(arrowstyle="-|>", color=BOND,lw=1.0,mutation_scale=9))
    ax.text(.5,.64,"AcOH, dioxane",ha="center")
    ax.text(.5,.32,"120 °C, 72 h",ha="center")
    panel_at(fig,"b",.47,.987)
    vectors.append(place_graph(fig,"cofdraw-tppa",(.458,.285,.525,.65),pore,pore_colors,existing=True))
    fig.text(.725,.265,"TpPa-1",ha="center",weight="bold")
    panel_at(fig,"c",.023,.31)
    vectors.append(place_graph(fig,"incorporated-junction",(.07,.006,.48,.249),detail,pore_colors,spotlight=True))
    fig.text(.57,.148,"Carbonyl-bearing Tp residue",color=O_INK)
    fig.text(.57,.084,"Enamine N bonded to the Pa ring",color=N_INK)
    save_with_molecular_graphs(fig,ROOT/"assets/gallery/molecular-graphs",vectors)


if __name__=="__main__":
    render()
