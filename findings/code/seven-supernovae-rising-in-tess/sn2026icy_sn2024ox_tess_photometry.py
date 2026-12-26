"""SN 2026icy and SN 2024ox: brightness in the difference to the quiet days, effects of the pointing taken from the rest of the cutout, and the same at 83 or 84 other places.
Usage: python3 sn2026icy_sn2024ox_tess_photometry.py IN.npz OUT QUIET_UNTIL JUMPS"""
import sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
f,out,tref,breaks=sys.argv[1],sys.argv[2],float(sys.argv[3]),[float(v) for v in sys.argv[4].split(',')]
z=np.load(f); T,C,ref,x0,y0=z['T'],z['C'],z['ref'],float(z['x0']),float(z['y0']); D=C-ref; yy,xx=np.mgrid[0:ref.shape[0],0:ref.shape[1]].astype(float); gy,gx=np.gradient(ref)
def frac(cx,cy,r): return np.clip(r+.5-np.hypot(xx-cx,yy-cy),0,1)
def simple(cx,cy,r=1.6,a=4,b=7):
    w=frac(cx,cy,r); an=(np.hypot(xx-cx,yy-cy)>a)&(np.hypot(xx-cx,yy-cy)<b); bg=np.median(D[:,an],1); return ((D-bg[:,None,None])*w).sum((1,2))
def globalshift(cx,cy,r=1.6):
    # pointing terms (gx, gy, ref, plane) fitted on the whole 31x31 cutout EXCEPT 3.5 px around the target; then aperture on the residual
    m=(np.hypot(xx-cx,yy-cy)>3.5)&(xx>0)&(yy>0)&(xx<30)&(yy<30); B=[np.ones_like(xx),(xx-15)/15,(yy-15)/15,((xx-15)/15)**2,((yy-15)/15)**2,(xx-15)*(yy-15)/225,gx/100,gy/100,(ref-np.median(ref))/1000]
    A=np.array([b[m] for b in B]).T; Y=D[:,m].T
    p=np.linalg.lstsq(A,Y,rcond=None)[0]; res=Y-A@p; s=1.4826*np.median(abs(res),0); w=(abs(res)<5*s).mean(1)>.8; p=np.linalg.lstsq(A[w],Y[w],rcond=None)[0]
    R=D-np.tensordot(p.T,np.array(B),1); w=frac(cx,cy,r); an=(np.hypot(xx-cx,yy-cy)>4)&(np.hypot(xx-cx,yy-cy)<7); return ((R-np.median(R[:,an],1)[:,None,None])*w).sum((1,2)),p[6:9].T
s1=simple(x0,y0); g1,p=globalshift(x0,y0)
P=[(i,j) for i in np.arange(6,26,2.) for j in np.arange(6,26,2.) if np.hypot(i-x0,j-y0)>4.5]; G=np.array([globalshift(i,j)[0] for i,j in P])
b=T<tref
for v in (s1,g1): v-=np.median(v[b])
G-=np.median(G[:,b],1)[:,None]
sd=1.4826*np.median(abs(G-np.median(G,0)),0)
np.savez(out+'_lc.npz',T=T,s1=s1,g1=g1,G=G,P=np.array(P),p=p,sd=sd)
fig,ax=plt.subplots(3,1,figsize=(13,13),sharex=True); ax[0].plot(T,s1,'.',label='plain aperture difference'); ax[0].plot(T,g1,'.',label='pointing terms from rest of cutout'); ax[0].legend()
for q in G: ax[1].plot(T,q,lw=.4,c='0.6')
ax[1].plot(T,g1,'r.',ms=3); ax[1].set_ylim(-60,120); ax[2].plot(T,p,lw=.8,label=['gx','gy','ref']); ax[2].legend()
for a in ax:
    a.grid(alpha=.3); [a.axvline(q,c='k',lw=.5) for q in breaks]
plt.tight_layout(); plt.savefig(out+'.png',dpi=65)
print('12-h means: t, plain, corrected, sd of',len(P),'places')
for a in np.arange(T.min(),T.max(),.5):
    m=(T>=a)&(T<a+.5)
    if m.any(): print('%.2f %7.1f %7.1f  %5.1f'%(T[m].mean(),s1[m].mean(),g1[m].mean(),1.4826*np.median(abs(G[:,m].mean(1)-np.median(G[:,m].mean(1))))))
