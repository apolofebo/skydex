"""TESS brightness changes around every single eclipse of TIC 12360882, from difference images (scale: 1 = Gaia-predicted light of the star)."""
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
from tesspix import scene,img
RA,DE=304.60927,41.84714;P=4.97319159;C=(.4442,.7466)
def one(s):
    t,F,X,Y,R,i0,G=scene('f',s,RA,DE);yy,xx=np.mgrid[:15,:15];cad=np.median(np.diff(t));out=[]
    if cad<.005:   # 10-minute steps
        b=np.floor(t*144);U,n=np.unique(b,return_counts=True);U=U[n>=.6*np.median(n)];F=np.array([F[b==u].mean(0) for u in U]);t=np.array([t[b==u].mean() for u in U])
    B=np.median(F,(1,2));ph=(t/P)%1;q=(abs(ph-C[0])>.045)&(abs(ph-C[1])>.04)&(B<np.percentile(B,70));ref=np.median(F[q],0)
    kk=[j for j in range(len(R)) if R[j]>.003 and -2<X[j]<17 and -2<Y[j]<17];w0=np.hypot(xx-7,yy-7)<4.5
    f=lambda a:((a[0]*sum(R[j]*img(X[j]+a[2],Y[j]+a[3],a[1]) for j in kk)+a[4]+a[5]*(xx-7)+a[6]*(yy-7)-ref)/np.sqrt(np.maximum(ref,20)))[w0]
    a=least_squares(f,[1000,.7,0,0,np.percentile(ref,10),0,0],bounds=([1,.4,-1,-1,-1e4,-1e3,-1e3],[1e5,1.2,1,1,1e5,1e3,1e3])).x
    w=np.hypot(xx-X[i0]-a[2],yy-Y[i0]-a[3])<2.3;gy,gx=np.gradient(ref);M=np.stack([img(X[i0]+a[2],Y[i0]+a[3],a[1]),np.ones((15,15)),(xx-7)/7,(yy-7)/7,gx,gy],-1)[w];W=1/np.sqrt(ref[w]);y=np.linalg.lstsq(M*W[:,None],((F-ref)[:,w]*W).T,rcond=None)[0][0]/a[0]
    for h in(0,1):
        for m in range(int(t[0]/P)-1,int(t[-1]/P)+2):
            c=(m+C[h])*P;v=abs(t-c)<.42;x=t[v]-c
            if (abs(x)<.13).sum()<.8*.26/max(cad,1/144) or (x>.2).sum()<4 or (x<-.2).sum()<4:continue
            out+=[(s,m,h,A,D_,b_) for A,D_,b_ in zip(t[v],y[v],B[v])]
    return s,a[:4],cad,out
if __name__=='__main__':
    S=[14,15,41,55,75,81,82];one_=[one(14)]
    with Pool(3) as p:R=one_+p.map(one,S[1:])
    A=np.concatenate([np.array(r[3]) for r in R]);np.savetxt('tess.csv',A,'%.8g',',',header='sector,cycle,second,btjd,change,background',comments='')
    for r in R:print(r[0],np.round(r[1],3),'cadence d %.4f'%r[2],'eclipses',len({(x[1],x[2]) for x in r[3]}))
