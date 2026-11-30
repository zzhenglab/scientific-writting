"""Rebuild four teaching plates. Measured and illustrative series are identified in the gallery."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import MaxNLocator
from scipy.stats import norm
from scipy.integrate import cumulative_trapezoid
from figure_style import COLORS, frame, panel, save, set_style

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "assets" / "gallery"
IND, TEAL, MAUVE, GOLD = [COLORS[k] for k in ("indigo", "teal", "mauve", "gold")]
CMAP = LinearSegmentedColormap.from_list("density", ["white", COLORS["periwinkle"], IND])
set_style()


def grid():
    fig, axes = plt.subplots(2, 3, figsize=(6.5, 4.2))
    fig.subplots_adjust(left=.105, right=.975, bottom=.13, top=.90, wspace=.62, hspace=.78)
    for ax, letter in zip(axes.flat, "abcdef"):
        frame(ax)
        panel(ax, letter, x=-.20, y=1.07)
        ax.xaxis.set_major_locator(MaxNLocator(4))
        ax.yaxis.set_major_locator(MaxNLocator(4))
    return fig, axes.ravel()


def population():
    data = np.genfromtxt(HERE / "paired-loadings.csv", delimiter=",", names=True, encoding="utf8")
    x, y = data["NO"], data["CO"]
    diff = y-x
    f, (a,b,c,d,e,g) = grid()
    limits = (0, max(x.max(), y.max())*1.025)
    a.scatter(x,y,s=4,alpha=.32,c=IND,linewidths=0)
    a.set(xlim=limits,ylim=limits,xlabel="NO (mmol/g)",ylabel="CO (mmol/g)")
    top = a.inset_axes([0,1.01,1,.15],sharex=a)
    top.hist(x,bins=np.linspace(*limits,27),color=MAUVE)
    top.set_axis_off()
    right=a.inset_axes([1.01,0,.10,1],sharey=a)
    right.hist(y,bins=np.linspace(*limits,27),orientation="horizontal",color=MAUVE)
    right.set_axis_off()
    hexes=b.hexbin(x,y,gridsize=24,mincnt=1,bins="log",cmap=CMAP,linewidths=.15,edgecolors=IND)
    scale=b.inset_axes([.58,.16,.32,.045])
    f.colorbar(hexes,cax=scale,orientation="horizontal",ticks=[1,100])
    scale.tick_params(labelsize=8,length=1.6)
    b.set(xlabel="NO (mmol/g)",ylabel="CO (mmol/g)")
    for j, arr in enumerate([x,y]):
        pos=j+1
        c.boxplot(arr,positions=[pos],widths=.45,showfliers=False,patch_artist=True,
                  boxprops={"facecolor":[IND,MAUVE][j],"alpha":.5},medianprops={"color":"black"})
        c.scatter(np.full(len(arr[::25]),pos+.31),arr[::25],color=[IND,MAUVE][j],s=3,alpha=.6)
    c.set(xticks=[1,2],xticklabels=["NO","CO"],ylabel="Loading (mmol/g)")
    d.hist(diff,bins=40,color=TEAL)
    d.axvline(0,c=IND,lw=.8);d.set(xlabel="CO − NO (mmol/g)",ylabel="Preparations")
    for arr,color,label in ((x,IND,"NO"),(y,MAUVE,"CO")):
        e.step(np.sort(arr),np.arange(1,len(arr)+1)/len(arr),where="post",color=color,label=label)
    e.legend();e.set(xlabel="Loading (mmol/g)",ylabel="Cumulative fraction")
    chosen=np.linspace(0,len(x)-1,10,dtype=int)
    for j in chosen:
        g.plot([0,1],[x[j],y[j]],color=COLORS["periwinkle"],alpha=.65,marker="o",ms=2)
    g.set(xticks=[0,1],xticklabels=["NO","CO"],xlim=(-.3,1.3),ylabel="Loading (mmol/g)")
    save(f,OUTPUT / "population-methods",pdf=False)


def measurements():
    f,(a,b,c,d,e,g)=grid()
    humidity=[0,10,25,50]
    for series,color,label,marker in [([.556,.613,.865,1.205],IND,"Lys","o"),([.454,.757,.796,.872],TEAL,"TAPA","s")]:
        a.plot(humidity,series,color=color,marker=marker,label=label)
    a.legend();a.set(xlabel="Relative humidity (%)",ylabel="CO₂ (mmol/g)")
    pressure=np.linspace(0,1,101)
    for const,color in [(3.,IND),(15.,MAUVE)]:
        b.plot(pressure, const*pressure/(1+const*pressure),color=color,label=f"{const:g}")
    b.legend(title="K (bar⁻¹)");b.set(xlabel="Pressure (bar)",ylabel="Fraction occupied")
    angles=np.linspace(4,32,500)
    calc=sum(h*np.exp(-.5*((angles-q)/w)**2) for q,h,w in [(7.2,1,.43),(15.3,.38,.58),(24.4,.2,.75)])
    measurement=calc+np.random.default_rng(21).normal(0,.025,len(angles))
    c.plot(angles,measurement,lw=.45,color=TEAL);c.plot(angles,calc,lw=.85,color=IND)
    c.plot(angles,measurement-calc-.2,lw=.45,color=MAUVE)
    c.vlines([7.2,15.3,24.4],-.35,-.28,color=IND,linewidth=.7)
    c.set(xlabel="2θ (degrees)",ylabel="Intensity (a.u.)",yticks=[])
    shift=np.linspace(180,145,400)
    for j,(center,color) in enumerate([(164,MAUVE),(161,IND)]):
        spectrum=np.exp(-((shift-center)/.9)**2)+.42*np.exp(-((shift-157)/1.1)**2)
        d.plot(shift,spectrum+1.4*j,color=color)
    d.set(xlim=(180,145),yticks=[],xlabel="Chemical shift (ppm)",ylabel="Offset intensity")
    t=np.linspace(0,10,180);ct=1/(1+np.exp(-(t-4)*2))
    e.plot(t,ct,color=IND);e.fill_between(t,ct,1,color=GOLD,alpha=.55)
    e.set(xlabel="Time (min)",ylabel="Outlet / inlet")
    g.plot(t,cumulative_trapezoid(1-ct,t,initial=0),color=TEAL)
    g.set(xlabel="Time (min)",ylabel="Integral (min)")
    save(f,OUTPUT / "measurement-methods",pdf=False)


def chemistry():
    f,(a,b,c,d,e,g)=grid();rng=np.random.default_rng(19)
    for pos,mu in enumerate([.9,1.05,1.42],1):
        v=rng.normal(mu,.11,24)
        parts=a.violinplot(v,[pos],widths=.65,showextrema=False)
        parts["bodies"][0].set_facecolor([TEAL,MAUVE,IND][pos-1])
        a.scatter(pos+rng.uniform(-.11,.11,len(v)),v,s=4,color=IND)
    a.set(xticks=[1,2,3],xticklabels=["–OH",r"–CH$_3$","–CN"],ylabel="Response (a.u.)")
    vals=np.array([-.25,.13,.36])
    b.hlines([1,2,3],0,vals,colors=[IND,MAUVE,TEAL],lw=2)
    b.scatter(vals,[1,2,3],c=[IND,MAUVE,TEAL],s=22);b.axvline(0,c="gray",lw=.6)
    b.set(yticks=[1,2,3],yticklabels=["A","B","C"],xlabel="Paired change (a.u.)")
    X,Y=np.meshgrid(np.linspace(-1,1,70),np.linspace(-1,1,70))
    w=np.exp(-((X-.25)**2+(Y+.2)**2)/.13)
    mesh=c.contourf(X,Y,w,levels=np.linspace(0,1,6),cmap=CMAP)
    c.set(xlabel="x (nm)",ylabel="y (nm)",aspect="equal")
    cb=c.inset_axes([1.04,0,.045,1]);f.colorbar(mesh,cax=cb,ticks=[0,1])
    u=np.linspace(0,1,100);energy=4.5*np.sin(np.pi*u)**2-1.6*u
    d.plot(u,energy,color=IND);d.set(xlabel="Reaction coordinate",ylabel="ΔG (kJ/mol)")
    t=np.linspace(0,7,100)
    for k1,k2,col in [(1,3,IND),(3,1,TEAL)]:
        middle=k1/(k2-k1)*(np.exp(-k1*t)-np.exp(-k2*t))
        e.plot(t,middle,color=col,label=f"{k1:g}, {k2:g}")
        end=1-np.exp(-k1*t)-middle
        g.plot(t,end,color=col,ls="-" if k1==1 else "--")
    e.legend(title="k₁, k₂ (min⁻¹)");e.set(xlabel="Time (min)",ylabel="Intermediate fraction")
    g.set(xlabel="Time (min)",ylabel="Product fraction")
    save(f,OUTPUT/"chemical-methods",pdf=False)


def acquisition():
    f,(a,b,c,d,e,g)=grid();rng=np.random.default_rng(72);rounds=np.arange(9)
    for p,col,mark,policy in [(.42,IND,"o","P"),(.31,TEAL,"s","Q")]:
        gain=rng.uniform(0,p,(15,8))
        curve=1-np.exp(-np.column_stack([np.zeros(15),gain.cumsum(axis=1)]))
        for row in curve:a.plot(rounds,row,color=col,lw=.4,alpha=.22)
        med=np.median(curve,axis=0); q=np.quantile(curve,[.25,.75],axis=0)
        a.plot(rounds,med,color=col,marker=mark,markevery=2,ms=2,label=policy)
        b.fill_between(rounds*1.5,1-q[1],1-q[0],color=col,alpha=.22)
        b.plot(rounds*1.5,1-med,color=col)
    a.legend(loc="lower right",handlelength=.9)
    a.set(xticks=[0,2,4,6,8],xlabel="Acquisition round",ylabel="Best score");b.set(xlabel="Cost (core-h)",ylabel="Regret")
    points=rng.uniform(.05,.98,(21,2)); order=rng.permutation(len(points))
    def frontier(pop):
        return sorted([tuple(q) for q in pop if not any(np.all(r>=q) and np.any(r>q) for r in pop)])
    def area(front):
        last=0;total=0
        for x,y in front:total+=(x-last)*y;last=x
        return total
    c.scatter(*points.T,c=COLORS["lavender"],s=12)
    for k,col in [(6,TEAL),(21,IND)]:
        fr=frontier(points[order[:k]])
        xx,yy=zip(*fr);c.step([0,*xx,xx[-1]],[yy[0],*yy,0],where="pre",color=col)
    c.set(xlabel="Objective 1",ylabel="Objective 2",xlim=(0,1),ylim=(0,1))
    d.step(np.arange(1,22),[area(frontier(points[order[:k]])) for k in range(1,22)],where="post",color=IND)
    d.set(xlabel="Candidates queried",ylabel="Dominated area")
    target=np.array([.2,.4,.6,.8,.95]);errors=rng.normal(0,1.5,200)
    e.plot([0,1],[0,1],color="gray",ls="--")
    e.plot(target,[np.mean(abs(errors)<=norm.ppf((1+q)/2)) for q in target],marker="o",color=IND)
    e.set(xlabel="Nominal coverage",ylabel="Empirical coverage",xlim=(0,1),ylim=(0,1))
    scores=np.clip(rng.normal(.64,.12,14),0,1);alter=np.clip(scores+rng.normal(.02,.09,len(scores)),0,1)
    for i,j in zip(scores,alter):g.plot([0,1],[i,j],color=IND if j>i else MAUVE,lw=.7,marker="o",ms=2)
    g.set(xlim=(-.3,1.3),xticks=[0,1],xticklabels=["Tools","Full"],ylabel="Task score")
    save(f,OUTPUT/"evaluation-methods",pdf=False)


if __name__ == "__main__":
    for draw in (population,measurements,chemistry,acquisition): draw()
