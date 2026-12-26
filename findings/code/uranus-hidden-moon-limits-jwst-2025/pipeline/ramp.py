"""Minimal NIRCam ramp reduction for moving targets: raw groups -> linearised, reference-corrected group differences."""
import numpy as np, os, numba as nb
from astropy.io import fits
H=os.path.expanduser('work/data/')
def crds(name): return H+'crds/'+name
def refs(files):
    lin=fits.getdata(crds(files['linearity']),'COEFFS').astype('f4'); sat=fits.getdata(crds(files['saturation']),'SCI').astype('f4')
    sb=fits.getdata(crds(files['superbias']),'SCI').astype('f4'); gain=fits.getdata(crds(files['gain']),'SCI').astype('f4')
    rn=fits.getdata(crds(files['readnoise']),'SCI').astype('f4'); mask=fits.getdata(crds(files['mask']),'DQ').astype('u4')
    return dict(lin=lin,sat=sat,sb=sb,gain=gain,rn=rn,mask=mask)
@nb.njit(parallel=True,cache=True)
def linearise(d,sat,coef,out,satg):
    ni,ng,ny,nx=d.shape; nc=coef.shape[0]
    for y in nb.prange(ny):
        for i in range(ni):
            for x in range(nx):
                s=ng
                for g in range(ng):
                    if d[i,g,y,x]>=sat[y,x] and s==ng: s=g
                satg[i,y,x]=s
        for i in range(ni):
            for g in range(ng):
                for x in range(nx):
                    v=out[i,g,y,x]; p=coef[nc-1,y,x]
                    for c in range(nc-2,-1,-1): p=p*v+coef[c,y,x]
                    out[i,g,y,x]=p if np.isfinite(p) else v
def refpix(a):
    """a: (ni,ng,2048,2048) bias-subtracted; amplifier by amplifier, odd/even columns from top+bottom rows, then side columns (smoothed)"""
    ni,ng,ny,nx=a.shape
    from scipy.ndimage import uniform_filter1d
    for i in range(ni):
        for g in range(ng):
            f=a[i,g]; R=np.concatenate([f[:4],f[-4:]])
            for q in range(4):
                x0,x1=q*512,(q+1)*512
                for o in (0,1): f[:,x0+o:x1:2]-=np.mean(np.clip(R[:,x0+o:x1:2],*(np.percentile(R[:,x0+o:x1:2],[2,98]))))
            side=np.concatenate([f[:,:4],f[:,-4:]],1); m=np.median(side,1); f-=uniform_filter1d(m,11,mode='nearest')[:,None].astype('f4')*0.8
    return a
