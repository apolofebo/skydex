"""Second eclipse: depth of a transit-shaped dip at any phase, transit masked, trend refitted with the tested window left out. Injection test."""
import numpy as np,json,sys
from lc import *
from multiprocessing import Pool
F=json.load(open('fit.json'));P,T,k,ar,b=F['best'];KEY=sys.argv[1] if len(sys.argv)>1 else 'psf';WIN=float(sys.argv[2]) if len(sys.argv)>2 else 1.2
raw=load(KEY);d0=1-model(np.array([T]),P,T,1e-3 if 0 else k,ar,b,200)[0]
def shape(t,T1):   # flat eclipse of a small body: no limb darkening
    return (1-model(t,P,T1,k,ar,b,200,(0,0)))/k**2
def dep(x,inj=0.,raw=raw):
    R=raw if inj==0 else [(s,t,f*(1-inj*shape(t,T+x)),bg) for s,t,f,bg in raw]
    num=den=0;per=[]
    for s,t,f,sd in clean(R,P,T,WIN,extra=x):
        p=(t-T-x+P/2)%P-P/2;i=abs(p)<.28;i&=abs((t-T+P/2)%P-P/2)>.14;N=np.round((t-T-x)/P);m=shape(t,T+x)
        o=abs((t-T+P/2)%P-P/2)>.14;n=8 if s>40 else 1;q=f[o];q=q[:len(q)//n*n].reshape(-1,n).mean(1);e=q.std()*np.sqrt(n)
        for u in np.unique(N[i]):
            j=i&(N==u);
            if (m[j]>.5).sum()<(30 if s>40 else 4) or (m[j]<.01).sum()<(20 if s>40 else 3):continue
            A=np.c_[m[j],np.ones(j.sum())];C=np.linalg.inv(A.T@A)*e*e;a=(C@A.T@(1-f[j])/e**2)[0];per.append((a,C[0,0]**.5))
    v=np.array(per);w=v[:,1]**-2
    z=(v[:,0]*w).sum()/w.sum();return z*1e6,w.sum()**-.5*1e6,len(v),np.median(v[:,0])*1e6
def dd(x):return dep(x)
def di(x):return dep(x,3e-4)
if __name__=='__main__':
    X=np.linspace(.3,P-.3,115)
    with Pool(5) as p:r=np.array(p.map(dd,X));ri=np.array(p.map(di,X[::6]))
    h=dep(P/2);c=abs(X-P/2)>.25;O=dict(half=h,ctrl_sd=float(r[c,0].std()),ctrl_mean=float(r[c,0].mean()),deepest=[float(r[r[:,0].argmax(),0]),float(X[r[:,0].argmax()]/P)],inject300=[float((ri[:,0]-r[::6,0]).mean()),float((ri[:,0]-r[::6,0]).std())],scan=np.c_[X/P,r[:,0],r[:,1]].tolist())
    print(KEY,WIN,'depth at phase 0.5: %.0f +- %.0f ppm from %d, median %.0f'%h,'other phases mean %.0f sd %.0f'%(O['ctrl_mean'],O['ctrl_sd']),'deepest',O['deepest'],'recovered of 300',O['inject300']);json.dump(O,open(f'second_{KEY}_{WIN}.json','w'),indent=1,default=float)
