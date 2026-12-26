"""Forecast of flares from hidden K and M dwarf companions, with the companion's own spot variability required to stay below what is seen."""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
from evio import *
Q=qt('lc/cool.qt'); Q=pd.DataFrame({c:Q[c] for c in ('kic','quarter','sigma','med','nsearch','rvar')}); Q=Q[(Q.sigma>0)&(Q.med>0)]
g=pd.read_parquet('cool_stars.parquet'); rv=Q[Q.rvar>0].groupby('kic').agg(rvar=('rvar','median'),sg=('sigma','median')); g=g.join(rv); g['rvar']*=100
s=pd.read_parquet('gthr.parquet'); s=s[(s.yr>0)]
# noise-corrected variability of the cool stars (percent), as for the Sun-like stars
nz=np.median((s.rvar**2-s.rc**2).clip(lower=0)**.5/s.sigma/100); print('noise term used for rc: %.2f sigma'%nz)
g['rc']=np.sqrt((g.rvar**2-(nz*100*g.sg)**2).clip(lower=0)); print(g[['rvar','rc','sg']].describe().round(4).to_string())
f=pd.read_parquet('cool_flares.parquet'); f=f[np.isfinite(f.A)]
s['ext']=10**(0.4*0.85*s.Av); s['V']=s.rc/100*s.med*s.d**2*s.ext; g['V']=g.rc/100*g.med*g.d**2
bins=np.array([3.8,4.2,4.6,5.0,5.4,5.8,6.3,7.0,8.0,9.5]); m=np.array([0.075,0.09,0.102,0.162,0.23,0.37,0.44,0.50,0.57,0.64,0.70,0.73,0.82,0.88,1.0]); mg=np.array([10.5,9.70,9.22,8.20,7.36,6.55,5.98,5.64,5.15,4.81,4.397,4.247,3.938,3.827,3.236])
g['bin']=np.digitize(g.MG,bins)-1; g=g[(g.bin>=0)&(g.bin<9)]
fr=np.array([0.5*(np.interp(-a,-mg,m)-np.interp(-c,-mg,m))/0.95/0.9 for a,c in zip(bins[:-1],bins[1:])]); nb=np.bincount(g.bin,minlength=9)
G={k:np.sort(v.A.values) for k,v in f.groupby('kic') if k in g.index}
T=s['T'].values; V=s.V.values; Y=s.yr.values; NYR=834653*3869*0.0204334/365.25; NS=56450; scale=NYR/Y.sum()
GR={k:r for k,r in zip(g.index,g.itertuples())}
def run(cut,sel=None,lab=''):
    exp=np.zeros((9,)); st=np.zeros((9,)); m2=np.zeros(9); m3=np.zeros(9); f3=np.zeros(9)
    for k,A in G.items():
        c=GR[k]
        if sel is not None and not sel(c): continue
        n=len(A)-np.searchsorted(A,T); ok=n>0
        if cut is not None: ok&=(c.V<cut*V)
        if not ok.any(): continue
        lam=n[ok]/c.yr*Y[ok]; w=fr[c.bin]/nb[c.bin]
        exp[c.bin]+=w*lam.sum(); p0=np.exp(-lam); st[c.bin]+=w*(1-p0).sum(); p1=lam*p0; p2=lam*p1/2; m3[c.bin]+=w*(1-p0-p1-p2).sum(); f3[c.bin]+=w*(lam-p1-2*p2).sum(); m2[c.bin]+=w*p2.sum()
    k=scale; t=pd.DataFrame(dict(MKs=[f'{a}-{c}' for a,c in zip(bins[:-1],bins[1:])],comp_per_star=fr.round(3),ncool=nb,flares=exp*k,stars=st*k,stars_with_2=m2*k,stars_3plus=m3*k,flares_3plus=f3*k)); print(lab); print(t.round(1).to_string()); print('  total: flares %.0f on %.0f stars; 3 or more: %.0f stars %.0f flares'%(exp.sum()*k,st.sum()*k,m3.sum()*k,f3.sum()*k)); return t
run(None,None,'no variability condition'); run(1.0,None,'companion variability below the observed one'); run(0.5,None,'companion variability below half the observed one')
