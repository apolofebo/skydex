"""WDJ0357 after the rise: up to 160 usable g and r exposures since mid-2023 (looser cuts), with up to 60 earlier ones per filter, and control stars bin by bin"""
from ztfpix import *
from run import one
from multiprocessing import Pool
import json
if __name__=='__main__':
    n='wdj0357';G=gaia(n);ra,de,a,b=STARS[n];i0=int(np.argmin(np.hypot((G['ra']-ra)*np.cos(np.radians(de)),G['dec']-de)));g=np.array(G['g'],float);T0_=meta(n);rng=np.random.default_rng(6);out={}
    for f in ('zg','zr'):
        T=T0_[(T0_['filtercode']==f)&(T0_['seeing']<3.3)&(T0_['maglimit']>19.6)&(T0_['infobits']==0)];late=np.where(T['year']>2023.4)[0];q=T['field']*1000+T['ccdid']*10+T['qid'];early=np.where((T['year']<a)&np.isin(q,np.unique(q[late])))[0]
        nl=len(late)
        if nl>160:late=np.sort(rng.choice(late,160,replace=False))
        if len(early)>60:early=np.sort(rng.choice(early,60,replace=False))
        T=T[np.concatenate([early,late])];q=np.array(T['field']*1000+T['ccdid']*10+T['qid']);print(f,'late available',nl,'early',len(early),flush=True)
        with ThreadPoolExecutor(2) as e:P=list(e.map(lambda r:get(n,r),T))
        ok=[j for j,p in enumerate(P) if p]
        with Pool(11) as pl:R=pl.map(one,[(P[j],G,i0,T['year'][j]) for j in ok])
        k=[(j,r) for j,r in zip(ok,R) if isinstance(r,dict)];y=np.array([T['year'][j] for j,_ in k]);F=np.array([r['F'] for _,r in k]);Q=q[[j for j,_ in k]];print('  fits',len(k))
        ns=np.isfinite(F).sum(0);cal=(g>15.5)&(g<18.6)&(ns>=.9*len(y));cal[i0]=False;zp=np.ones(len(y))
        for _ in range(15):
            m=np.nanmedian(F/zp[:,None],0);z=F/zp[:,None]/m;sd=1.4826*np.nanmedian(abs(z-np.nanmedian(z,0)),0);c=cal&(sd<2.5*np.nanmedian(sd[cal]));zp*=np.nanmedian(z[:,c],1)
        N=F/zp[:,None];ref=y<a;con=[j for j in range(len(g)) if j!=i0 and abs(g[j]-g[i0])<1 and ns[j]>.8*len(y)];o=[]
        for nm,s,e_ in (('2023-24',2023.4,2024.4),('2024-25',2024.4,2025.4),('2025-26',2025.4,2026.4),('late 2026',2026.4,2027)):
            w=(y>s)&(y<e_)&np.isfinite(N[:,i0])
            if w.sum()<4:continue
            nt=np.floor(y[w]*365.25);un=np.unique(nt);dm=lambda j,w=w:-2.5*np.log10(np.nanmedian(N[w,j])/np.nanmedian(N[ref,j]))
            tn=np.array([np.nanmedian(N[w,i0][nt==u]) for u in un]);bs=np.std([-2.5*np.log10(np.median(rng.choice(tn,len(tn)))) for _ in range(500)]);cc=np.array([dm(j) for j in con]);cc=cc[np.isfinite(cc)]
            r=dict(season=nm,n=int(w.sum()),nights=len(un),change=float(dm(i0)),err=float(bs),controls=len(cc),control_sd=float(np.std(cc)),control_max=float(abs(cc).max()),quads=sorted({int(v) for v in Q[w]}));o.append(r);print('  ',r,flush=True)
        out[f]=o
    json.dump(out,open('late.json','w'),indent=1,default=float)
