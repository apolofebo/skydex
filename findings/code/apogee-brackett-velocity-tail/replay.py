"""Offline event, repeat, and control counts. Also produces the spectral graphics."""
from pathlib import Path
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
from io import BytesIO
import prior_match
H=Path(__file__).resolve().parent
OUT=H.parents[1]/'assets'/H.name
def read(name):
    d=pd.read_csv(H/(name+'.csv'))
    assert d.APOGEE.is_unique
    for prefix,vel,num in [('e','peak','countE'),('br','measured','support')]:
        a=d[[prefix+str(j) for j in [11,13,14,15,16,17]]]
        center=a.median(axis=1)
        n=(a.sub(center,axis=0).abs()<=120).sum(axis=1)
        assert (n==d[num]).all() and np.allclose(center,d[vel],equal_nan=True)
    return d
def counts(d,z):
    a=d.merge(z,on='APOGEE',how='left',suffixes=('','_2'))
    for g,t in a.groupby('group'):
        print(g,len(t))
        for col,v in [('countE','peak'),('support','measured')]:
            x=t[t[col]>=4];r=x[x.v1_2.notna()];u=r[r[col+'_2']>=4]
            near=(u[v]-u[v+'_2']).abs()<=120
            far=(u[v+'_2']-u.v1_2).abs()>300
            print(col,'first, >300 from visit, <=100 from visit, separate date, repeat, near first, >300 from last, both')
            print(len(x),sum(abs(x[v]-x.v1)>300),sum(abs(x[v]-x.v1)<=100),len(r),len(u),sum(near),sum(far),sum(near&far))
            if g=='test' and v=='peak':
                assert (len(x),len(r),len(u),sum(far),sum(near),sum(far&near))==(219,136,120,119,106,105)
                assert (abs(x.peak-x.v1)>300).all()
                print('broad warning',sum((x.flag.astype(int)//131072)%2))
                print('quality cuts',[(t.e_HRV<1).sum(),((t.e_HRV<1)&(t.Nvis>1)).sum(),((t.e_HRV<1)&(t.Nvis>1)&(t.s_HRV<1)).sum()])
    single=a[(a.group=='test')&~a.APOGEE.isin(pd.read_csv(H/'ties.csv').APOGEE)]
    e=single[single.countE>=4];f=e[e.v1_2.notna()];r=f[f.countE_2>=4]
    stats=len(single),len(e),len(f),len(r),sum(abs(r.peak_2-r.v1_2)>300)
    print('Without duplicate IDs',stats)
    assert stats==(315,193,123,109,108)
    pilot=a[a.group=='pilot']
    print('Gaia pilot, discrepancy >100',len(pilot),sum(abs(pilot.radial_velocity-pilot.HRV)>100))
    print(pd.read_csv(H/'stress.csv').to_string(index=False))
    prior_match.main()
ink='#071524';w='#f5f5ea';dim='#b4c6d8';gold='#ffb85b';teal='#62e6d7'
def make(title,sub):
    f=plt.figure(figsize=(8,8),facecolor=ink)
    f.text(.07,.929,'SDSS-IV   /   APOGEE DR17      •      HYDROGEN SPECTRA',color=teal,weight='bold',size=11)
    f.text(.07,.848,title,color=w,weight='bold',size=23)
    f.text(.07,.795,sub,color=dim,size=12)
    ax=f.add_axes([.145,.21,.787,.535],facecolor='#102840')
    ax.spines[:].set_visible(False);ax.tick_params(labelsize=11,colors=dim)
    return f,ax
def save(f,name):
    b=BytesIO(); f.savefig(b,format='png',dpi=126)
    OUT.mkdir(exist_ok=True,parents=True)
    im=Image.open(b).convert('RGB')
    im.save(OUT/(name+'.webp'),quality=87,method=6)
    plt.close(f)
def render(d,z):
    a=d[d.group=='test']
    p=pd.read_csv(H/'profiles.csv')
    assert len(p)==len(a)
    cmap=LinearSegmentedColormap.from_list('emission',['#25244e','#101f3b','#185276','#34baac','#ffe695','#fff7de'])
    f,ax=make('Where the hydrogen lines peak','352 stars   /   First visits ordered by the reported velocity')
    order=np.argsort(a.v1.to_numpy())
    ax.imshow(p.values[order],aspect='auto',interpolation='nearest',extent=[-1620,1620,len(p)+.5,.5],cmap=cmap,vmin=.93,vmax=1.27)
    ax.scatter(a.v1.to_numpy()[order],np.arange(len(a))+1,c=gold,s=3)
    ax.set(xlim=(-1220,1220),xticks=[-1000,-500,0,500,1000],yticks=[1,100,200,300,352])
    ax.set_ylabel('First visit',color=dim,size=12)
    ax.set_xlabel('Barycentric velocity  (km/s)',color=w,size=12)
    f.text(.07,.079,'Brighter stripes show stronger emission.',color=teal,weight='bold',size=13)
    f.text(.07,.035,'Orange points show the velocity from the survey pipeline.',color=gold,size=13)
    save(f,'hydrogen')
    t=a[a.countE>=4].merge(z,on='APOGEE',suffixes=('','_2'))
    u=t[t.countE_2>=4].sort_values('v1_2')
    f,ax=make('The offset persists on a second date','Of 136 stars observed again, 120 show the emission pattern again.')
    y=np.arange(len(u))+1
    ax.hlines(y,u.peak_2,u.v1_2,color='#315472',lw=.7)
    ax.scatter(u.peak_2,y,c=teal,s=15,label='Hydrogen peaks')
    ax.scatter(u.v1_2,y,c=gold,s=15,label='Pipeline velocity')
    ax.set(xlim=(-1150,1150),ylim=(121,0),xticks=[-1000,-500,0,500,1000],yticks=[1,30,60,90,120])
    ax.set_ylabel('Second date, ordered by pipeline velocity',size=11,color=dim)
    ax.set_xlabel('Barycentric velocity  (km/s)',color=w,size=12)
    f.text(.075,.086,'●  Hydrogen peaks',color=teal,weight='bold',size=13)
    f.text(.54,.086,'●  Pipeline velocity',color=gold,weight='bold',size=13)
    f.text(.075,.034,'119 of 120 pairs differ by more than 300 km/s.',color=w,size=13)
    save(f,'repeat')
if __name__=='__main__':
    d=read('first');z=read('last');counts(d,z);render(d,z)
