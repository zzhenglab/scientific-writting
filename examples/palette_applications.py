"""Render the same paired loading data, molecular graph and crystal in any laboratory palette."""
import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, LogNorm, to_rgb
from matplotlib.patches import FancyBboxPatch
import numpy as np
from rdkit import Chem

from diagrams import save_with_molecular_graphs
from figure_style import ROOT, palette, panel_at, set_style
from reticular_drawing import TP, place_graph, six_rings
from structures import crystal, cluster, near_center, scene, source


def weighted(color, background, alpha):
    return alpha * np.array(to_rgb(color)) + (1 - alpha) * np.array(to_rgb(background))


def render(scheme, coordinates, loadings):
    set_style(scheme)
    colors = palette(scheme)
    # The edge stays visible for all seven schemes when its fill is pale.
    contrast = sorted(colors, key=lambda c: np.dot(to_rgb(c), [.21,.72,.07]))
    dark = weighted(contrast[0], "#283038", .72)
    second = weighted(contrast[len(contrast)//2], "#283038", .68)
    fig = plt.figure(figsize=(6.5, 4.15))
    fig.subplots_adjust(left=.105, right=.972, top=.93, bottom=.12)
    ax = fig.add_axes((.105,.57,.322,.36))
    for index, (gas, color, style) in enumerate([("NO",dark,"-"),("CO",second,"--")]):
        ax.step(np.sort(loadings[:,index]), np.arange(1,len(loadings)+1)/len(loadings),
                where="post", label=gas, color=color, linestyle=style, lw=1.1)
    ax.set(xlabel="Uptake (mmol g⁻¹)",ylabel="Fraction of structures",ylim=(-.02,1.02),xlim=(-.02,1.25))
    ax.legend(frameon=False,loc="lower right")
    ax = fig.add_axes((.585,.57,.300,.36))
    edges = np.linspace(0,1.25,26)
    h,_,_ = np.histogram2d(loadings[:,0],loadings[:,1],bins=(edges,edges))
    cmap = LinearSegmentedColormap.from_list("counts", [weighted(contrast[-1],"white",.65),dark])
    mesh = ax.pcolormesh(edges,edges,np.ma.masked_equal(h.T,0),cmap=cmap,norm=LogNorm(1,h.max()),rasterized=False)
    ax.set(xlabel="NO (mmol g⁻¹)",ylabel="CO (mmol g⁻¹)",aspect="equal",xticks=[0,.5,1],yticks=[0,.5,1])
    cb = fig.colorbar(mesh,cax=fig.add_axes((.897,.57,.016,.36)),ticks=[1,10,100])
    cb.solids.set_rasterized(False)
    cb.set_label("Structures")
    ax = fig.add_axes((.045,.044,.212,.324))
    ax.set(xlim=(0,1),ylim=(0,1));ax.axis("off")
    for j,(label,c) in enumerate(zip(("Periodic CIF","Zn neighbors","Coordination shell"), (colors[0],colors[1],contrast[0]))):
        y=.83-.34*j
        ax.add_patch(FancyBboxPatch((.035,y-.095),.93,.18,boxstyle="round,pad=.012,rounding_size=.025",
                                    fc=weighted(c,"white",.29),ec=weighted(c,"#383B44",.55),lw=.75))
        ax.text(.50,y,label,ha="center",va="center")
        if j<2:
            ax.annotate("",(.5,y-.244),(.5,y-.102),arrowprops=dict(arrowstyle="->",color=dark,lw=.8))
    tp=Chem.MolFromSmiles(TP)
    vector=place_graph(fig,"precursor",(.313,.074,.253,.269),tp,
                       lambda m:[(ring,colors[0]) for ring in six_rings(m)])
    fig.text(.438,.035,"Triformylphloroglucinol",ha="center")
    xyz,els,basis=coordinates
    zn=near_center(xyz,els,"Zn",basis.sum(axis=1)/2)
    q,el=cluster(xyz,els,zn,5.1)
    distances=np.linalg.norm(q,axis=1)
    four=np.flatnonzero((el=="O")&(distances<2.3))
    if len(four)!=4:
        raise ValueError("The reference zinc site requires its four oxygen neighbors.")
    ax=fig.add_axes((.666,.070,.27,.291))
    scene(ax,q,el,radius=5.15,focus=np.where(distances<3.8,1,.28),
          polyhedra=[(np.argmin(distances),four,colors[1])])
    fig.text(.804,.035,"IRMOF-1, ZnO₄",ha="center")
    for letter,x,y in (("a",.013,.997),("b",.506,.997),("c",.013,.401),("d",.308,.401),("e",.637,.401)):
        panel_at(fig,letter,x,y)
    save_with_molecular_graphs(fig,ROOT/"assets"/"gallery"/f"palette-example-{scheme}",[vector])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scheme",choices=[str(n) for n in range(1,8)]+["all"],default="1")
    parser.add_argument("--cache",type=Path,default=Path("coordinates"))
    args=parser.parse_args()
    with Path(__file__).with_name("paired-loadings.csv").open(encoding="utf8") as f:
        data=np.array([[float(row[g]) for g in ("NO","CO")] for row in csv.DictReader(f)])
    coordinates=crystal(source(args.cache,"IRMOF-1"))
    for scheme in (range(1,8) if args.scheme=="all" else [int(args.scheme)]):
        render(scheme,coordinates,data)


if __name__=="__main__":
    main()
