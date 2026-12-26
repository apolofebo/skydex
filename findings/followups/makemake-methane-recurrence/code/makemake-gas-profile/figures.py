"""Plot measured Webb stamps and encircled signal. Use --out to override the asset path."""
from pathlib import Path
import argparse
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mc
from matplotlib.patches import Circle
from PIL import Image
from scipy.ndimage import map_coordinates
from replay import ALL,ROOT,read,measurements,stack,LABELS,IDEAL

dark='#071320'
fg='#f5f9ff'
dim='#acbfd1'
grid='#344557'
mint='#64e3cf'
gold='#ffbf71'
sky='#8ca8f5'
lav='#c1a7ec'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':fg,'axes.edgecolor':grid,
    'axes.labelcolor':dim,'xtick.color':dim,'ytick.color':dim,'axes.facecolor':dark,
    'figure.facecolor':dark,'axes.spines.top':False,'axes.spines.right':False})
cmap=mc.LinearSegmentedColormap.from_list('excess',['#55acc7','#163854','#080f1a',
    '#471d45','#99275a','#ed5345','#fe9d47','#ffdc82','#ffffd4'])
stretch=mc.TwoSlopeNorm(vmin=-.11,vcenter=.065,vmax=.52)
def label(x,y,s,size=14,color=fg,bold=False,**kw):
    plt.gcf().text(x,y,s,fontsize=size,color=color,weight='bold' if bold else 'normal',va='center',**kw)
def image():
    f=plt.gcf()
    f.canvas.draw()
    out=Image.fromarray(np.asarray(f.canvas.buffer_rgba())[:,:,:3].copy())
    plt.close(f)
    return out
def grid_image(group,column):
    # Place measured pixel values and the corresponding wind prediction on
    # the same north-up grid. All tabulated measurements use native pixels.
    x,y=group.x.values,group.y.values
    v=group.pivot(index='y',columns='x',values=column).values
    step=11/230
    gy,gx=np.mgrid[:230,:230]*step-5.5+.5*step
    return map_coordinates(v,[gy-y.min(),gx-x.min()],order=1,mode='nearest')
def comparison(p,stamps,visits):
    data,wind=[],[]
    for visit in visits:
        u=[]
        for (v,j),gr in stamps[stamps.visit==visit].groupby(['visit','dither']):
            scale=p[(p.visit==v)&(p.dither==j)&(p.kind=='wind')].r400.item()
            u.append([grid_image(gr,'signal'),scale*grid_image(gr,'wind')])
        obs,model=np.mean(u,axis=0)
        data.append(obs)
        wind.append(model)
    vals=measurements(p,visits)
    model_scale=vals.loc['primary','r400']/vals.loc['wind','r400']
    return np.mean(data,axis=0),np.mean(wind,axis=0)*model_scale,vals
def frame(p,stamps,visits,tag):
    f=plt.figure(figsize=(8,8),dpi=105)
    data,model,tab=comparison(p,stamps,visits)
    label(.05,.951,'WEBB   /   NIRSpec      •      3.313 µm',13,mint,True)
    label(.95,.951,tag.upper(),13,gold,True,ha='right')
    label(.05,.873,'How close is the light to Makemake?',21,fg,True)
    label(.05,.812,'Both panels contain the same excess inside the dashed circle.',12.8,dim)
    for j,(title,mat,key,col) in enumerate([('Webb data',data,'primary',mint),('Steady outflow model',model,'wind',gold)]):
        left=.05+j*.465
        label(left,.742,title,14,col,True)
        a=f.add_axes([left,.287,.43,.43])
        m=a.imshow(mat,cmap=cmap,norm=stretch,origin='lower',interpolation='nearest',extent=[-.55,.55,-.55,.55])
        a.axis('off')
        a.add_patch(Circle((0,0),.4,fill=False,ec=fg,lw=1.25,ls=(0,(5,4)),alpha=.88))
        a.add_patch(Circle((0,0),.15,fill=False,ec=fg,lw=1.55))
        a.plot([-.49,-.29],[-.489,-.489],lw=2,color=fg)
        a.text(-.49,-.453,'0.2″',fontsize=10)
        a.text(.48,.445,'N ↑',ha='right',fontsize=11)
        label(left,.231,f"{tab.loc[key,'fraction']*100:.0f}%",22,col,True)
        label(left+.132,.231,'inside 0.15″',13,fg)
    c=f.add_axes([.052,.149,.42,.02])
    cb=plt.colorbar(m,cax=c,orientation='horizontal',ticks=[-.1,0,.1,.3,.5])
    cb.ax.tick_params(labelsize=10)
    label(.52,.157,'Excess   /   µJy per 0.1″ pixel',12,dim)
    label(.05,.052,'The percentages compare the inner circle with the 0.40″ aperture.',12,dim)
    return image()
