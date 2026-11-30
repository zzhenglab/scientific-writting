"""Render a periodic cobalt cell and local environments in deposited NO and sulfide structures."""
import argparse
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import requests
from Bio.PDB import MMCIFParser
from scipy.spatial.transform import Rotation
from structures import crystal, cluster, near_center, scene, source, ELEMENT, HERE
from figure_style import panel,save,set_style

def nearest_heme(cache,code,ligand):
    path=cache/(code+".cif")
    if not path.is_file():
        r=requests.get("https://files.rcsb.org/download/"+code+".cif",timeout=45);r.raise_for_status()
        path.write_bytes(r.content)
    model=MMCIFParser(QUIET=True).get_structure(code,path)[0]
    hemes=[r for r in model.get_residues() if r.resname=="HEM" and "FE" in r]
    ligands=[r for r in model.get_residues() if r.resname==ligand]
    heme,co=min(((h,g) for h in hemes for g in ligands),
                key=lambda pair:min(pair[0]["FE"]-a for a in pair[1] if a.element!="H"))
    fe=heme["FE"]
    pocket=[r for r in model.get_residues() if r.id[0]==" " and any(a-fe<3.1 for a in r if a.element!="H")]
    atoms=[a for r in [heme,co,*pocket] for a in r if a.element!="H" and a-fe<7.0]
    points=np.array([a.coord-fe.coord for a in atoms])
    elements=np.array([a.element.capitalize() for a in atoms])
    u=heme["NA"].coord-fe.coord;u/=np.linalg.norm(u)
    w=np.cross(u,heme["NB"].coord-fe.coord);w/=np.linalg.norm(w)
    view=Rotation.from_euler("x",48,degrees=True).as_matrix() @ np.vstack([u,np.cross(w,u),w])
    print(code, f"heme {heme.parent.id}/{heme.id[1]}, {ligand} {co.parent.id}/{co.id[1]}")
    return points,elements,view,np.array([1 if a.parent==co or a-fe<3.4 else .48 for a in atoms])


def render(cache):
    set_style()
    f,axs=plt.subplots(2,2,figsize=(6.5,4.9));f.subplots_adjust(top=.94,bottom=.08,hspace=.40)
    a,b,c,d=axs.ravel()
    xyz,els,basis=crystal(source(cache,"Co-DOBDC"))
    # One conventional unit cell, viewed along c. Draw its true nonorthogonal outline.
    frac=xyz@np.linalg.inv(basis).T;inside=np.all((frac>=-1e-6)&(frac<1-1e-6),axis=1)
    mid=basis.sum(axis=1)/2
    rad=np.max(np.linalg.norm((xyz[inside]-mid)[:,:2],axis=1))+1.8
    scene(a,xyz[inside]-mid,els[inside],radius=rad,view=np.eye(3))
    edges=np.array([basis@[u,v,.5]-mid for u,v in [(0,0),(1,0),(1,1),(0,1),(0,0)]])
    a.plot(*edges[:,:2].T,color="#56669E",lw=.65,ls="--")
    center=near_center(xyz,els,"Co",mid)
    q,e=cluster(xyz,els,center,5.8)
    oxygen=np.flatnonzero((e=="O") & (np.linalg.norm(q,axis=1)<2.5))
    if len(oxygen)<4:raise ValueError("Incomplete cobalt oxygen shell")
    scene(b,q,e,radius=6.2,focus=np.where(np.linalg.norm(q,axis=1)<=3.2,1,.27),
          polyhedra=[(0,oxygen,ELEMENT["Co"])])
    for ax,code,ligand in [(c,"8HBH","NO"),(d,"5UCU","H2S")]:
        q,e,v,focus=nearest_heme(cache,code,ligand)
        scene(ax,q,e,radius=7.3,view=v,focus=focus)
    for ax,letter,name in zip(axs.flat,"abcd",["Co-DOBDC, c-axis view","Co-DOBDC, local Co site","8HBH, heme and NO","5UCU, heme and sulfide"]):
        panel(ax,letter,x=0,y=1.01)
        ax.text(.5,-.035,name,ha="center",va="top",transform=ax.transAxes)
    save(f,HERE.parent/"assets/gallery/coordination-environments",pdf=False)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--cache",required=True,type=Path)
    render(p.parse_args().cache)
