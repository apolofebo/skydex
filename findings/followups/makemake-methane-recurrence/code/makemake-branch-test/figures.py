"""Render measured Webb continuum cutouts, branch contrasts and the model comparison."""
from pathlib import Path
import argparse
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mc
from matplotlib.ticker import FixedLocator,FixedFormatter
from scipy.ndimage import map_coordinates
from PIL import Image
from replay import ROOT,read,measure,VISITS,MODEL_KEYS

INK='#061220'
WHITE='#f1f7ff'
DIM='#acbdce'
GRID='#2c465c'
AQUA='#60e5d4'
GOLD='#fdbd6f'
LILAC='#c2a8fe'
RED='#ff827d'
BLUE='#78afff'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':WHITE,'axes.edgecolor':GRID,
'axes.labelcolor':DIM,'xtick.color':DIM,'ytick.color':DIM,'axes.facecolor':INK,
'figure.facecolor':INK,'axes.spines.top':False,'axes.spines.right':False})
DATES={'M0':'30 JAN 2023','M1':'03 FEB 2026','M2':'04 FEB 2026','M3':'06 FEB 2026','M4':'10 JUN 2026'}
CMAP=mc.LinearSegmentedColormap.from_list('starlight',
    ['#092237','#092139','#1f1746','#552360','#af375c','#f66143','#ffa152','#ffe996','#ffffdb'])
def tag(x,y,s,size=13,color=WHITE,bold=False,**kw):
    plt.gcf().text(x,y,s,fontsize=size,color=color,weight='bold' if bold else 'normal',
                   va='center',**kw)
def capture(fig):
    fig.canvas.draw()
    out=Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:,:,:3].copy())
    plt.close(fig)
    return out
def image(stamps,key):
    shots=[]
    for _,g in stamps[stamps.target==key].groupby('dither'):
        matrix=g.pivot(index='y',columns='x',values='median').values
        y,x=(np.mgrid[:190,:190]+.5)*11/190-5.5
        shot=map_coordinates(matrix,[y-g.y.min(),x-g.x.min()],order=1,mode='nearest')
        shots.append(shot)
    a=np.mean(shots,axis=0)
    return np.arcsinh(30*a/a.max())/np.arcsinh(30)
def frame(t,stamps,key):
    f=plt.figure(figsize=(8,8),dpi=107)
    tag(.055,.95,'WEBB    /    NIRSpec     •     METHANE',12.5,AQUA,True)
    tag(.945,.95,'3.27 – 3.35 µm',12.5,GOLD,True,ha='right')
    tag(.055,.883,'Two icy worlds, different spectra',22,WHITE,True)
    for left,name,obj,color,day in [(.055,key,'Makemake',AQUA,DATES[key]),(.527,'Chiron','Chiron',GOLD,'09 JAN 2024')]:
        a=f.add_axes([left,.581,.238,.238])
        a.imshow(image(stamps,name),cmap=CMAP,vmin=-.12,vmax=1,extent=[-.55,.55,-.55,.55],
                 origin='lower',interpolation='nearest')
        a.axis('off')
        a.plot([-.477,-.277],[-.472,-.472],color=WHITE,lw=1.75)
        a.text(-.477,-.404,'0.2″',fontsize=9)
        a.text(.498,.411,'N ↑',fontsize=9,ha='right')
        tag(left+.25,.789,obj,13,color,True)
        tag(left+.25,.747,day,10.5,DIM)
        tag(left+.25,.665,'P / R',11,DIM)
        tag(left+.25,.615,f"{t.loc[name,'PR']:.2f}",20,color,True)
    tag(.055,.527,'Median Webb images from 3.18 to 3.44 µm. Brightness scales differ.',11.4,DIM)
    tag(.055,.447,'Excess at eight methane groups',15,WHITE,True)
    b=f.add_axes([.12,.144,.82,.243])
    b.set(ylim=(-.13,1.16),xlim=(-.6,7.6),yticks=[0,.5,1.])
    b.set_ylabel('Relative to Q',fontsize=11)
    b.grid(axis='y',color=GRID,lw=.8,zorder=0)
    b.set_xticks(range(8),['3.270','3.281','3.291','3.302','3.313','3.323','3.334','3.346'])
    b.tick_params(labelsize=10)
    b.set_xlabel('Wavelength (µm)',fontsize=11)
    for left,right,label in [(-.55,3.55,'R'),(3.55,4.45,'Q'),(4.45,7.55,'P')]:
        b.axvline(left,color=GRID,ls=':',lw=1.)
        b.text((left+right)/2,1.18,label,color=WHITE,ha='center',fontsize=11,weight='bold')
    for i,(name,col) in enumerate([(key,AQUA),('Chiron',GOLD)]):
        h=t.loc[name,[f'b{j}' for j in range(8)]].values/t.loc[name,'Q']
        b.bar(np.arange(8)+(2*i-1)*.18,h,width=.31,color=col,zorder=3)
    tag(.057,.032,'P / R compares the three long-wavelength groups with the four short ones.',11.1,DIM)
    return capture(f)
