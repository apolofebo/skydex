"""niche.py: Paare SDSS/DESI mit z<0.45, bei denen DESI eine andere Rotverschiebung oder eine Warnung hat; breite Balmerlinien in beiden Epochen vergleichen"""
import pandas as pd,numpy as np,sys,json
from concurrent.futures import ThreadPoolExecutor
from scipy.optimize import nnls
import two
def breit(l,f,v,z):
    """Fluss breiter Komponenten (sigma 1500-4500 km/s) um Ha und Hb, Fehler, nach linearem Kontinuum+schmalen Linien"""
    o={}
    for n,c0,nar,w in(('Ha',6564.6,(6549.9,6564.6,6585.3,6718.3,6732.7,6302.),420),('Hb',4862.7,(4862.7,4960.3,5008.2),260)):
        x=l/(1+z); g=(np.abs(x-c0)<w)&(v>0)&(l<9700)&(l>3750)
        if g.sum()<120 or (x[g].max()<c0+60) or np.median(v[g])<=0: o[n]=(np.nan,np.nan,np.nan); continue
        X=x[g]; y=f[g]; s=np.sqrt(v[g]); t=(X-c0)/w; best=None
        for vs in(1200,2000,3200,5000):
          for dv in(-1200,0,1200):
            B=[np.ones_like(t),-np.ones_like(t),t,-t,t**2,-t**2]+[np.exp(-.5*((X/q-1)*299792/k)**2) for q in nar for k in(150,420)]+[np.exp(-.5*((X/(c0*(1+dv/299792))-1)*299792/vs)**2)]
            A=np.array(B).T*s[:,None]; a,r=nnls(A,y*s,maxiter=400)
            if best is None or r<best[0]: best=(r,a[-1],vs,1/np.sqrt((A[:,-1]**2).sum()),dv)
        r,a,vs,e,dv=best; k=np.sqrt(2*np.pi)*vs/299792*c0; chi=max(1,r/np.sqrt(g.sum())); co=np.median(y); o[n]=(a*k,e*k*chi*1.8,co)
        o[n+'vs']=vs
    return o
def eins(r):
    try:
        x=two.dsp(r)
        if x is None: return None
        d=breit(x[0],x[1],x[2],r.zs)
        s=two.sdss(r.plate,r.mjd,r.fiberid,r.run2d); 
        if s is None: return None
        e=breit(s[0],s[1],s[2],r.zs); return dict(id1=r.id1,ra=r.ra1,de=r.dec1,zs=r.zs,zd=r.zd,sub=r.subclass,klasse=r.klasse,spt=r.spectype,zwarn=r.zwarn,plate=r.plate,mjd=r.mjd,fib=r.fiberid,targetid=r.targetid,mjd2=r.mean_mjd,**{'d_'+k:v for k,v in d.items()},**{'s_'+k:v for k,v in e.items()})
    except Exception as e: return dict(id1=r.id1,err=repr(e)[:80])
if __name__=='__main__':
    D=pd.read_csv('cat/niche.csv').rename(columns={'class':'klasse'}); D=D[(D.plate.astype(int)!=577)&((D.zwarn.astype(int)&~(4|2048))==0)].sort_values(['healpix','program']); D=D.iloc[int(sys.argv[1])::int(sys.argv[2])]
    print(len(D),flush=True); out=open(f'niche_{sys.argv[1]}.jsonl','a')
    done=set()
    with ThreadPoolExecutor(7) as ex:
        for i,q in enumerate(ex.map(eins,D.itertuples())):
            if q: out.write(json.dumps(q,default=float)+'\n'); out.flush()
