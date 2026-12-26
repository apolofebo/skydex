"""Before/after comparison: size of the change per band, controls, and the place on the sky where the change happens. Run after run.py"""
from ztfpix import STARS
import numpy as np,json,os
rng=np.random.default_rng(2);out={}
def boot(f,*a,n=1000):
    v=[f(*[x[rng.integers(0,len(x),len(x))] for x in a]) for _ in range(n)];return np.nanstd(v)
for n,(ra,de,a,b) in STARS.items():
    out[n]={}
    for f in ('zg','zr','zi'):
        if not os.path.exists(f'{n}_{f}.npz'):continue
        z=np.load(f'{n}_{f}.npz');y,F,g,i0=z['year'],z['F'].copy(),z['g'],int(z['i0']);pre,post=y<a,y>b
        ns=np.isfinite(F).sum(0);cal=(g>15.5)&(g<18.6)&(ns>=.9*len(y));cal[i0]=False
        # zero point of every exposure from the calibration stars, iterated, rejecting variable ones
        zp=np.ones(len(y))
        for _ in range(15):
            m=np.nanmedian(F/zp[:,None],0);q=F/zp[:,None]/m;sd=1.4826*np.nanmedian(abs(q-np.nanmedian(q,0)),0);c=cal&(sd<2.5*np.nanmedian(sd[cal]));zp*=np.nanmedian(q[:,c],1)
        N=F/zp[:,None];good=abs(np.log(zp/np.median(zp)))<.6
        dm=lambda u,v:-2.5*np.log10(np.nanmedian(v)/np.nanmedian(u))
        T=N[:,i0];p_,q_=pre&good&np.isfinite(T),post&good&np.isfinite(T)
        if p_.sum()<4 or q_.sum()<4:print(n,f,'too few',p_.sum(),q_.sum());continue
        d=dm(T[p_],T[q_]);e=boot(dm,T[p_],T[q_]);w=(abs(g-g[i0])<1.0)&(np.arange(len(g))!=i0)&(ns>=.8*len(y));cc=np.array([dm(N[pre&good,j],N[post&good,j]) for j in np.where(w)[0]]);cc=cc[np.isfinite(cc)]
        o=dict(pre=int(p_.sum()),post=int(q_.sum()),change_mag=d,err=e,calib=int(c.sum()),controls=len(cc),control_sd=float(1.4826*np.median(abs(cc-np.median(cc)))),control_max=float(abs(cc).max()),as_large=int((abs(cc)>=abs(d)).sum()))
        # position of the change: d(F*x)/dF, relative to the same quantity for the star itself when constant
        for nm,X in (('E',z['FX']/zp[:,None]),('N',z['FY']/zp[:,None])):
            x=X[:,i0];fn=lambda i,j:(np.nanmedian(x[j])-np.nanmedian(x[i]))/(np.nanmedian(T[j])-np.nanmedian(T[i]));I,J=np.where(p_&np.isfinite(x))[0],np.where(q_&np.isfinite(x))[0];o['pos'+nm]=(fn(I,J),boot(fn,I,J))
            o['star'+nm]=(np.nanmedian(x[I])/np.nanmedian(T[I]),boot(lambda i:np.nanmedian(x[i])/np.nanmedian(T[i]),I))
        # neighbours: do they change?
        s=z['sep'];o['neighbours']=[(round(float(s[j]),1),round(float(g[j]),1),round(float(dm(N[pre&good,j],N[post&good,j])),3)) for j in np.argsort(s)[1:9] if ns[j]>.6*len(y)]
        o['years']=[(int(k),round(float(dm(T[p_],T[(np.floor(y)==k)&good&np.isfinite(T)])),3),int(((np.floor(y)==k)&good&np.isfinite(T)).sum())) for k in np.unique(np.floor(y)) if ((np.floor(y)==k)&good&np.isfinite(T)).sum()>=3]
        # blank-sky-free check of the noise: fraction of single exposures below the old median
        o['post_fainter_frac']=float((T[q_]<np.median(T[p_])).mean());out[n][f]=o
        print(n,f,{k:(tuple(np.round(v,3)) if isinstance(v,tuple) else (round(v,3) if isinstance(v,float) else v)) for k,v in o.items()},flush=True)
    r=out[n]
    if 'zg' in r and 'zr' in r:
        v=np.array([r[k]['change_mag'] for k in r]);e=np.array([np.hypot(r[k]['err'],r[k]['control_sd']) for k in r]);w=e**-2;m=(w*v).sum()/w.sum();print('  one size in all bands: %.3f +- %.3f, chi2 %.1f for %d'%(m,w.sum()**-.5,(w*(v-m)**2).sum(),len(v)-1));r['common']=(m,w.sum()**-.5,(w*(v-m)**2).sum())
json.dump(out,open('results.json','w'),indent=1,default=float)
