"""Render observed residual images, measured ratios and the injection test."""
import argparse
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Arc
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
from scipy.ndimage import map_coordinates,maximum_filter
from measure import ROOT,META,IM,VISITS,BANDS,AST
from tests import read,reference

BG='#0a101e';FG='#eff5ff';GOLD='#ffce80';MUTED='#9caec9'
CYAN='#67dadd';RED='#ff9b87';GRID='#2b3850'
CM=LinearSegmentedColormap.from_list('stars',['#070d17','#101b32','#213a5c','#396895','#78a6c9','#c7dbe7','#ffffff'])
T=read('photometry')
P=read('centres').values

def fig():
    f=plt.figure(figsize=(9,9),dpi=120,facecolor=BG)
    return f
def label(f,x,y,s,size=14,color=FG,bold=False,align='left'):
    f.text(x,y,s,color=color,fontsize=size,ha=align,va='center',fontweight='bold' if bold else 'normal')
def canvas(f):
    f.canvas.draw()
    im=Image.fromarray(np.asarray(f.canvas.buffer_rgba())[:,:,:3].copy())
    plt.close(f)
    return im
def plate(k):
    visit=VISITS[k];d=AST.loc[visit]
    day=d.date[-2:]
    f=fig()
    label(f,.05,.945,'HUBBLE    /    WFPC2',12,CYAN,True)
    label(f,.95,.945,day+' MARCH 2008',13,GOLD,True,'right')
    label(f,.05,.873,'Weywot in two filters',30,FG,True)
    label(f,.05,.806,'The ring marks the moon. The central mask hides Quaoar’s glare.',13,MUTED)
    for j,band in enumerate(BANDS):
        ids=META.index[(META.visit==visit)&(META.band==band)]
        x=.05+.46*j
        col=[CYAN,RED][j]
        label(f,x,.746,band+'   /   '+['visible','far red'][j],15,col,True)
        ax=f.add_axes([x,.50-.216,.44,.44])
        ax.axis('off')
        y,u=np.mgrid[-.55:.55:401j,-.55:.55:401j]
        imgs=[]
        for i in ids:
            r=list(META.iloc[[i]].itertuples())[0]
            inv=np.linalg.inv([[r.xx,r.xy],[r.yx,r.yy]])
            dx=-u*inv[0,0]+y*inv[0,1]
            dy=-u*inv[1,0]+y*inv[1,1]
            z=(IM[i]-reference(r,P))/P[i,2]
            imgs.append(map_coordinates(z,[19+P[i,1]+dy,19+P[i,0]+dx],order=1))
        # Reject large positive single-exposure outliers in the display only.
        difference=np.abs(imgs[1]-imgs[0])
        outliers=maximum_filter(difference,size=27)>.0025
        z=np.where(outliers,np.min(imgs,axis=0),np.mean(imgs,axis=0))
        region=np.hypot(u+d.east,y-d.north)<.101
        assert not outliers[region].any()
        ax.imshow(z,cmap=CM,vmin=-.0002,vmax=.00080,origin='lower',extent=[-.55,.55,-.55,.55])
        ax.add_patch(Circle((0,0),.248,fc=BG,ec=GRID,lw=.9))
        ax.plot(0,0,marker='+',ms=11,mew=1,color=MUTED)
        ax.add_patch(Circle((-d.east,d.north),.101,fill=False,ec=GOLD,lw=1.25))
        if j==0:
            ax.plot([-.49,-.29],[-.47,-.47],c=FG,lw=2)
            ax.text(-.39,-.435,'0.2″',ha='center',fontsize=12,color=FG)
        if j==1:
            ax.text(.49,-.479,'E ←     N ↑',ha='right',fontsize=12,color=FG)
        ax.set_xlim(-.55,.55);ax.set_ylim(-.55,.55)
    label(f,.05,.237,'Moon brightness as a percentage of Quaoar’s',15,FG,True)
    ax=f.add_axes([.195,.112,.62,.10])
    ax.set_xlim(0,.83);ax.set_ylim(-.5,1.5);ax.axis('off')
    for j,(b,c) in enumerate(zip(BANDS,[CYAN,RED])):
        v=100*T.loc[(T.visit==visit)&(T.band==b),'ratio'].mean()
        ax.barh(1-j,.83,.38,color=GRID)
        ax.barh(1-j,v,.38,color=c)
        label(f,.05,.187-.05*j,b,13,c,True)
        label(f,.95,.187-.05*j,f'{v:.2f}%',15,c,True,'right')
    label(f,.05,.058,'Two exposures per view. Bright outliers suppressed for display. Same scale.',11.2,MUTED)
    return canvas(f)

