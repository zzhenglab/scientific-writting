"""Compose web thumbnails from the original plates and link-only teaching examples."""
from pathlib import Path
from PIL import Image
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from figure_style import panel, save, set_style, COLORS

ROOT=Path(__file__).resolve().parents[1]
ART=ROOT/"assets"
GALLERY=ART/"gallery"
# Gallery-specific crops use panel grid coordinates in the final publication PNGs.
SIZES={"scientific-schematics":(2,3),"molecular-graphs":(2,3),
       "population-methods":(3,2),"measurement-methods":(3,2),"evaluation-methods":(3,2),
       "chemical-methods":(3,2),"statistical-methods":(3,2),"coordinate-views":(3,2)}


def tile(stem,letter):
    cols,rows=SIZES[stem]
    im=Image.open(GALLERY/(stem+".png")).convert("RGB")
    j=ord(letter)-ord("a");col=j%cols;row=j//cols
    # The plot margins and physical grid gaps set the boundaries between finished panels.
    xcuts=[0,.5,1] if cols==2 else [0,.347,.672,1]
    ycuts=[0,.333,.666,1] if rows==3 else [0,.5,1]
    left,right=xcuts[col:col+2];top,bottom=ycuts[row:row+2]
    return im.crop((round(left*im.width),round(top*im.height),round(right*im.width),round(bottom*im.height)))


def strip(images,width=760,height=295):
    out=Image.new("RGB",(width,height),"white")
    for i,image in enumerate(images):
        im=image.copy();im.thumbnail((int(width/len(images))-8,height-6),Image.Resampling.LANCZOS)
        x=int((i+.5)*width/len(images)-im.width/2)
        out.paste(im,(x,(height-im.height)//2))
    return out


def catalytic_comparison():
    # Two measured activities reported in the text on PDF page 5 of Abdel-Mageed et al.
    set_style();fig,axs=plt.subplots(1,2,figsize=(6.5,2.25))
    fig.subplots_adjust(left=.10,right=.98,bottom=.26,top=.85,wspace=.52)
    a,b=axs;a.axis("off")
    a.text(.5,.73,"Cu/UiO-66",ha="center",transform=a.transAxes)
    a.text(.5,.34,"CO oxidation at 120 °C",ha="center",transform=a.transAxes)
    a.add_patch(FancyArrowPatch((.5,.64),(.5,.43),transform=a.transAxes,arrowstyle="-|>",mutation_scale=9,color=COLORS["indigo"]))
    b.scatter([0,1],[3.5,2.3],c=[COLORS["indigo"],COLORS["teal"]],s=45)
    b.set(xticks=[0,1],xticklabels=[r"Without H$_2$",r"With H$_2$"],xlim=(-.6,1.6),ylim=(0,4),ylabel=r"Rate (µmol g$_{Cu}^{-1}$ s$^{-1}$)")
    for ax,l in zip(axs,"ab"):panel(ax,l,x=-.12)
    save(fig,GALLERY/"catalyst-conditions",pdf=False)


def main():
    catalytic_comparison()
    mapping={
        4:[("molecular-graphs","c"),("molecular-graphs","d")],
        5:[("molecular-graphs","a")],6:[("scientific-schematics","c")],
        7:[("molecular-graphs","b")],8:[("measurement-methods","a")],
        9:[("measurement-methods","d"),("molecular-graphs","c")],
        10:[("measurement-methods","c"),("coordinate-views","c"),("coordinate-views","d")],
        12:[("molecular-graphs","e"),("evaluation-methods","f")],
        13:[("measurement-methods","b"),("evaluation-methods","c")],
        15:[("scientific-schematics","a"),("scientific-schematics","e")],
        16:[("scientific-schematics","d")]}
    for number,items in mapping.items():
        card=strip([tile(*item) for item in items],width=360 if len(items)==1 else 760,height=255)
        card.save(GALLERY/f"companion-{number:02}.png",optimize=True)
    upper=strip([tile("population-methods","a"),tile("coordinate-views","d"),Image.open(ART/"guest-sites.png")],1000,190)
    lower=strip([Image.open(ART/"heme-sites.png"),tile("scientific-schematics","a")],1000,175)
    preview=Image.new("RGB",(1000,365),"white")
    preview.paste(upper,(0,0));preview.paste(lower,(0,190))
    preview.save(GALLERY/"collection-preview.png",optimize=True)


if __name__=="__main__":main()
