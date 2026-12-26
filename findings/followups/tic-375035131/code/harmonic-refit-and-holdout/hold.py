import numpy as np,json,glob,os
from multiprocessing import Pool
from photometry import P,T0
def prep(f):
    R=np.load(f)
    for s in np.unique(R[:,0]):
        m=R[:,0]==s;z=R[m,2]/R[m,3];R[m,3]*=max(1,1.4826*np.median(abs(z-np.median(z))))
    return R
def fold(R,p,t,sel=None):
    k=np.round((R[:,1]-t)/p);m=abs(R[:,1]-t-k*p)<=.0101
    if sel is not None:m&=sel
    r=R[m]
    if not len(r):return np.nan,np.nan,0
    _,i=np.unique(k[m]*200+r[:,0],return_index=True);r=r[i];w=r[:,3]**-2;return (w*r[:,2]).sum()/w.sum(),w.sum()**-.5,len(r)
def scan(a):
    R,ps=a;t,w,wd=R[:,1],R[:,3]**-2,R[:,3]**-2*R[:,2];o=[]
    for p in ps:
        b=(((t-T0+.02)%p)/.02).astype(int);W=np.bincount(b,w);S=np.bincount(b,wd);z=S/np.sqrt(np.maximum(W,1e-12))   # 0.02 d bins = one grid point per event; bin 1 starts at T0
        z[W<.2*np.median(W)]=0;j=z.argmax();o.append((z[j],p,j*.02+.01-.02))
    return o
if __name__=='__main__':
    rng=np.random.default_rng(3);out={}
    for f in sorted(glob.glob('R_*.npy')):
        R=prep(f);n=f[2:-4];S=R[:,0];o={}
        for name,tr,te in (('train S1-69, test S87-98',S<70,S>80),('train S1-39, test S62-98',S<40,S>60),('train S27-98, test S1-13',S>20,S<20)):
            c=R[tr,1].mean();k0=np.round((c-T0)/P);Tc=T0+k0*P;b=(-9,)
            half=np.ptp(R[tr,1])/2;dp=.02*P/half/2
            for p in P+np.arange(-.0012,.0012,dp):
                for d in np.arange(-.12,.121,.01):
                    q=fold(R,p,Tc+d,tr)
                    if q[0]/q[1]>b[0]:b=(q[0]/q[1],p,Tc+d)
            v=fold(R,b[1],b[2],te);nul=np.array([fold(R,b[1],b[2]+x,te)[0] for x in rng.uniform(.15,P-.15,1500)]);kk=np.round((R[te,1].mean()-T0)/P);off=(b[2]+np.round((R[te,1].mean()-b[2])/b[1])*b[1])-(T0+kk*P);off=(off+P/2)%P-P/2
            o[name]=dict(train_snr=b[0],P=b[1],depth=v[0],null_sd=np.nanstd(nul),frac=float(np.nanmean(nul>=v[0])),n=v[2],offset_min=off*1440)
        o['1.261']={k:fold(R,1.26116,0) for k in ()};out[n]=o;print(n,{k:{a:round(float(b),5) for a,b in v.items()} for k,v in o.items() if v},flush=True)
    for f in ('R_base.npy','R_nh6.npy'):
        R=prep(f);fr=np.arange(1/15,1,1e-6)
        with Pool(12) as pl:r=np.concatenate(pl.map(scan,[(R,1/c) for c in np.array_split(fr,120)]))
        i=np.argsort(-r[:,0])[:200000];seen=[]
        for k in i:
            if all(abs(r[k,1]/x[1]-1)>2e-3 for x in seen):seen.append(r[k].tolist())
            if len(seen)>=8:break
        out['scan_'+f[2:-4]]=seen;print(f,[(round(a,2),round(b,5),round(c,2)) for a,b,c in seen],flush=True)
        p,ph=[(x[1],x[2]) for x in seen if abs(x[1]-1.2612)<.003][0:1][0] if any(abs(x[1]-1.2612)<.003 for x in seen) else (None,None)
        if p:
            S=R[:,0];o={k:fold(R,p,T0+ph,(S>=a)&(S<=b)) for k,a,b in (('S1-13',1,13),('S27-39',27,39),('S62-69',62,69),('S87-98',87,98))};print('  1.261 by season',p,{k:tuple(np.round(v)) for k,v in o.items()});out['s1261_'+f[2:-4]]=dict(P=p,seasons=o)
    json.dump(out,open('hold.json','w'),indent=1,default=float)
