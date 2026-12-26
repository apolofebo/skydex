"""TESS light of the star in eight sectors, from difference images folded at 1.034994 and 2.069988 days."""
import numpy as np,json
from tesspix import scene,img
from multiprocessing import Pool
RA,DE=295.49731,32.67300;P=2.06999;T0=58198.6065+2400000.5-2457000
def one(s):
    try:t,F,X,Y,R,i0,G=scene('j',s,RA,DE)
    except Exception as e:return s,repr(e)[:200],None
    yy,xx=np.mgrid[:15,:15];b=np.floor(t*48);U,ii=np.unique(b,return_inverse=True);n=np.bincount(ii);Z=np.array([F[ii==j].mean(0) for j in range(len(U))]);T=np.bincount(ii,t)/n;k=n>=.5*np.median(n);Z,T=Z[k],T[k];B=np.median(Z,(1,2))
    # slow background and pointing changes are taken from the other pixels
    ref=np.median(Z[B<np.percentile(B,60)],0);w=np.hypot(xx-X[i0],yy-Y[i0])<2.6;gy,gx=np.gradient(ref);M=np.stack([img(X[i0],Y[i0],.75),np.ones((15,15)),(xx-7)/7,(yy-7)/7,gx,gy],-1)[w];W=1/np.sqrt(np.maximum(ref[w],20));A=M*W[:,None];y=np.linalg.lstsq(A,((Z-ref)[:,w]*W).T,rcond=None)[0][0]
    # control places: same measurement elsewhere in the cutout
    C=[]
    for dx,dy in((4,0),(-4,0),(0,4),(0,-4)):
        w2=np.hypot(xx-X[i0]-dx,yy-Y[i0]-dy)<2.6;M2=np.stack([img(X[i0]+dx,Y[i0]+dy,.75),np.ones((15,15)),(xx-7)/7,(yy-7)/7,gx,gy],-1)[w2];C.append(np.linalg.lstsq(M2,(Z-ref)[:,w2].T,rcond=None)[0][0])
    return s,None,np.c_[T,B,y,np.array(C).T]
if __name__=='__main__':
    with Pool(3) as p:R=[one(14)]+p.map(one,[40,41,54,55,74,75,81])
    out=[]
    for s,e,a in R:print(s,e,None if a is None else (a.shape,np.median(a[:,1]).round(1),(1.4826*np.median(abs(np.diff(a[:,2])))/2**.5).round(2)));out+=[np.c_[np.full(len(a),s),a]] if a is not None else []
    np.savetxt('tess_raw.csv',np.concatenate(out),['%d','%.4f','%.1f']+['%.2f']*5,',',header='sector,btjd,background,star,c1,c2,c3,c4',comments='')
