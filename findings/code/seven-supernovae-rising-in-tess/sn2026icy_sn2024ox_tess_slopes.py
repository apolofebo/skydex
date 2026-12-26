"""SN 2026icy and SN 2024ox: how fast the light changes within stretches of steady pointing, at the supernova and at 529 places of the cutout.
Usage: python3 sn2026icy_sn2024ox_tess_slopes.py IN.npz OUT.png FROM-TO,FROM-TO,..."""
import sys
# slope images inside pointing-stable segments, with in-segment regressors (gx,gy,ref) fitted per 7x7 neighbourhood excluding the centre 3x3
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
z=np.load(sys.argv[1]); T,C,ref,x0,y0=z['T'],z['C'],z['ref'],float(z['x0']),float(z['y0']); D=C-ref; W=[tuple(map(float,w.split('-'))) for w in sys.argv[3].split(',')]
fig,ax=plt.subplots(2,len(W),figsize=(4*len(W),8)); yy,xx=np.mgrid[0:31,0:31]
from numpy.linalg import lstsq
gy,gx=np.gradient(ref); lap=np.gradient(gx)[1]+np.gradient(gy)[0]
def psf(cx,cy,s=.8): 
    p=np.exp(-((xx-cx)**2+(yy-cy)**2)/2/s**2); return p/p.sum()
for k,(a,b) in enumerate(W):
    m=(T>=a)&(T<=b); t=T[m]-T[m].mean(); S=np.tensordot(t,D[m]-np.median(D[m],(1,2))[:,None,None],(0,0))/(t**2).sum()
    # clean slope image: robust fit of gx,gy,ref,lap,plane over whole cutout except 3 px around SN
    B=np.array([np.ones_like(ref),(xx-15)/15,(yy-15)/15,((xx-15)/15)**2,((yy-15)/15)**2,gx/100,gy/100,(ref-np.median(ref))/1000,lap/100]); g=(np.hypot(xx-x0,yy-y0)>3)&(xx>0)&(yy>0)&(xx<30)&(yy<30)
    for it in range(4):
        p=lstsq(B[:,g].T,S[g],rcond=None)[0]; r=S-np.tensordot(p,B,(0,0)); s=1.4826*np.median(abs(r[g])); g=g&(abs(r)<4*s)
    # matched-filter amplitude everywhere
    A=np.full((31,31),np.nan)
    def amp(cx,cy):
        P=psf(cx,cy); w=(abs(xx-cx)<=3)&(abs(yy-cy)<=3); M=np.c_[P[w],np.ones(w.sum()),(xx-cx)[w],(yy-cy)[w]]; return lstsq(M,r[w],rcond=None)[0][0]
    for i in range(4,27):
        for j in range(4,27): A[j,i]=amp(i,j)
    f=amp(x0,y0); far=np.hypot(xx-x0,yy-y0)>3.5; q=A[far&np.isfinite(A)]; sd=1.4826*np.median(abs(q-np.median(q)))
    quiet=A[far&np.isfinite(A)&(ref<np.percentile(ref,70))]; sdq=1.4826*np.median(abs(quiet-np.median(quiet)))
    pos=np.unravel_index(np.nanargmax(A),A.shape); print(f'{a}-{b} n{m.sum()} SN slope {f:6.2f} e/s/d  sd all {sd:.2f} quiet {sdq:.2f}  rank {np.sum(A[np.isfinite(A)]>f)+1} of {np.isfinite(A).sum()}  max at x,y {pos[1]},{pos[0]} = {A[pos]:.2f} (SN at {x0:.1f},{y0:.1f})')
    v=3*s+1e-9; ax[0,k].imshow(r,origin='lower',vmin=-2*v,vmax=2*v,cmap='RdBu_r'); ax[0,k].plot(x0,y0,'o',mfc='none',mec='k',ms=18); ax[0,k].set_title(f'{a}-{b}'); ax[1,k].imshow(A,origin='lower',cmap='RdBu_r',vmin=-4*sd,vmax=4*sd); ax[1,k].plot(x0,y0,'o',mfc='none',mec='k',ms=18); ax[1,k].set_title(f'matched {f:.1f} sd {sd:.1f}')
plt.tight_layout(); plt.savefig(sys.argv[2],dpi=50)
print('neighbour flux: ref at SN',ref[int(round(y0)),int(round(x0))],'median ref',np.median(ref)); 