def panel(t):
    f=plt.figure(figsize=(8,8),dpi=113)
    tag(.055,.95,'MAKEMAKE    /    WEBB SPECTRA',12.5,AQUA,True)
    tag(.055,.881,'Where the published models miss',21,WHITE,True)
    tag(.055,.824,'Each point compares the two sides of the methane band.',12.5,DIM)
    b=f.add_axes([.152,.28,.791,.493])
    b.set_yscale('log')
    b.set(xlim=(.15,3.12),ylim=(.107,6.8))
    b.yaxis.set_major_locator(FixedLocator([.15,.25,.5,1.,2.,4.,6.]))
    b.yaxis.set_major_formatter(FixedFormatter(['0.15','0.25','0.5','1','2','4','6']))
    b.set_xticks([.5,1,1.5,2,2.5,3])
    b.set_xlabel('Short side / centre     (R / Q)',fontsize=12)
    b.set_ylabel('Long side / short side     (P / R)',fontsize=12)
    b.grid(color=GRID,lw=.7)
    b.tick_params(labelsize=11)
    b.tick_params(which='minor',length=0)
    b.axvspan(.15,t.loc[MODEL_KEYS[1:],'RQ'].max(),color=LILAC,alpha=.1)
    b.axhspan(.107,t.loc['coma','PR'],color=RED,alpha=.075)
    b.axhline(t.loc['coma','PR'],color=RED,lw=1.0,ls=':')
    b.axvline(t.loc[MODEL_KEYS[1:],'RQ'].max(),color=LILAC,lw=1.2,ls=':')
    def dots(names,col,mark='o',s=50):
        b.scatter(t.loc[names,'RQ'],t.loc[names,'PR'],color=col,s=s,marker=mark,zorder=4)
    def note(name,col,label,offset=(8,2),size=10.7):
        b.annotate(label,(t.loc[name,'RQ'],t.loc[name,'PR']),xytext=offset,textcoords='offset points',
                   va='center',fontsize=size,color=col,weight='bold')
    dots(MODEL_KEYS[1:],LILAC,'s',47)
    dots(['coma'],RED,'s',56)
    dots(['Chiron'],GOLD,'D',57)
    dots(['M0'],BLUE,'D',55)
    dots(VISITS,AQUA,'o',52)
    dots(['M26'],WHITE,'*',145)
    for name in MODEL_KEYS[1:]:
        note(name,LILAC,name.replace('K',' K'),(9,1))
    note('coma',RED,'Outflow model',(-58,15))
    note('M0',BLUE,'Makemake 2023',(8,4))
    note('Chiron',GOLD,'Chiron',(-58,-1))
    note('M26',WHITE,'2026 mean',(-6,14))
    note('M1',AQUA,'Four 2026 visits',(8,-1))
    tag(.055,.158,'The four atmosphere models fall to the left of every 2026 point.',12,LILAC,True)
    tag(.055,.106,'The outflow model falls below every Makemake point.',12,RED,True)
    tag(.055,.047,'Model curves from Protopapa et al. (2025), Fig. 5. Vertical axis is logarithmic.',10.8,DIM)
    return capture(f)
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',type=Path,default=ROOT.parents[1]/'assets'/ROOT.name)
    out=parser.parse_args().out
    out.mkdir(parents=True,exist_ok=True)
    t=measure()
    frames=[frame(t,read('stamps'),k) for k in ['M0']+VISITS]
    for quality in [88,80,72,64,56,48]:
        path=out/'worlds.webp'
        frames[0].save(path,save_all=True,append_images=frames[1:],duration=2100,loop=0,method=6,quality=quality)
        if path.stat().st_size<148000:
            break
    panel(t).save(out/'models.webp',quality=91,method=6)
