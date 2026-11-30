"""Original teaching schematics and molecular graphs. Reaction motifs are schematic residues."""
from io import BytesIO
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch, FancyArrowPatch
import xml.etree.ElementTree as ET
import pymupdf
import numpy as np
from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D
from PIL import Image
from figure_style import COLORS, INK, panel, save, set_style

HERE=Path(__file__).resolve().parent
IND,TEAL,PEACH,GOLD,MAUVE=[COLORS[s] for s in ("indigo","teal","peach","gold","mauve")]


def canvas(height=6.0):
    fig,axes=plt.subplots(3,2,figsize=(6.5,height))
    fig.subplots_adjust(left=.04,right=.975,bottom=.05,top=.955,hspace=.34,wspace=.12)
    for ax,l in zip(axes.flat,"abcdef"):
        ax.set(xlim=(0,10),ylim=(0,5));ax.axis("off");panel(ax,l,x=0,y=1.02)
    return fig,axes.ravel()


def label(ax,x,y,s):
    return ax.text(x,y,s,ha="center",va="center")


def arrow(ax,p,q,dashed=False):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle="-|>",mutation_scale=8,lw=1,
                 color=IND,linestyle="--" if dashed else "-",shrinkA=1,shrinkB=1))


def cell(ax,x,y,w,h,s,col):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.08,rounding_size=.12",
                 fc=col,ec=IND,lw=.7,alpha=.75));label(ax,x+w/2,y+h/2,s)


def molecular_graph(ax,smiles,box,rotation_deg=0):
    """Use RDKit's 2D bond coordinates for editable SVG strokes and atom labels."""
    mol=Chem.MolFromSmiles(smiles)
    if mol is None:raise ValueError(smiles)
    rdDepictor.Compute2DCoords(mol)
    x,y,w,h=box
    from reticular_drawing import colored_graph, six_rings, PA_COLOR
    # Draw into the physical aspect ratio of the placed box.
    lower, upper = ax.transData.transform([(x, y), (x+w, y+h)])
    box_width, box_height = (upper-lower) / ax.figure.dpi
    size = (max(1, round(350*box_width)), max(1, round(350*box_height)))
    svg=colored_graph(mol, size, lambda molecule: [(ring,PA_COLOR) for ring in six_rings(molecule)],
                      existing_coords=True, nature_units_per_pt=350/72, rotation_deg=rotation_deg)
    with pymupdf.open(stream=svg.encode("utf8"),filetype="svg") as doc:
        pix=doc[0].get_pixmap(matrix=pymupdf.Matrix(3,3),alpha=True)
        with Image.open(BytesIO(pix.tobytes("png"))) as raster:
            artist=ax.imshow(np.array(raster),extent=(x,x+w,y,y+h),aspect="auto",interpolation="lanczos",zorder=0)
    return artist,svg,box


def process():
    f,(a,b,c,d,e,g)=canvas()
    cell(a,.25,3.1,3.3,1,"Research model",GOLD);cell(a,5.9,3.1,3.7,1,"Execution harness",PEACH)
    arrow(a,(3.65,3.6),(5.8,3.6));label(a,4.75,4.35,"Choose skill")
    cell(a,5.9,.35,3.7,1,"Instrument",COLORS["pink"]);cell(a,.25,.35,3.3,1,"Evaluator",COLORS["lavender"])
    arrow(a,(7.7,3),(7.7,1.5));arrow(a,(5.75,.85),(3.7,.85));arrow(a,(1.85,1.48),(1.85,3.0),True)
    label(a,5.0,1.42,"Evidence")
    phases=["Solid","Liquid","Reporter"]
    for x,t,col in zip([.25,3.65,7.05],phases,[GOLD,PEACH,COLORS["lavender"]]):
        cell(b,x,2.35,2.55,1,t,col)
    arrow(b,(2.9,2.85),(3.55,2.85));arrow(b,(6.3,2.85),(6.95,2.85))
    for x,t in [(1.5,"Inventory"),(4.9,"Free species"),(8.35,"Bound\nfraction")]: label(b,x,1.15,t)
    # Two polymer paths are conceptual, not crystallographic coordinate models.
    for x in [.9,6.0]:
        for j in range(4):
            c.plot([x,x+2.8],[1+j*.65,1+j*.65],c=IND,alpha=.65,lw=1.7)
        for j in range(5):
            c.plot([x+j*.7]*2,[1,2.95],c=TEAL,alpha=.65,lw=1.4)
    xx=np.linspace(.55,4,140);c.plot(xx,3.35+.25*np.sin(xx*4),c=MAUVE,lw=2)
    xx=np.linspace(5.7,9.15,140);c.plot(xx,1.97+.54*np.sin(xx*4),c=MAUVE,lw=2)
    label(c,2.3,.4,"Surface contact");label(c,7.4,.4,"Penetrating chain")
    label(d,2.6,4.1,"Sorbent");label(d,7.45,4.1,"Collector")
    d.add_patch(Rectangle((1.4,.7),2.4,2.9,fc=GOLD,ec=IND))
    d.add_patch(Rectangle((6.6,.7),1.7,2.9,fc="#E0EFEE",ec=IND))
    xx=np.linspace(1.65,3.55,40)
    for y in [1.25,1.65,2.05,2.45,2.85]:d.plot(xx,np.full(40,y),color=IND,lw=.7)
    arrow(d,(3.9,2.5),(6.5,2.5));label(d,5.2,3.25,"Vapor");label(d,7.45,1.25,"Liquid")
    cell(e,.35,2.8,3.6,1,"Phase evidence",GOLD);cell(e,6.0,2.8,3.5,1,"Revised assay",COLORS["lavender"])
    arrow(e,(4.05,3.3),(5.9,3.3));arrow(e,(7.7,2.7),(7.7,1.6))
    label(e,2.2,1.15,"Recovered solid");label(e,7.65,.9,"Phase and solution")
    for x,t in [(1.5,"Host"),(5.05,"Site"),(8.4,"Rate")]:
        g.add_patch(Circle((x,2.65),.72,fc={"Host":GOLD,"Site":PEACH,"Rate":COLORS["lavender"]}[t],ec=IND,lw=.75))
        label(g,x,.98,t)
    arrow(g,(2.35,2.65),(4.2,2.65));arrow(g,(5.9,2.65),(7.52,2.65))
    save(f,HERE.parent/"assets/gallery/scientific-schematics",pdf=False)


