# do the two Gaia transits (2018-12-24, inside the TESS outburst) tell the three candidate periods apart?
import numpy as np
W='data/'
z=np.load(W+'out/lc_0006.npz'); t=z['t']; F=z['tgt']
TG=np.array([2458476.7570,2458476.8310])-2457000; mG=np.array([16.3067,16.3246]); eG=1.0857/np.array([272.80,180.29])
# exact values from the file
import csv
R=[r for r in csv.DictReader(open(W+'gaia_epoch.csv')) if abs(float(r['g_obs_time'])+2455197.5-2458476.79)<.2]; tcb=np.array([float(r['g_obs_time']) for r in R]); TG=tcb+2455197.5-2457000-19.6/86400  # TCB -> TDB about 19.6 s in 2018
mG=np.array([float(r['g_mag']) for r in R]); print('Gaia BTJD(TDB)',TG,'G',mG,'err',eG,'obs dm %.4f +- %.4f'%(mG[1]-mG[0],np.hypot(*eG)))
rng=np.random.default_rng(1)
for lab,f0 in (('98.0 min',14.70),('43.2 min',33.30),('23.0 min',62.70)):
    for a,b,d in ((1475.6,1476.98,3),(1476.0,1476.98,2)):
        k=(t>a)&(t<b); tt,y=t[k],F[k]; best=None
        for f in np.arange(f0-.12,f0+.121,.005) if d==3 else [None]:
            ff=f if f else fbest
            x=tt-1476.79; A=np.array([x**i for i in range(d+1)]+[np.cos(2*np.pi*ff*x),np.sin(2*np.pi*ff*x)]).T; c,*_=np.linalg.lstsq(A,y,rcond=None); r=y-A @ c
            if best is None or (r**2).sum()<best[0]: best=((r**2).sum(),ff,c,A,r)
        fbest=best[1]; c,A,r=best[2:]; sg=np.sinc(fbest/48); s=r.std(ddof=len(c)); C=np.linalg.inv(A.T @ A)*s**2
        def pred(c):
            x=TG-1476.79; tr=np.array([x**i for i in range(d+1)]).T @ c[:d+1]; h=(c[-2]*np.cos(2*np.pi*fbest*x)+c[-1]*np.sin(2*np.pi*fbest*x))/sg; m=-2.5*np.log10(np.clip(tr+h,1,None)); return m[1]-m[0],h/tr
        p0,h0=pred(c); q=[pred(rng.multivariate_normal(c,C))[0] for _ in range(2000)]
        print('%s %.1f-%.1f f=%.3f semi-amp true %.1f%%  humps at the two times %s  predicted dm %.3f +- %.3f'%(lab,a,b,fbest,100*np.hypot(c[-2],c[-1])/c[0]/abs(sg),np.round(100*h0,1),p0,np.std(q)))
