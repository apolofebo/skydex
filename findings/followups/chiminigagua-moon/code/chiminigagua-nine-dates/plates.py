"""Show measured, primary-subtracted Hubble images and forecasted relative positions."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
from scipy.ndimage import map_coordinates
from matplotlib import pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle,Arc
from PIL import Image
from inject import joined
from fit import ROOT,PSF,K,calc,matrix
from dynamics import frame,unit,FR,xyz,EPOCH,MAS,AU
from evaluate import vectors,table
INK='#07101e'
DARK='#0c1c31'
DIM='#a9bcd1'
WHITE='#edf6ff'
GOLD='#ffbc68'
TEAL='#47e5ce'
LILAC='#b69bfb'
GRID='#273d56'
CM=LinearSegmentedColormap.from_list('moonlight',
  ['#06101e','#08213a','#142747','#243675','#544897','#ae6481','#f79462','#ffdf9c','#fffbe4'])
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':WHITE,
 'xtick.color':DIM,'ytick.color':DIM,'axes.facecolor':INK,'axes.edgecolor':GRID,
 'figure.facecolor':INK,'axes.spines.top':False,'axes.spines.right':False,
 'axes.labelcolor':DIM,'xtick.labelsize':11,'ytick.labelsize':11})
def label(f,x,y,s,sz=12,col=WHITE,bold=False,align='left'):
    f.text(x,y,s,va='center',ha=align,fontsize=sz,color=col,weight='bold' if bold else 'normal')
def finish(f):
    f.canvas.draw()
    img=Image.fromarray(np.asarray(f.canvas.buffer_rgba())[:,:,:3].copy())
    plt.close(f)
    return img
def residual(r,data):
    z=data[r.Index].copy()
    z[K]-=calc([r.x,r.y,r.flux,r.bg],PSF[r.template,r.focus2])
    # Approximate projection using local WCS, with east to the left.
    t=np.linspace(-215,215,220)
    N,E=np.meshgrid(t,-t,indexing='ij')
    u,v=(np.linalg.inv(matrix(r))@np.stack([E.ravel(),N.ravel()])).reshape(2,*E.shape)
    return map_coordinates(z/r.flux,[8+r.y+v,8+r.x+u],order=1)
def plot_frame(data,g,tab,name,date,step):
    f=plt.figure(figsize=(8,8),dpi=111)
    label(f,.055,.948,'HUBBLE    /    CHIMINIGAGUA',12.8,TEAL,True)
    label(f,.945,.948,f'0{step}   /   03',12.5,GOLD,True,'right')
    label(f,.055,.875,'Following the moon through the glare',20,WHITE,True)
    label(f,.055,.806,date,14,GOLD,True)
    label(f,.945,.806,'North ↑     East ←',11.4,DIM,False,'right')
    selected=g[(g.visit==name)&g.keep]
    groups=[(band,selected[selected.filt==band]) for band in ['F606W','F814W']]
    if name=='ifoo05':
        groups=[('F350LP   ·   First four',selected.iloc[:4]),('F350LP   ·   Fifth',selected.iloc[4:])]
    for i,(band,s) in enumerate(groups):
        # Use the median position of the joint visit as a common marker.
        a=f.add_axes([.055+.46*i,.345,.428,.428])
        img=np.median(np.stack([residual(r,data) for r in s.itertuples()]),axis=0)
        a.imshow(img,origin='lower',extent=[-215,215,-215,215],vmin=-.0019,vmax=.0108,
                 interpolation='nearest',cmap=CM)
        a.axis('off')
        a.add_patch(Circle((0,0),42,facecolor=INK,edgecolor='#456484',lw=1.1))
        a.plot(0,0,'+',color='#627990',ms=7)
        if name=='idsj51' and band=='F606W':
            a.text(192,19,'Other residual',ha='right',fontsize=9.6,color=WHITE)
        tx=tab.loc[name]
        for angle in [0,90,180,270]:
            a.add_patch(Arc((-tx.E,tx.N),113,113,angle=angle,theta1=20,theta2=70,color=GOLD,lw=2))
        a.text(-197,187,band,color=WHITE,weight='bold',fontsize=11,va='center')
        a.plot([-193,-93],[-187,-187],color=WHITE,lw=1.8)
        a.text(-193,-171,'0.1″',color=WHITE,fontsize=9)
    label(f,.055,.302,'Gold marks the measured moon. The dark centre hides the primary.',11.2,DIM)
    label(f,.055,.236,'Moon’s offset from the primary',13,WHITE,True)
    label(f,.945,.236,'milliarcseconds',10.8,DIM,False,'right')
    b=f.add_axes([.108,.078,.785,.108])
    b.set(xlim=(-200,200),ylim=(-.45,.45),yticks=[])
    b.set_xticks([-150,-100,-50,0,50,100,150],['150','100','50','0','50','100','150'])
    b.spines.left.set_visible(False)
    b.spines.bottom.set_visible(False)
    b.tick_params(axis='x',length=0,pad=0)
    b.hlines(0,-181,181,color=GRID,lw=2)
    for tick in range(-150,151,50):
        b.vlines(tick,-.055,.055,color=DIM,lw=1.)
    b.scatter(0,0,color=WHITE,s=115,zorder=4)
    for key,o in tab.iterrows():
        xx=-np.hypot(o.E,o.N)*np.sign(o.E)
        if key==name:
            b.scatter(xx,0,s=135,color=GOLD,zorder=6)
            b.text(xx,.24,f'{round(abs(xx))}',fontsize=12,color=GOLD,ha='center',weight='bold')
        else:
            b.scatter(xx,0,s=42,color=TEAL,zorder=3)
    label(f,.055,.13,'E',12.5,DIM,True)
    label(f,.945,.13,'W',12.5,DIM,True,'right')
    label(f,.5,.027,'White marks the primary. Teal dots show the other eight visits.',10.8,DIM,False,'center')
    return finish(f)
def future():
    e=table('ephemeris')
    t=pd.to_datetime(e.mjd.values,unit='D',origin='1858-11-17',utc=True)
    draw=e[(t>='2027-02-01')&(t<='2027-02-14')]
    day=1+draw.mjd.values-draw.mjd.iloc[0]
    v=draw[['x','y','z']].values
    d=np.linalg.norm(v,axis=1)
    dt=draw.mjd.values-d*.00577551833-EPOCH
    rot=(frame(v)[:,:2]@FR[0].T)*MAS/(AU*d[:,None,None])
    def locus(w):
        return np.einsum('ijk,ik->ij',rot,xyz(w,dt))
    positions=np.stack([locus(w) for w in vectors(table('circular').iloc[:4])])
    f=plt.figure(figsize=(8,8),dpi=114)
    label(f,.055,.946,'CHIMINIGAGUA    /    ORBIT TEST',12.5,TEAL,True)
    label(f,.945,.946,'FORECAST',12,GOLD,True,'right')
    label(f,.055,.874,'One observation could tell the orbits apart',18.5,WHITE,True)
    label(f,.055,.806,'7 February 2027   ·   00:00 UTC   ·   View from Earth',13,DIM)
    a=f.add_axes([.055,.411,.425,.352])
    a.set_aspect('equal')
    a.set(xlim=(-61,197),ylim=(-58,200))
    a.set_facecolor(DARK)
    for edge in a.spines.values():
        edge.set_visible(False)
    a.set_xticks([]);a.set_yticks([])
    for r in [55,110,165]:
        a.add_patch(Circle((0,0),r,facecolor='none',edgecolor=GRID,lw=1))
    a.hlines(0,-59,196,color=GRID);a.vlines(0,-55,200,color=GRID)
    a.scatter(0,0,s=155,color=WHITE)
    a.text(0,-27,'Primary',color=DIM,ha='center',fontsize=10.7)
    a.text(-45,177,'N ↑   E ←',color=DIM,fontsize=10.7)
    ix=np.argmin(abs(day-7))
    for j,color in [(0,TEAL),(2,GOLD)]:
        p=positions[j:j+2,ix].mean(0)
        a.scatter(-p[0],p[1],s=86,color=color,zorder=4)
        a.text(-p[0],p[1]+20,'A' if j==0 else 'B',ha='center',fontsize=12.4,color=color,weight='bold')
    for j,(nm,val,col) in enumerate([('A     15.01 days','171 mas',TEAL),('B     14.93 days','107–109 mas',GOLD)]):
        y=.719-j*.159
        label(f,.51,y,nm,13,col,True)
        label(f,.51,y-.061,val,20,WHITE,True)
    label(f,.51,.433,'Predictions differ by 63 mas',12.4,DIM)
    b=f.add_axes([.154,.151,.777,.20])
    b.set(xlim=(1,14),ylim=(0,195),yticks=[0,50,100,150],xticks=[1,3,5,7,9,11,13])
    b.set_ylabel('Separation (mas)',fontsize=11)
    b.set_xlabel('February 2027  ·  UTC',fontsize=11)
    b.grid(color=GRID,lw=.7)
    b.axvline(7,color=WHITE,lw=1,ls='--')
    dist=np.linalg.norm(positions,axis=2)
    for i,col in [(0,TEAL),(2,GOLD)]:
        span=dist[i:i+2]
        b.plot(day,span.mean(0),lw=2.3,color=col)
        b.fill_between(day,span.min(0),span.max(0),color=col,alpha=.4)
        b.scatter([7],[span[:,ix].mean()],color=col,s=42,zorder=5)
    label(f,.5,.029,'Two tilts per period. Dots show predicted positions, enlarged for clarity.',10.7,DIM,False,'center')
    return finish(f)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--out',type=Path,default=ROOT.parents[1]/'assets'/ROOT.name)
    out=p.parse_args().out
    out.mkdir(parents=True,exist_ok=True)
    tab=table('visits').query('n20>=16').set_index('visit')
    data=np.loadtxt(ROOT/'detector.csv',delimiter=',').reshape(-1,17,17)
    g=joined()
    frames=[]
    for i,(name,date) in enumerate([('idsj04','8 July 2018'),('idsj51','11 July 2018'),('ifoo05','7 January 2026')]):
        frames.append(plot_frame(data,g,tab,name,date,i+1))
    for q in [89,82,75,68,60]:
        path=out/'moon.webp'
        frames[0].save(path,save_all=True,append_images=frames[1:],duration=2300,loop=0,method=6,quality=q)
        if path.stat().st_size<148000:break
    future().save(out/'forecast.webp',quality=90,method=6)
