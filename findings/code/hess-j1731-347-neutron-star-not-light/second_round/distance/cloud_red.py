# front edge of the reddened stars: Gaia DR4 parallax (no S/N cut, error < .13 mas) of stars with red J-K in the dense field. Not hurt by missing stars.
import sys; sys.path.insert(0,'work/absorption_map/scripts')
from geom import *; import pandas as pd; from scipy.spatial import cKDTree; from scipy.optimize import minimize
B='work/break_wall/data/'; x0,y0=tan(263.01421,-34.75461)
g=pd.read_pickle('work/dustmap/data/g4.pkl'); g=g[(g.ruwe<1.4)&(g.parallax_error<.13)].reset_index(drop=True); x,y=tan(g.ra.values,g.dec.values)
m=pd.read_csv(B+'tmass.csv'); mx,my=tan(m.ra.values,m.dec.values); r,i=cKDTree(np.c_[mx,my]*60).query(np.c_[x,y]*60,distance_upper_bound=.7); ok=np.isfinite(r); I=np.where(ok,i,0)
good=ok&m.ph_qual.str[0].isin(['A','B']).values[I]&m.ph_qual.str[2].isin(['A','B']).values[I]; jk=np.where(good,(m.j_m-m.k_m).values[I],np.nan); K=np.where(good,m.k_m.values[I],np.nan)
v=pd.read_csv(B+'vvv.csv',usecols=['ra','de','phot_j_mean_mag','phot_ks_mean_mag','ks_n_det']); v=v[v.ks_n_det>10]; vx,vy=tan(v.ra.values,v.de.values); r,i=cKDTree(np.c_[vx,vy]*60).query(np.c_[x,y]*60,distance_upper_bound=.5); ok=np.isfinite(r); I=np.where(ok,i,0); Kv=np.where(ok,v.phot_ks_mean_mag.values[I]-.051,np.nan); jv=np.where(ok,v.phot_j_mean_mag.values[I]-.044,np.nan); q=(Kv-jv); jkv=(jv-Kv)/.975; use=np.isfinite(jkv)&(jv>12.8)&(Kv>12.); jk=np.where(use,jkv,jk); K=np.where(use,Kv,K)
z=np.load(B+'atot.npz'); X,Y,AT,L=z['X'],z['Y'],z['AT'],z['L']; a=np.clip(np.round((y-Y[0,0])/.5).astype(int),0,AT.shape[0]-1); b=np.clip(np.round((x-X[0,0])/.5).astype(int),0,AT.shape[1]-1); at=AT[a,b]; lab=L[a,b]; inr=np.hypot(x-x0,y-y0)<19.5
G=np.arange(.3,8,.05); d0=np.arange(.8,3.2,.05)
def edge(sel,off):
    p=g.parallax.values[sel]+off; e=np.hypot(g.parallax_error.values[sel]*1.05,.01); LK=np.exp(-.5*((p[:,None]-1/G)/e[:,None])**2)/e[:,None]; al=np.exp(-.5*((p[:,None]-1/G)/.6)**2)/.6; al=al.mean(1); out=[]
    for D in d0:
        best=-1e9
        for h in (.2,.35,.6,1.,1.8,4.):
            for w in (.5,1.,2.):   # soft or sharp rise
                w_=G**2*np.exp(-(G-D)/h)*(G>=D); w_/=w_.sum(); P=LK@w_
                for f in (.01,.03,.06,.12): best=max(best,np.log((1-f)*P+f*al).sum())
                break
        out.append(best)
    out=np.array(out); P=np.exp(out-out.max()); P/=P.sum(); c=np.cumsum(P); return d0[out.argmax()],[round(float(np.interp(t,c,d0)),2) for t in (.025,.5,.975)],out[np.argmin(abs(d0-1.8))]-out.max(),out[np.argmin(abs(d0-2.15))]-out.max()
for nm,s in (('dense >15 all',at>=15),('NW regions',np.isin(lab,(14,19,20))),('dense >15 west/south',(at>=15)&~np.isin(lab,(14,19,20))),('low dust ref <11',at<11)):
    print('==',nm)
    for lo,hi in ((1.2,1.4),(1.4,1.6),(1.6,1.8),(1.8,2.1),(2.1,2.6),(2.6,4.)):
        sel=np.where(inr&s&(jk>=lo)&(jk<hi)&(K<14.5))[0]
        if len(sel)<8: print(lo,hi,len(sel)); continue
        p=g.parallax.values[sel]+.04; e=g.parallax_error.values[sel]; wm=(p/e**2).sum()/(1/e**2).sum()
        print(f' J-K {lo}-{hi} (A_V about {(lo-.65)/.165:.1f}-{(hi-.65)/.165:.1f}) n {len(sel)} med err {np.median(e):.3f} front edge',[ (o,)+tuple(edge(sel,o)) for o in ((.025,.04,.055) if nm[0] in 'dN' else (.04,))], 'n with p>1/1.8 by >2.5 sigma:',((p-1/1.8)/e>2.5).sum(),flush=True)