def fragments():
    plt.rcParams["image.composite_image"]=False
    f,axes=canvas(height=4.25)
    specs=[
        ("*OCCCCCCN=[N+]=[N-]","*OCCCCCCN","Pendant azide","Pendant amine"),
        ("N[C@@H](CCCCN)C(=O)O","N(CCCN)(CCCN)CCCN","L-lysine","TAPA"),
        ("NC(=O)O","NC(=O)[O-]","Carbamic acid","Carbamate"),
        ("O=C=O","O=C(O)[O-]","Carbon dioxide","Bicarbonate"),
        ("OC(=O)c1ccccc1","OC(=O)c1ccncc1","Benzoic acid","Isonicotinic acid"),
        ("OB(O)c1ccc(B(O)O)cc1","O=C(O)c1ccc(C(=O)O)cc1","Diboronic acid","Terephthalic acid")]
    vectors=[]
    for ax,(one,two,s1,s2) in zip(axes,specs):
        for molecule,box in [(one,(.05,1.15,4.7,3.2)),(two,(5.20,1.15,4.7,3.2))]:
            # Rotate the two pendant chains together to leave room for the terminal azide.
            angle = 25 if s1 == "Pendant azide" else 0
            artist,xml,_=molecular_graph(ax,molecule,box,rotation_deg=angle)
            key="chemical-fragment-"+str(len(vectors))
            artist.set_gid(key)
            vectors.append((ax,key,xml,box))
        label(ax,2.4,.54,s1);label(ax,7.55,.54,s2)
    save_with_molecular_graphs(f,HERE.parent/"assets/gallery/species-pairs",vectors)


def save_with_molecular_graphs(f,stem,vectors):
    """Preserve each molecular drawing as editable chemical bonds in the SVG."""
    base=save(f,stem,pdf=False,close=False)
    # Retain native RDKit bond paths in the public SVG at the image position.
    ns="http://www.w3.org/2000/svg"
    ET.register_namespace("",ns)
    tree=ET.parse(base.with_suffix(".svg"))
    root=tree.getroot()
    for ax,key,xml,(x,y,w,h) in vectors:
        group=next(g for g in root.iter() if g.get("id")==key)
        parent=next(p for p in root.iter() if group in list(p))
        index=list(parent).index(group)
        parent.remove(group)
        native=ET.fromstring(xml)
        (left,bottom),(right,top)=ax.transData.transform([(x,y),(x+w,y+h)])/f.dpi*72
        native.attrib.update(id=key,x=str(left),y=str(f.get_figheight()*72-top),width=str(right-left),
                             height=str(top-bottom),preserveAspectRatio="xMidYMid meet")
        parent.insert(index,native)
    tree.write(base.with_suffix(".svg"),encoding="utf-8",xml_declaration=True)
    plt.close(f)


if __name__=="__main__":
    set_style()
    process()
    fragments()