def proof():
    f=fig()
    label(f,.06,.94,'QUAOAR  +  WEYWOT     /     COLOUR TEST',12,CYAN,True)
    label(f,.06,.864,'Is the moon less red?',30,FG,True)
    label(f,.06,.793,'Weywot was relatively brighter in F606W in all six pairs.',15,FG)
    ax=f.add_axes([.14,.508,.80,.233],facecolor=BG)
    t=T.ratio.values.reshape(6,2)*100
    for j in range(6):
        ax.plot([j,j],t[j],color=MUTED,lw=1.4,zorder=1)
        ax.scatter([j,j],t[j],color=[CYAN,RED],s=92,edgecolors=BG,zorder=3)
    ax.set_xlim(-.65,5.65);ax.set_ylim(.27,.86)
    ax.set_yticks([.3,.5,.7],['0.3%','0.5%','0.7%'])
    ax.set_xticks([.5,2.5,4.5],['10 March','15 March','20 March'])
    for x in [1.5,3.5]:ax.axvline(x,color=GRID)
    label(f,.06,.423,'Moon / Quaoar',12.5,MUTED)
    label(f,.60,.423,'●   F606W',12.5,CYAN,True)
    label(f,.80,.423,'●   F814W',12.5,RED,True)
    label(f,.06,.348,'Could glare mimic this difference?',18,FG,True)
    p=f.add_axes([.14,.139,.80,.166],facecolor=BG)
    z=read('controls').query('test=="neutral"')
    c=read('variants').color.iloc[0]
    p.scatter(z.angle,z.color,s=24,color=CYAN)
    p.axhline(0,color=MUTED,lw=.8,alpha=.8)
    p.axhline(c,color=GOLD,ls='--',lw=1.3)
    p.text(63,c-.033,'Weywot   −0.32 mag',color=GOLD,va='top',fontsize=12)
    p.set_xlim(55,305);p.set_ylim(-.52,.25)
    p.set_xticks([60,120,180,240,300],['60°','120°','180°','240°','300°'])
    p.set_yticks([-.4,-.2,0,.2])
    for a in [ax,p]:
        a.tick_params(axis='both',colors=MUTED,labelsize=11,width=0)
        a.spines[:].set_visible(False)
        a.set_axisbelow(True);a.grid(axis='y',color=GRID,lw=.6)
    label(f,.06,.069,'Recovered colour difference (mag) by rotation angle of a neutral test moon.',11.5,MUTED)
    label(f,.06,.035,'One of 49 overlapping placements produced a larger shift toward blue.',11.5,FG)
    return canvas(f)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=type(ROOT),default=ROOT.parents[1]/'assets'/ROOT.name)
    out=ap.parse_args().out
    out.mkdir(parents=True,exist_ok=True)
    for name,frames in [('weywot',[plate(k) for k in range(3)]),('controls',[proof()])]:
        path=out/(name+'.webp')
        for quality in [91,88,85,81,77,72,66,60]:
            frames[0].save(path,save_all=True,append_images=frames[1:],duration=2300,loop=0,quality=quality,method=6)
            if path.stat().st_size<148800:break
        assert path.stat().st_size<148800
        print(name,quality,path.stat().st_size)
