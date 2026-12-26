"""Draw dither images and the shifted-wavelength comparison from saved measurements."""
import numpy as np,pandas as pd
import matplotlib.pyplot as plt
import matplotlib.colors as mc
from matplotlib.patches import Circle
from PIL import Image
from spectrum import ROOT,evaluate
OUT=ROOT.parents[1]/'assets'/ROOT.name
OUT.mkdir(parents=True,exist_ok=True)
dark='#061321'
fg='#f4f8fc'
dim='#abbed1'
grid='#304152'
mint='#59e1ce'
sun='#ffc574'
purple='#b8a0ff'
red='#ff917c'
cmap=mc.LinearSegmentedColormap.from_list('rate',['#79aafb','#174973','#0a1828','#481e3f','#b63556','#f47c54','#ffbe69','#fff4bf'])
stretch=mc.TwoSlopeNorm(vmin=-.38,vcenter=0,vmax=.92)
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':fg,'axes.edgecolor':grid,'axes.labelcolor':dim,'xtick.color':dim,'ytick.color':dim,'axes.facecolor':dark,'figure.facecolor':dark,'axes.spines.top':False,'axes.spines.right':False})
def label(x,y,s,size=14,color=fg,bold=False,**kw):
    plt.gcf().text(x,y,s,fontsize=size,color=color,weight='bold' if bold else 'normal',va='center',**kw)
def image():
    f=plt.gcf()
    f.canvas.draw()
    out=Image.fromarray(np.asarray(f.canvas.buffer_rgba())[:,:,:3].copy())
    plt.close(f)
    return out
def frame(t,k):
    f=plt.figure(figsize=(8,8),dpi=106)
    g=t[t.dith==k]
    r=g.iloc[0]
    label(.055,.95,'WEBB   /   NIRSpec     •     10 JUN 2026',13,mint,True)
    label(.945,.95,f'POINTING   {k} / 4',13,sun,True,ha='right')
    label(.055,.883,'The bright patch stays in place',23,fg,True)
    label(.055,.827,'The telescope steps between exposures. Follow the circles.',13,dim)
    for i,(key,header) in enumerate([('Q','Pipeline image'),('addback','Shared sky added back')]):
        left=.05+.466*i
        label(left,.762,header,14,fg,True)
        a=f.add_axes([left,.315,.43,.43])
        mat=g.pivot(index='y',columns='x',values=key).values
        m=a.imshow(mat,cmap=cmap,norm=stretch,origin='lower',interpolation='bilinear',extent=[13.5,30.5,8.5,25.5])
        a.axis('off')
        a.add_patch(Circle((r.cx,r.cy),1.6,fill=False,ec=mint,lw=1.75))
        a.add_patch(Circle((r.mx,r.my),1.15,fill=False,ec=sun,lw=1.65,ls='--'))
        a.plot([14.35,16.35],[9.35,9.35],color=fg,lw=2)
        a.text(14.35,9.9,'0.2″',color=fg,fontsize=11)
        a.text(29.9,24.2,'N ↑',ha='right',color=fg,fontsize=11)
    c=f.add_axes([.052,.245,.41,.022])
    cb=plt.colorbar(m,cax=c,orientation='horizontal',ticks=[-.3,0,.4,.8])
    cb.ax.tick_params(labelsize=10)
    label(.515,.253,'3.313 µm excess     µJy / pixel',12,dim)
    label(.055,.144,'○  Makemake',14,mint,True)
    label(.495,.144,'◌  Predicted moon',14,sun,True)
    label(.055,.065,'Same image grid and scale. The right panel tests the sky subtraction.',12,dim)
    return image()
def plot():
    s,m=evaluate(pd.read_csv(ROOT/'bright.csv'))
    f=plt.figure(figsize=(8,8),dpi=112)
    label(.06,.95,'MAKEMAKE   /   WEBB NRS1',13,mint,True)
    label(.06,.88,'The central methane peak survives',21,fg,True)
    label(.06,.819,'A detector test using the other pointings as background',13,dim)
    a=f.add_axes([.115,.51,.83,.255])
    a.set(xlim=(-60,60),ylim=(-29,49))
    a.set_yticks([-20,0,20,40])
    a.grid(axis='y',lw=.8,color=grid)
    a.axvspan(-1,1,color=sun,alpha=.2)
    a.plot(m.offset_nm,m['median']*100,lw=1.8,color=mint)
    a.set_xlabel('Wavelength offset from 3.31283 µm (nm)',fontsize=12)
    a.set_ylabel('Median excess (%)',fontsize=12)
    a.scatter([0],[s.contrast.median()*100],s=46,color=sun,zorder=4)
    a.annotate('35.8% at methane',xy=(.65,36),xytext=(8,35),color=sun,weight='bold',fontsize=12)
    a.tick_params(labelsize=10)
    label(.06,.382,'All 13 usable exposures have positive excess',16,fg,True)
    b=f.add_axes([.115,.137,.83,.193])
    for j,(visit,tag) in enumerate([(2,'Feb 3'),(3,'Feb 4'),(1,'Feb 6'),(13,'Jun 10')]):
        g=s[s.visit==visit]
        x=j+(g.dith-(len(g)+1)/2)*.165
        b.scatter(x,100*g.contrast,s=54,color=mint,zorder=3)
        for xx,yy in zip(x,g.contrast):
            if not np.isfinite(yy):b.text(xx,-6,'×',ha='center',va='center',color=dim,weight='bold',fontsize=13)
    b.set_xticks(range(4),['Feb 3','Feb 4','Feb 6','Jun 10'])
    b.set(xlim=(-.53,3.53),ylim=(-11,72),ylabel='Excess (%)')
    b.yaxis.label.set_size(12)
    b.grid(axis='y',lw=.8,color=grid)
    b.tick_params(labelsize=11)
    b.axhline(100*pd.read_csv(ROOT/'sun_rows.csv').Q.max(),color=sun,lw=2)
    label(.064,.05,'—   Solar atlas maximum 0.99%',12,sun,True)
    label(.57,.05,'×   Missing line samples',12,dim,True)
    return image()
if __name__=='__main__':
    t=pd.read_csv(ROOT/'maps.csv')
    frames=[frame(t,j) for j in range(1,5)]
    for quality in [90,83,74,65,54]:
        p=OUT/'steps.webp'
        frames[0].save(p,save_all=True,append_images=frames[1:],duration=1600,loop=0,quality=quality,method=6)
        if p.stat().st_size<148000:break
    plot().save(OUT/'detector.webp',quality=90,method=6)
