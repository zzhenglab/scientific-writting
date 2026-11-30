"""Original numerical examples for inference, normalized matrices, grouping and model checks."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from matplotlib.colors import LinearSegmentedColormap
from gallery_plots import grid, IND, TEAL, MAUVE, GOLD, OUTPUT
from figure_style import save

rng=np.random.default_rng(2026)
fig,(a,b,c,d,e,f)=grid()
P=np.geomspace(.012,1.,12)
def langmuir(p,s,k):
    return s*k*p/(1+k*p)
curves=langmuir(P,1.4,3.2)+rng.normal(0,.045,(12,12))
def fit(samples):
    guess,_=curve_fit(langmuir,P,samples.mean(axis=0),p0=(1,2),bounds=(0,np.inf))
    return langmuir(P,*guess)
pred=np.array([fit(curves[rng.integers(0,12,12)]) for _ in range(500)])
lo,hi=np.quantile(pred,[.025,.975],axis=0)
a.fill_between(P,lo,hi,color=TEAL,alpha=.45)
a.plot(P,fit(curves),color=IND);a.scatter(P,curves.mean(axis=0),s=8,c=IND)
a.set(xlabel="Pressure (bar)",ylabel="Loading (mmol/g)")
mat=np.array([[.12,.25,.35,.60],[.26,np.nan,.54,.60],[.20,.29,.62,.78]])
cmap=LinearSegmentedColormap.from_list("occupancy",["white",TEAL,IND]).with_extremes(bad="#D6D7DA")
mesh=b.imshow(mat,cmap=cmap,vmin=0,vmax=1,aspect="auto",interpolation="none")
b.set(xticks=range(4),xticklabels=list("1234"),yticks=range(3),yticklabels=list("ABC"),xlabel="Condition",ylabel="Site")
bar=b.inset_axes([1.04,0,.055,1]);fig.colorbar(mesh,cax=bar,ticks=[0,1])
mix=np.array([[4,3,2],[6,2,2],[3,7,1]])
start=np.zeros(3)
for j,col in enumerate([IND,MAUVE,TEAL]):
    frac=mix[:,j]/mix.sum(axis=1)
    c.barh(range(3),frac,left=start,color=col,label=str(j+1));start+=frac
c.set(yticks=range(3),yticklabels=list("ABC"),xlabel="Composition fraction",ylabel="Preparation")
v=rng.normal(0,1,120);v[:40]+=1.2
d.hist(v,bins=14,color=TEAL,ec="white",lw=.45)
d.axvline(0,color=IND,ls="--");d.set(xlabel="Standardized residual",ylabel="Cases")
positions=np.arange(3)
for shift,mu,col,m in [(-.15,0,IND,"o"),(.15,.23,TEAL,"s")]:
    sample=rng.normal(mu+np.array([.75,1.1,1.0]),.15,(15,3))
    y=sample.mean(axis=0);spread=sample.std(axis=0,ddof=1)
    e.bar(positions+shift,y,width=.26,yerr=spread,color=col,alpha=.75,error_kw={"lw":.6})
e.set(xticks=positions,xticklabels=list("ABC"),xlabel="Preparation",ylabel="Response (a.u.)")
for j,col in enumerate([TEAL,MAUVE]):
    v=rng.multivariate_normal([j*1.5,j*.8],[[.27,.09],[.09,.33]],75)
    f.scatter(*v.T,s=5,color=col,alpha=.7,marker=["o","^"][j],linewidths=0)
f.set(xlabel="Descriptor 1",ylabel="Descriptor 2")
save(fig,OUTPUT/"statistical-methods",pdf=False)
