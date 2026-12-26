"""Render measured sky coordinates and brightness pairs, with no generated sky imagery."""
from audit import HERE,read,sexagesimal
import numpy as np
from PIL import Image
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

assets=HERE.parents[1]/"assets"/HERE.name
assets.mkdir(exist_ok=True,parents=True)
bg,fg,muted,grid="#0b1320","#f2f6f9","#b9cadd","#23354b"
cyan,orange="#49dfde","#ffb05c"
mpl.rcParams.update({"figure.facecolor":bg,"axes.facecolor":bg,"text.color":fg,
    "axes.labelcolor":muted,"xtick.color":muted,"ytick.color":muted,
    "axes.edgecolor":grid,"font.size":12,"font.family":"DejaVu Sans"})

def plot():
    return plt.figure(figsize=(6.4,6.4),dpi=120)

def text(fig,x,y,t,size,c=fg,weight="normal",align="left"):
    fig.text(x,y,t,fontsize=size,color=c,fontweight=weight,ha=align,va="center")

def axes(fig,rect):
    ax=fig.add_axes(rect)
    ax.set_axisbelow(True)
    ax.grid(color=grid,linewidth=.8)
    ax.spines[["top","right"]].set_visible(False)
    ax.tick_params(length=0,pad=7)
    return ax

def render(fig,size):
    fig.canvas.draw()
    im=Image.fromarray(np.asarray(fig.canvas.buffer_rgba()).copy()).convert("RGB")
    plt.close(fig)
    return im.resize((size,size),Image.Resampling.LANCZOS)

records={tuple(r[3:6]):r for r in read("RL.csv")}
jh=[r for r in read("JH.csv") if r[1]=="JH001F5" and r[7]=="r"]
rl=[records[tuple(r[3:6])] for r in jh]
assert len(jh)==4 and all(r[1]=="RL025Z5" for r in rl)
day=np.array([float(r[3][8:]) for r in jh])
ra=np.array([float(sexagesimal(r[4]))/240 for r in jh])
dec=np.array([float(sexagesimal(r[5]))/3600 for r in jh])
jmag=np.array([float(r[6]) for r in jh])
rmag=np.array([float(r[6]) for r in rl])

def blink(i):
    fig=plot()
    text(fig,.067,.945,"RUBIN    /    X05     •     JULY 2025",11,cyan,"bold")
    text(fig,.93,.945,"JUL %d" % day[i],12,orange,"bold","right")
    text(fig,.067,.878,"One track, two light curves",19,fg,"bold")
    ax=axes(fig,[.164,.597,.768,.205])
    ax.set_xlim(288.2,286.0)
    ax.set_ylim(-28.12,-27.69)
    ax.set_yticks([-28.0,-27.8])
    ax.set_xticks([288,287.5,287,286.5,286])
    ax.set_xlabel("Right ascension (°)",labelpad=4)
    ax.set_ylabel("Dec (°)",labelpad=2)
    ax.plot(ra,dec,color=muted,lw=1.45,alpha=.7)
    ax.scatter(ra,dec,marker="o",s=102,color="none",edgecolor=cyan,lw=2)
    ax.scatter(ra,dec,marker="o",s=26,color=orange)
    ax.scatter([ra[i]],[dec[i]],s=390,facecolors="none",edgecolors=fg,linewidths=1.4)
    text(fig,.164,.418,"●  JH001F5",13,cyan,"bold")
    text(fig,.497,.418,"●  RL025Z5",13,orange,"bold")
    ax=axes(fig,[.164,.156,.768,.212])
    ax.set_xlim(13.5,22.65)
    ax.set_xticks([14,16,18,20,22])
    ax.set_ylim(23.85,22.26)
    ax.set_yticks([22.5,23,23.5])
    ax.set_ylabel("r (mag)",labelpad=3)
    ax.set_xlabel("Day in July 2025 (UTC)",labelpad=4)
    ax.axvline(day[i],color=fg,alpha=.65,lw=1.3,ls="--")
    for m,c in [(jmag,cyan),(rmag,orange)]:
        ax.plot(day,m,marker="o",color=c,ms=6,lw=2)
        ax.scatter([day[i]],[m[i]],s=110,edgecolors=fg,linewidth=1.5,color=c,zorder=5)
    text(fig,.53,.035,"Same positions and times in both reports",11,muted,align="center")
    return render(fig,512)

frames=[blink(i) for i in [3,0,1,2]]
frames[0].save(assets/"track.webp",save_all=True,append_images=frames[1:],
               duration=[2100,1100,1100,1100],loop=0,quality=90,method=6)
data=np.array([[int(z[4]),int(z[5])] for z in read("ranges.csv")])/100
fig=plot()
text(fig,.065,.95,"255  MATCHED  ID–FILTER  GROUPS",11,cyan,"bold")
text(fig,.065,.883,"How much did the range change?",17.5,fg,"bold")
text(fig,.065,.82,"97 groups differ by at least 0.10 mag",13,muted)
ax=axes(fig,[.142,.193,.786,.564])
x,y=data.T
hi=(y-x>=.09999)
lo=(x-y>=.09999)
lim=np.ceil(max(x.max(),y.max())*5)/5+.05
t=np.linspace(0,lim,300)
ax.fill_between(t,t-.10,t+.10,color=muted,alpha=.085)
ax.plot(t,t,color=muted,lw=1,ls="--")
for sel,c in [(~(hi|lo),"#91a1b9"),(hi,orange),(lo,cyan)]:
    ax.scatter(x[sel],y[sel],s=22,alpha=.83,c=c,linewidths=0)
ax.scatter([.76],[1.20],edgecolor=fg,facecolor="none",s=135,lw=1.5)
ax.annotate("JH001F5  •  r",xy=(.76,1.20),xytext=(.38,1.53),
            arrowprops={"arrowstyle":"-","color":fg},ha="center",fontsize=11)
ax.set(xlim=(0,lim),ylim=(0,lim),xlabel="JH brightness range (mag)",ylabel="RL brightness range (mag)")
text(fig,.135,.055,"●  71 larger in RL",12,orange,"bold")
text(fig,.554,.055,"●  26 larger in JH",12,cyan,"bold")
render(fig,768).save(assets/"ranges.webp",quality=91,method=6)
