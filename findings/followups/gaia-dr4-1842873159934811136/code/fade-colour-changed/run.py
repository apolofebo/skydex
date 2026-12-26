from ztfpix import *
from multiprocessing import Pool
def one(a):
    try:return fit(*a)
    except Exception as e:return repr(e)
if __name__=='__main__':
    for n in STARS:
        G=gaia(n);ra,de=STARS[n][:2];s=np.hypot((G['ra']-ra)*np.cos(np.radians(de)),G['dec']-de)*3600;i0=int(np.argmin(s));print(n,len(G),[(round(float(s[j]),1),round(float(G['g'][j]),1)) for j in np.argsort(s)[:6]],flush=True)
        for f in ('zi','zg','zr'):
            T=pick(n,f);print(f,'picked',len(T),flush=True)
            with ThreadPoolExecutor(2) as e:P=list(e.map(lambda r:get(n,r),T))
            ok=[j for j,p in enumerate(P) if p]
            with Pool(11) as pl:R=pl.map(one,[(P[j],G,i0,T['year'][j]) for j in ok])
            g=[(j,r) for j,r in zip(ok,R) if isinstance(r,dict)];print(f,'files',len(ok),'fits',len(g),[r for r in R if isinstance(r,str)][:2],flush=True)
            np.savez(f'{n}_{f}.npz',year=np.array([T['year'][j] for j,_ in g]),jd=np.array([T['obsjd'][j] for j,_ in g],float),i0=i0,g=np.array(G['g'],float),col=np.array(np.ma.filled(G['bp_rp'].astype(float),np.nan)),sep=s,**{k:np.array([r[k] for _,r in g]) for k in ('F','E','FX','FY')})
