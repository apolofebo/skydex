"""Checks of the three-body code: no third mass gives no shifts; a second way to find the eclipses (dense steps) gives the same times."""
import numpy as np,body3 as b
from data import P1
r=np.random.default_rng(3)
for m3 in(1e-9,.16):print('third mass',m3,'largest shift (min)',max(abs(np.array(b.ev((159.,.3,1.,1.2,2.,m3,.84,.57,1.46,n,.5))[0])).max() for n in r.uniform(0,6,4)))
for P,m in((36.,.55),(66.,.32),(159.,.16)):
    for _ in range(3):
        a=(P,r.uniform(0,.4),r.uniform(0,6),np.arccos(r.uniform(-.9,.9)),r.uniform(0,6),m,.84,.57,1.46,r.uniform(0,6),r.uniform(0,6));s=b.sim(*a);t=np.arange(0,26,.002);d=[];z=[]
        for x in t:
            s.integrate(x);p=s.particles;d.append((p[1].x-p[0].x)**2+(p[1].y-p[0].y)**2);z.append(p[1].z-p[0].z)
        d,z=np.array(d),np.array(z);k=[i for i in range(1,len(t)-1) if d[i]<d[i-1] and d[i]<=d[i+1] and z[i]>0 and d[i]<1e-3];T=np.array([t[i]+.001*(d[i-1]-d[i+1])/(d[i-1]-2*d[i]+d[i+1]) for i in k]);o=b.ev(a)
        if o is None:print(P,'lost');continue
        M=np.array(o[2]);j=[(x,M[abs(M-x).argmin()]) for x in T if abs(M-x).min()<.5];j=np.array(j);print(P,'dense steps against model, same eclipses: largest difference %.3f min (n %d)'%(abs(j[:,0]-j[:,1]-np.median(j[:,0]-j[:,1])).max()*1440,len(j)),'shift in the sector %.1f, long run %.1f'%(np.ptp(o[0]),o[1]))
