"""Draw the four submitted plotting palettes and the independent structural palette."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from figure_style import COLORS, save, set_style

OUT=Path(__file__).resolve().parents[1]/"assets/gallery"
SCHEMES=[list(COLORS.values()),
         ["#F9DB64","#EFC8B9","#ED867C","#DD808A","#794E83"],
         ["#80AFBF","#608595","#DFC286","#C07A92","#E2C3C9"],
         ["#E0977B","#D17E5E","#C0D7D6","#9EC7C5","#EFEEF1","#D9D9D9","#BBBABA"]]


def strips():
    set_style()
    f,axs=plt.subplots(5,1,figsize=(6.5,4.25))
    f.subplots_adjust(left=.025,right=.975,top=.97,bottom=.04,hspace=.55)
    lab=["Soft pastel","Bright warm","Blue, gold and rose","Orange, teal and gray"]
    for j,(ax,row) in enumerate(zip(axs[:4],SCHEMES),1):
        ax.set(xlim=(0,8),ylim=(0,1));ax.axis("off")
        ax.text(0,.96,f"Scheme {j}    {lab[j-1]}",va="top",fontweight="bold")
        for i,col in enumerate(row):
            ax.add_patch(Rectangle((i,.23),.91,.37,facecolor=col,ec="#737680",lw=.45))
            ax.text(i+.45,.055,col,ha="center",va="center")
    ax=axs[-1];ax.axis("off");ax.set(xlim=(0,10),ylim=(0,1))
    ax.text(0,.98,"Atoms in structural illustrations",va="top",fontweight="bold")
    from structures import ELEMENT
    for i,el in enumerate(["C","N","O","S","H","B","Zn","Co","Cu","Fe"]):
        ax.scatter([i+.32],[.36],s=110,c=ELEMENT[el],ec="#737680",lw=.65)
        ax.text(i+.62,.36,el,va="center")
    save(f,OUT/"palettes",pdf=False)


if __name__=="__main__":strips()
