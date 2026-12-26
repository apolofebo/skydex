"""Light of the dipper and its neighbours in TESS: fit all stars of the Gaia list together in each frame (relative positions fixed, one width per sector)."""
import numpy as np
from tesspix import scene,img
from scipy.optimize import least_squares
from multiprocessing import Pool
S=[6,33,43,44,45,71,72]
def one(s):
    try:return two(s)
    except Exception as e:return s,repr(e)[:80]
def two(s):
    t,F,X,Y,R,i0,G=scene('t',s,87.895899,15.050127);yy,xx=np.mgrid[:15,:15];r=np.hypot(xx-X[i0],yy-Y[i0]);wn=r<5.2
    k=[j for j in np.argsort(-R) if -2<X[j]<17 and -2<Y[j]<17 and R[j]>.01];O=np.median(F,0)
    def model(p,A):
        P=np.stack([img(X[j]+p[1],Y[j]+p[2],p[0]) for j in k]);B=np.stack([np.ones((15,15)),(xx-7)/7,(yy-7)/7]);return P,B
    def f0(p):
        P,B=model(p,1);T=np.einsum('j,jab->ab',R[k],P);A=np.stack([T,*B],-1)[wn];w=1/np.sqrt(np.maximum(O[wn],1));c=np.linalg.lstsq(A*w[:,None],O[wn]*w,rcond=None)[0];return (A@c-O[wn])*w
    q=least_squares(f0,[.7,0,0],bounds=([.4,-1,-1],[1.3,1,1])).x;P,B=model(q,1);T=np.einsum('j,jab->ab',R[k],P);A=np.stack([T,*B],-1)[wn];c=np.linalg.lstsq(A,O[wn],rcond=None)[0][0]
    near=[j for j in k if j==i0 or (np.hypot(X[j]-X[i0],Y[j]-Y[i0])<3.2 and R[j]>.5)];rest=sum(R[j]*c*P[k.index(j)] for j in k if j not in near)
    gy,gx=np.gradient(c*T);D=np.stack([P[k.index(j)] for j in near]+[*B,gx,gy],-1)[wn];Q=np.linalg.lstsq(D,(F-rest)[:,wn].T,rcond=None)[0]
    np.savez(f'l{s}.npz',t=t,q=Q[:len(near)],near=np.array([str(G['source_id'][j]) for j in near]),bg=Q[len(near)],exp=np.array([R[j]*c for j in near]),raw=np.stack([F[:,int(round(Y[i0]))+a,int(round(X[i0]))+b] for a in(-1,0,1) for b in(-1,0,1)]));return s,len(t),q.round(3),[(str(G['source_id'][j])[-6:],round(float(np.hypot(X[j]-X[i0],Y[j]-Y[i0])),2),round(R[j]*c,1),np.percentile(Q[n],[2,50,98]).round(1).tolist()) for n,j in enumerate(near)]
if __name__=='__main__':
    pass
    with Pool(3) as p:
        for r in p.imap(one,S):print(r,flush=True)