def chart(p):
    f=plt.figure(figsize=(8,8),dpi=115)
    label(.055,.95,'MAKEMAKE   /   WEBB 2026     •     15 POINTINGS',13,mint,True)
    label(.055,.875,'The methane feature is concentrated',20.5,fg,True)
    label(.055,.815,'Share of the 0.40″ signal inside smaller apertures',13,dim)
    a=f.add_axes([.144,.493,.77,.274])
    tab=stack(p,ALL,'kind')
    keys=[k for k in tab if k.startswith('r') and k[1:].isdigit() and int(k[1:])<=400]
    x=np.array([float(k[1:])/1000 for k in keys])
    a.grid(axis='y',color=grid,lw=.7)
    a.axvline(.15,color=dim,lw=1,ls=':')
    a.set(xlim=(.093,.409),ylim=(8,104),xticks=[.1,.15,.2,.25,.3,.35,.4],yticks=[20,40,60,80,100])
    a.set_xlabel('Aperture radius (arcsec)',fontsize=12)
    a.set_ylabel('Enclosed share (%)',fontsize=12)
    for key,col,symbol in [('continuum',lav,'--'),('wind',gold,'-'),('primary',mint,'-')]:
        vals=tab.loc[key,keys].values/tab.loc[key,'r400']*100
        a.plot(x,vals,symbol,lw=2.4,color=col)
        if key!='continuum':
            a.scatter(.15,vals[2],s=47,color=col,zorder=4)
    a.text(.154,55,'60%',color=mint,weight='bold',fontsize=12)
    a.text(.152,21,'33%',color=gold,weight='bold',fontsize=12)
    label(.075,.38,'━   Methane',12,mint,True)
    label(.34,.38,'━   Outflow model',12,gold,True)
    label(.681,.38,'╌   Continuum',12,lav,True)
    label(.055,.302,'Inside 0.15″ on each date',15,fg,True)
    b=f.add_axes([.145,.123,.76,.135])
    b.set(xlim=(-.6,3.6),ylim=(26,86),yticks=[30,50,70])
    b.set_ylabel('Share (%)',fontsize=12)
    b.set_xticks(range(4),[LABELS[k] for k in ALL])
    b.axhline(100*IDEAL,color=dim,ls=':',lw=1.45)
    for i,k in enumerate(ALL):
        q=measurements(p,[k])
        for name,col in [('primary',mint),('wind',gold)]:
            b.scatter(i,q.loc[name,'fraction']*100,color=col,s=59,zorder=3)
    label(.055,.036,'Dotted line   /   ideal outflow before optical blur or pixel sampling',11.7,dim)
    return image()
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',type=Path,default=ROOT.parents[1]/'assets'/ROOT.name)
    out=parser.parse_args().out
    out.mkdir(parents=True,exist_ok=True)
    p=read('profiles')
    frames=[frame(p,read('maps'),ALL,'Four visits')]+[frame(p,read('maps'),[v],LABELS[v]+' 2026') for v in ALL]
    for q in [88,81,73,65,55]:
        path=out/'core.webp'
        frames[0].save(path,save_all=True,append_images=frames[1:],duration=[3200]+[2000]*4,loop=0,quality=q,method=6)
        if path.stat().st_size<149000:break
    chart(p).save(out/'growth.webp',quality=91,method=6)
