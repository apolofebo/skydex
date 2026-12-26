"""TIC 454244928 in TESS full-frame images: tide (half-orbit wave) and Doppler boosting at the transit period, with the same fit at other periods as control, and injections."""
import numpy as np,os,json
from astropy.table import Table
from astroquery.mast import Tesscut
import tesspix as tp
from gq import q
P,T0=1.8944536,2459311.0419-2457000;SID='5225781821099971200';tic='454244928'
from io import StringIO
import pandas as pd
c=pd.read_csv(StringIO(q(f'select ra,dec from gaiadr3.gaia_source where source_id={SID}','pos454.csv')));ra,de=float(c.ra[0]),float(c.dec[0])
o=f'{tp.CACHE}gaia_{tic}.csv'
if not os.path.exists(o):
    q(f"select source_id,ra,dec,pmra,pmdec,parallax,phot_g_mean_mag as gmag,bp_rp from gaiadr3.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{ra},{de},0.05)) and phot_g_mean_mag<19",o);T=Table.read(o);T.rename_column('gmag','g');T.write(o,overwrite=True)
S=[x for x in [int(a) for a in Tesscut.get_sectors(coordinates=f'{ra} {de}')["sector"]] if x not in(11,38)];print(S)  # 11: extraction fails; 38: poor data (left out by the entry too)
D={}
for s in S:
    f=f't{s}.npz'
    if not os.path.exists(f):
        try:t,F,bg,_=tp.extract(tic,s,ra,de)
        except Exception as e:print(s,repr(e)[:100]);continue
        np.savez(f,t=t,bg=bg,f=F['ap1.6'],p=F['psf'])
    z=np.load(f);t,bg=z['t'],z['bg'];k=(bg<np.quantile(bg,.9))&np.isfinite(z['f'])&np.isfinite(z['p']);seg=np.cumsum(np.r_[0,np.diff(t)>.3])
    for u in np.unique(seg):
        w=np.where(seg==u)[0];k[w]&=(t[w]>t[w[0]]+.25)&(t[w]<t[w[-1]]-.1)&(t[w[-1]]-t[w[0]]>3)
    n=np.floor(t[k]/(30/1440));_,i=np.unique(n,return_inverse=True);m=lambda x:np.bincount(i,x)/np.bincount(i);D[s]={a:m(z[a][k]/np.median(z[a][k])) for a in('f','p')};D[s]['t']=m(t[k]);D[s]['seg']=np.r_[0,np.cumsum(np.diff(D[s]['t'])>.3)]
def fit(s,key,P,inj=0.):
    d=D[s];x,y=d['t'],d[key].copy();h=2*np.pi*(x-T0)/P;y=y*(1-inj*np.cos(2*h));tr=abs(((x-T0)/1.8944536+.5)%1-.5)*1.8944536<.06;x,y,h,sg=x[~tr],y[~tr],h[~tr],d['seg'][~tr];C=[np.cos(h),np.sin(h),np.cos(2*h),np.sin(2*h)]
    for u in np.unique(sg):
        w=sg==u;kn=np.linspace(x[w].min(),x[w].max(),max(2,int(np.ptp(x[w])/2.8)+1))
        for i in range(len(kn)):q_=np.zeros(len(kn));q_[i]=1;C.append(np.where(w,np.interp(x,kn,q_),0))
    A=np.array(C).T;g=np.ones(len(x),bool)
    for _ in range(4):p=np.linalg.lstsq(A[g],y[g],rcond=None)[0];r=y-A@p;g=abs(r)<4*1.4826*np.median(abs(r[g]))
    return 1e6*p[:4],np.std(r[g])/g.sum()**.5
def allsec(key,P,inj=0.):
    R=[fit(s,key,P,inj) for s in D];w=np.array([1/r[1]**2 for r in R]);v=np.array([r[0] for r in R]);return (v*w[:,None]).sum(0)/w.sum(),v
O={}
rng=np.random.default_rng(5);PC=np.r_[rng.uniform(1.4,1.85,150),rng.uniform(1.94,2.5,150)]
for key in('f','p'):
    a,v=allsec(key,P);C=np.array([allsec(key,x)[0] for x in PC]);i=allsec(key,P,3e-4)[0];O[key]=dict(cos1=a[0],sin1=a[1],cos2=a[2],sin2=a[3],control_sd=C.std(0).tolist(),per_sector_cos2=v[:,2].tolist(),per_sector_sin1=v[:,1].tolist(),recovered_300ppm=float(a[2]-i[2]),sectors=list(D));print(key,{k:np.round(x,0) for k,x in O[key].items()})
# expected for a companion that moves the star at K
import vel
for K in(5,9.7,16,19):
    M,R,T=.90,.856,5000;m=vel.m_of(K,M,P)/1047.57;a=4.2083*(P**2*(M+m))**(1/3);u,g=.42,.35;el=1e6*.15*(15+u)*(1+g)/(3-u)*(m/M)*(R/a)**3;x=14388/.79/T;b=1e6*x*np.exp(x)/(np.exp(x)-1)*K/299792.458;print('K',K,'mass MJ',round(m*1047.57),'tide cos2 -',round(el),'boost sin1 +',round(b));O[f'expected_K{K}']=dict(MJ=m*1047.57,tide=el,boost=b)
json.dump(O,open('phase454.json','w'),indent=1,default=float)
