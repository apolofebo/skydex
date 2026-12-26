# S87 by three routes: A = reference image from late quiet frames, shift/plane removed, no per-pixel fit; B = per-pixel fit on hand-chosen quiet frames with background and drift, NO time term; also drift and neighbour flux
import sys
from dn_j063440_tess_photometry import *
s=int(sys.argv[1]); q0=[tuple(map(float,x.split(":"))) for x in sys.argv[2].split(",")]; w=float(sys.argv[3])
t,tc,f,wc,hd=load(s); n=f.shape[1]; bg=np.median(f.reshape(len(f),-1),1); x0,y0=map(float,wc.all_world2pix(RA,DE,0)); yy,xx=np.mgrid[:n,:n]; r=np.hypot(xx-x0,yy-y0)
q=np.zeros(len(t),bool)
for a,b in q0: q|=(t>a)&(t<b)
low=bg<np.median(bg[q])*1.05; ref=np.median(f[q&low],0); gy,gx=np.gradient(ref); far=(r>2.6).ravel(); D=(f-ref).reshape(len(f),-1)
A=np.c_[gx.ravel(),gy.ravel(),np.ones(n*n),(xx-x0).ravel(),(yy-y0).ravel(),(xx-x0).ravel()**2,(yy-y0).ravel()**2,((xx-x0)*(yy-y0)).ravel()]; X=np.linalg.lstsq(A[far],D[:,far].T,rcond=None)[0]; RA_=(D-(A @ X).T).reshape(-1,n,n)
qi=q&(bg<np.median(bg[q])*4); B=np.c_[np.ones(len(t)),X[0],X[1],X[2]/50,X[3],X[4]]; C=np.linalg.lstsq(B[qi],f[qi].reshape(qi.sum(),-1),rcond=None)[0]; RB=(f.reshape(len(f),-1)-B @ C).reshape(-1,n,n)
def ph(R,dx=0,dy=0,sg=.85,rad=2.6):
    P=psf(x0+dx,y0+dy,sg,n); m=(np.hypot(xx-x0-dx,yy-y0-dy)<rad).ravel(); M=np.c_[P.ravel(),np.ones(n*n)][m]; return np.linalg.lstsq(M,R.reshape(len(R),-1)[:,m].T,rcond=None)[0][0]
a,b=ph(RA_),ph(RB); E=[ph(RA_,*OFF[k]) for k in ("e1","e2","e3","e4","e5","e6")]
np.savez(W+f"out/s{s:02d}_ab.npz",t=bary(t,tc),a=a,b=b,bg=bg,dx=X[0],dy=X[1],E=np.array(E))
for k in np.arange(np.floor(t[0]),t[-1]+w,w):
    m=(t>=k)&(t<k+w)
    if m.sum(): print("%.3f A %.1f B %.1f bg %.0f dx %.3f dy %.3f n%d | "%(k+w/2,np.median(a[m]),np.median(b[m]),np.median(bg[m]),np.median(X[0][m]),np.median(X[1][m]),m.sum())+" ".join("%.1f"%np.median(e[m]) for e in E))
