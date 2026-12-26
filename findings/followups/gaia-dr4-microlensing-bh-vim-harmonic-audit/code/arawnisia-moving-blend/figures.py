"""Render two square WebPs from the accompanying measurements."""
from io import BytesIO
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image

from fit import HERE, evaluate, gain
from wings import windows, contrasts, by_visit, inject

OUT = HERE.parent.parent/'assets'/HERE.name
BG, PANEL, RULE = '#071521', '#0e2132', '#294052'
WHITE, PALE = '#f4f8ff', '#b0c6d5'
CYAN, ORANGE, LILAC = '#58ead8', '#ffb55f', '#c8adff'
mpl.rcParams.update({'figure.facecolor':BG,'axes.facecolor':PANEL,
    'text.color':WHITE,'axes.labelcolor':PALE,'xtick.color':PALE,'ytick.color':PALE,
    'axes.edgecolor':RULE,'xtick.labelsize':12,'ytick.labelsize':12,
    'font.family':'DejaVu Sans','axes.labelsize':13,'axes.labelpad':9})


def canvas(kicker, title, subtitle):
    f = plt.figure(figsize=(8,8),dpi=122)
    f.text(.062,.942,kicker,fontsize=12,weight='bold',color=CYAN)
    f.text(.062,.876,title,fontsize=22,weight='bold')
    f.text(.062,.834,subtitle,fontsize=12,color=PALE)
    return f


def frame(f):
    buf = BytesIO()
    f.savefig(buf,format='png')
    plt.close(f)
    buf.seek(0)
    return Image.open(buf).convert('RGB')


def strips(r, h, a, sim):
    tab, u, im = windows()
    z = h[(h.star==0) & h.visit.isin(a.index)]
    dx = z.dx.to_numpy()
    p = im[z.index]
    peak = p.argmax(axis=1)
    if sim:
        p = inject(p,dx,r.d.fs)
    offsets = np.arange(-5,6)
    cols = peak[:,None] + np.sign(dx).astype(int)[:,None]*offsets
    good = (cols>=0)&(cols<12)
    y = np.take_along_axis(p,cols.clip(0,11),axis=1)
    y = (y-p.min(axis=1)[:,None])/np.ptp(p,axis=1)[:,None]
    y[~good] = np.nan
    y = pd.DataFrame(y).groupby(z.visit.to_numpy()).median()
    return y.loc[a.index].to_numpy()


def blink(r, h, a):
    cmap = LinearSegmentedColormap.from_list('camera',
        ['#071521','#0d3359','#157192','#51d1cd','#e9f8ee','#fff4cb'])
    frames = []
    for sim in (False,True):
        f = canvas('GAIA DR4    /    ARAWNISIA', 'Where should the extra light fall?',
            'Each row combines real detector samples from one pre-peak scan.')
        status = 'SIMULATION    /    11% SECONDARY ADDED' if sim else 'OBSERVED    /    23 GAIA SCANS'
        f.text(.062,.769,status,color=ORANGE if sim else CYAN,weight='bold',fontsize=13)
        y = strips(r,h,a,sim)
        ax = f.add_axes([.123,.224,.807,.50])
        ax.imshow(np.arcsinh(y*24)/np.arcsinh(24),aspect='auto',cmap=cmap,
                  interpolation='nearest',vmin=0,vmax=1,extent=(-5.5,5.5,len(a)+.5,.5))
        ax.set(xticks=[-4,-2,0,2,4],yticks=[1,6,12,18,23],
               xlabel='Along-scan samples from brightest pixel',ylabel='Scan number')
        ax.tick_params(length=0,pad=7)
        ax.axvspan(2.5,4.5,facecolor='none',edgecolor=ORANGE,lw=1.8)
        f.text(.063,.084,'Orange box',color=ORANGE,fontsize=12,weight='bold')
        f.text(.243,.084,'Predicted side of the image, aligned across scans.',fontsize=12)
        f.text(.063,.042,'Blink alternates observed profiles and an injected copy. Shared scale.',
               fontsize=11,color=PALE)
        frames.append(frame(f))
    frames[0].save(OUT/'profiles.webp',save_all=True,append_images=frames[1:],
                   duration=[2200,1700],loop=0,quality=88,method=6)


def testplot(r, a):
    f = canvas('GAIA DR4    /    ARAWNISIA', 'Testing a fast-moving neighbour',
        'A moving blend fits the positions. Its predicted wing fails this test.')
    f.text(.065,.776,'01    How much does lensing improve the fit?',weight='bold',fontsize=14)
    ax = f.add_axes([.138,.54,.793,.195])
    ax.grid(axis='y',color=RULE,linewidth=.8)
    x = np.linspace(0,150,160)
    y = [gain(r,k) for k in x]
    ax.plot(x,y,color=CYAN,lw=2.8)
    ax.fill_between(x,0,y,color=CYAN,alpha=.07)
    ax.axvline(r.speed,color=ORANGE,ls='--',lw=1.4)
    ax.scatter([0],[r.s.delta],s=50,c=CYAN)
    ax.text(5,21.4,'23.59  ·  static',color=CYAN,fontsize=12,weight='bold')
    ax.text(86,15.4,'80.8 mas/yr',fontsize=12,color=ORANGE,weight='bold')
    ax.text(86,11,'Best blend alone',fontsize=11,color=PALE)
    ax.set(xlim=(-3,152),ylim=(0,27),xticks=[0,30,60,90,120,150],yticks=[0,10,20],
           ylabel='Δχ²', xlabel='Allowed relative motion (mas/yr)')
    f.text(.065,.385,'02    Is one side of the image brighter?',weight='bold',fontsize=14)
    ax = f.add_axes([.138,.146,.793,.19])
    ax.grid(axis='y',color=RULE,linewidth=.8)
    ax.axhline(0,color=PALE,lw=.9)
    ax.set(xlim=(0,30),ylim=(-14,14),xticks=[1,6,12,18,23],yticks=[-10,0,10],
           xlabel='Pre-peak scan number',ylabel='Asymmetry (%)')
    for c, col in [('positive',ORANGE),('actual',CYAN),('negative',LILAC)]:
        y = a[c].to_numpy()*100
        ax.scatter(np.arange(1,len(y)+1),y,c=col,s=17)
        ax.hlines(y.mean(),1,23,colors=col,lw=1.0)
        ax.text(24,y.mean(),f'{y.mean():+.2f}',va='center',fontsize=11,color=col,weight='bold')
    for x,t,c in [(.08,'●  Arawnisia',CYAN),(.35,'●  Injected +',ORANGE),(.64,'●  Injected −',LILAC)]:
        f.text(x,.027,t,color=c,fontsize=12,weight='bold')
    frame(f).save(OUT/'test.webp',quality=91,method=6)


if __name__=='__main__':
    OUT.mkdir(parents=True,exist_ok=True)
    r = evaluate()
    h = contrasts(r)
    a = by_visit(h)
    blink(r,h,a)
    testplot(r,a)
