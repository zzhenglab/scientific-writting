"""Render symmetry-expanded CIFs and one deposited heme pocket in orthographic projection."""
import argparse
from itertools import product
from pathlib import Path

import gemmi
import matplotlib.pyplot as plt
import numpy as np
import requests
from Bio.PDB import MMCIFParser
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.colors import to_rgb
from scipy.spatial import ConvexHull, cKDTree
from scipy.spatial.transform import Rotation

from figure_style import panel, save, set_style

HERE = Path(__file__).resolve().parent
REV = "6498ab1eec9c8e0f063dcd0d71dd7add372c529b"
BASE = f"https://raw.githubusercontent.com/iRASPA/RASPA2/{REV}/structures/mofs/cif/"
ELEMENT = {"C":"#B5B8BE","N":"#76A68A","O":"#D994A7","S":"#E2BB57","Fe":"#CA854D",
           "Zn":"#728AB9","Cu":"#50A89B","B":"#AB94BB","H":"#FFFFFF","Co":"#798BB0"}
COVALENT = {"C":.76,"N":.71,"O":.66,"S":1.05,"Fe":1.26,"Zn":1.22,"Cu":1.32,"B":.84,"Co":1.26,"H":.31}
RADII = {"C":.29,"N":.29,"O":.29,"S":.38,"Fe":.45,"Zn":.44,"Cu":.44,"B":.30,"Co":.44,"H":.20}
CAMERA = Rotation.from_euler("xyz", [18,-21,9], degrees=True).as_matrix()


def source(cache, name):
    path = cache / (name + ".cif")
    if not path.is_file():
        cache.mkdir(parents=True,exist_ok=True)
        url = ("https://files.rcsb.org/download/1DWR.cif" if name=="1DWR" else BASE+name+".cif")
        result=requests.get(url,timeout=45)
        result.raise_for_status()
        path.write_bytes(result.content)
    return path


def crystal(path):
    model = gemmi.read_small_structure(str(path))
    sites = [s for s in model.get_all_unit_cell_sites() if s.element.name != "H"]
    frac = np.array([[s.fract.x,s.fract.y,s.fract.z] for s in sites]) % 1
    basis = np.asarray(model.cell.orth.mat)
    shifts = np.array(list(product([-1,0,1],repeat=3)))
    xyz = ((frac[None,:,:]+shifts[:,None,:]).reshape(-1,3) @ basis.T)
    names=np.tile([s.element.name for s in sites],len(shifts))
    return xyz,names,basis


def cluster(xyz,elements,center,radius):
    distance=np.linalg.norm(xyz-center,axis=1)
    keep=distance<=radius
    return xyz[keep]-center,elements[keep]


def mix_with_white(color, strength):
    return 1-(1-np.array(to_rgb(color)))*strength


def scene(ax,xyz,els,*,radius,view=CAMERA,focus=None,polyhedra=None,spacefill=False):
    """Distance rules give display contacts. No bond orders or optimized poses are inferred."""
    projected=xyz @ view.T
    if focus is None:focus=np.ones(len(els))
    radii = {el: gemmi.Element(el).vdw_r for el in set(els)} if spacefill else RADII
    if polyhedra:
        for center,neighbors,color in polyhedra:
            q=projected[neighbors,:2]
            for face in ConvexHull(xyz[neighbors]).simplices:
                ax.add_collection(PolyCollection([q[face]],facecolors=color,edgecolors=color,
                                                 linewidths=.45,alpha=.20,zorder=1))
    segments=[];colors=[]
    for i,j in sorted(cKDTree(xyz).query_pairs(2.8)):
        length=np.linalg.norm(xyz[i]-xyz[j])
        if .6<length<1.17*(COVALENT[els[i]]+COVALENT[els[j]]):
            segments.append(projected[[i,j],:2])
            colors.append(mix_with_white("#56616B", min(focus[i],focus[j])*.90))
    ax.add_collection(LineCollection(segments,colors=colors,linewidths=.85,zorder=2))
    for i in np.argsort(projected[:,2]):
        x,y=projected[i,:2];r=radii[els[i]]
        f=focus[i];clr=mix_with_white(ELEMENT[els[i]],f)
        ax.add_patch(plt.Circle((x,y),r,color=clr,ec=mix_with_white("#59626C",f*.9),lw=.35,zorder=3))
        ax.add_patch(plt.Circle((x-r*.30,y+r*.34),r*.26,color=mix_with_white(ELEMENT[els[i]],f*.35),lw=0,zorder=3))
    ax.set(xlim=(-radius,radius),ylim=(-radius,radius),aspect="equal")
    ax.axis("off")


def near_center(xyz, names, element, target):
    options=np.flatnonzero(names==element)
    return xyz[options[np.argmin(np.linalg.norm(xyz[options]-target,axis=1))]]


