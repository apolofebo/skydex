#!/usr/bin/env python3
"""Was the star bright in seven other TESS sectors? Half-day averages of its light. Needs numpy and astropy.
  python3 other_sectors.py folder      (folder/s5.fits, s6.fits, s33.fits ...: 11 x 11 pixel cutouts from MAST TESScut)
Writes other_sectors.csv. Flux is counted from the middle value of each stretch of data. Pointing drift moves light of the
neighbours into the star's pixels, so these values wander by a few electrons per second; only something brighter would stand out."""
import sys
import csv
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from math import erf
RA,DEC=82.46766,-37.04531; n=11; yy,xx=np.mgrid[:n,:n]; rows=[]
def G(cx,cy,s): e=lambda c:np.array([0.5*(erf((i+.5-c)/s/2**.5)-erf((i-.5-c)/s/2**.5)) for i in range(n)]); return np.outer(e(cy),e(cx))
for s in (5,6,33,87,98,107,108):
    h=fits.open(f'{sys.argv[1]}/s{s}.fits'); d=h[1].data; x0,y0=[float(v) for v in WCS(h[2].header).all_world2pix(RA,DEC,0)]
    t=np.asarray(d['TIME'],float); q=np.asarray(d['QUALITY']); f=np.asarray(d['FLUX'],float); ok=np.isfinite(t)&(q==0)&np.isfinite(f).all((1,2))&(f.sum((1,2))!=0); t,f=t[ok],f[ok]
    M=G(x0,y0,.5)+.9*G(x0,y0,1.15); M/=M.sum()*1.0; r=np.hypot(xx-x0,yy-y0); reg=r<3.4; far=(r>=3.4)
    seg=np.r_[0,np.cumsum(np.diff(t)>.7)]; F=np.full(len(t),np.nan)
    for g in np.unique(seg):
        k=seg==g
        if k.sum()<60: continue
        R=np.median(f[k],0); gy,gx=np.gradient(R); X=np.column_stack([M[reg],np.ones(reg.sum()),gx[reg]/100,gy[reg]/100]); y=(f[k]-R)[:,reg]@np.linalg.pinv(X)[0]; F[k]=y-np.median(y)
    b=[]; 
    for x in np.arange(t.min(),t.max(),.5):
        k=(t>=x)&(t<x+.5)&np.isfinite(F)
        if k.sum()>=8: b.append((x+.25,np.median(F[k]),1.25*1.48*np.median(abs(F[k]-np.median(F[k])))/np.sqrt(k.sum()),int(k.sum())))
    b=np.array(b); i=b[:,1].argmax(); rows+=[(s,)+tuple(v) for v in b]
    print(f'S{s} pix {x0:.2f},{y0:.2f} {t.min():.1f}-{t.max():.1f} n {len(t)} cadence {np.median(np.diff(t))*1440:.1f} min; half-day bins {len(b)}: scatter {np.std(b[:,1]):.2f}, highest {b[i,1]:.2f} e/s (T {20.44-2.5*np.log10(b[i,1]):.1f}) at {b[i,0]:.1f}; second {np.sort(b[:,1])[-2]:.2f}')
w=csv.writer(open('other_sectors.csv','w',newline='')); w.writerow('sector,t_mid_btjd,flux_change_e_per_s,flux_error,n_images'.split(',')); [w.writerow([r[0],f'{r[1]:.3f}',f'{r[2]:.2f}',f'{r[3]:.2f}',int(r[4])]) for r in rows]