def heme(path):
    model=MMCIFParser(QUIET=True).get_structure("1DWR",path)[0]
    res=next(r for r in model.get_residues() if r.resname=="HEM")
    fe=res["FE"];chain=res.parent
    co=next(r for r in chain if r.resname=="CMO")
    his=min((r for r in chain if r.resname=="HIS" and "NE2" in r),key=lambda r:r["NE2"]-fe)
    site=[a for r in [res,co,his] for a in r if a.element!="H"]
    xyz=np.array([a.coord-fe.coord for a in site])
    els=np.array([a.element.capitalize() for a in site])
    # The two in-plane porphyrin vectors define the camera across repeated renderings.
    axis=(res["NA"].coord-fe.coord);axis/=np.linalg.norm(axis)
    normal=np.cross(axis,res["NB"].coord-fe.coord);normal/=np.linalg.norm(normal)
    camera=Rotation.from_euler("x",42,degrees=True).as_matrix()@np.vstack([axis,np.cross(normal,axis),normal])
    focus=np.array([1 if a.parent!=res or a.element in ["FE","N"] else .68 for a in site])
    return xyz,els,camera,focus


def render(cache):
    set_style()
    fig,axes=plt.subplots(2,3,figsize=(6.5,4.1))
    fig.subplots_adjust(left=.045,right=.985,bottom=.09,top=.90,wspace=.14,hspace=.43)
    zinc,ze,zb=crystal(source(cache,"IRMOF-1"))
    znear=near_center(zinc,ze,"Zn",zb.sum(axis=1)/2)
    q,e=cluster(zinc,ze,znear,6.3)
    metal=np.argmin(np.linalg.norm(q,axis=1)); oxygen=np.flatnonzero((e=="O")&(np.linalg.norm(q,axis=1)<2.3))
    if len(oxygen)!=4:raise ValueError("Expected four oxygen neighbors around the selected IRMOF-1 zinc")
    scene(axes[0,0],q,e,radius=6.4,focus=np.where(np.linalg.norm(q,axis=1)<3.8,1,.32),
          polyhedra=[(metal,oxygen,ELEMENT["Zn"])])
    copper,ce,cb=crystal(source(cache,"Cu-BTC"))
    central=near_center(copper,ce,"Cu",cb.sum(axis=1)/2)
    dist=np.linalg.norm(copper-central,axis=1)
    mate=copper[np.flatnonzero((ce=="Cu")&(dist>.5)&(dist<3.0))[0]]
    q,e=cluster(copper,ce,(central+mate)/2,6.5)
    scene(axes[0,1],q,e,radius=6.8,focus=np.where(np.linalg.norm(q,axis=1)<4.4,1,.35))
    co,el,basis=crystal(source(cache,"COF-1"));target=basis @ np.array([0.,0.,.25])
    layer=co[np.abs(co[:,2]-target[2])<.7]
    candidates=np.array([basis @ [u,v,.25] for u in np.linspace(0,1,81) for v in np.linspace(0,1,81)])
    distances=cKDTree(layer[:,:2]).query(candidates[:,:2])[0]
    target=candidates[np.argmax(distances)]
    delta=co-target
    keep=(np.linalg.norm(delta[:,:2],axis=1)<15.5)&(np.abs(delta[:,2])<.7)
    scene(axes[0,2],delta[keep],el[keep],radius=16.0,view=np.eye(3),spacefill=True)
    keep=(np.linalg.norm(delta[:,:2],axis=1)<15.5)&(np.abs(delta[:,2])<3.9)
    scene(axes[1,0],delta[keep],el[keep],radius=16.0,view=Rotation.from_euler("xz",[61,9],degrees=True).as_matrix(),
          focus=np.where(delta[keep,2]<-.8,.33,np.where(delta[keep,2]>.8,1,.66)))
    local,le,cam,focus=heme(source(cache,"1DWR"))
    scene(axes[1,1],local,le,radius=9,view=cam,focus=focus)
    near=np.linalg.norm(local,axis=1)<4.4
    scene(axes[1,2],local[near],le[near],radius=4.8,view=cam,focus=focus[near])
    labels=["IRMOF-1, Zn site","Cu-BTC, paddlewheel","COF-1, layer normal","COF-1, tilted stack",
            "1DWR, heme and ligand","1DWR, Fe coordination"]
    for ax,label,letter in zip(axes.flat,labels,"abcdef"):
        panel(ax,letter,x=0,y=1.02)
        ax.text(.5,-.045,label,ha="center",va="top",transform=ax.transAxes)
    save(fig,HERE.parent/"assets/gallery/coordinate-views",pdf=False)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache",type=Path,required=True,help="Input CIF/mmCIF directory; missing inputs are retrieved")
    render(parser.parse_args().cache)
