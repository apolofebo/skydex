"""Do the quick changes repeat? Period search in the Gaia visits after the fade, slow trend removed, against the same search in control stars and in shuffled data."""
import pandas as pd,numpy as np,json
from multiprocessing import Pool
W='4199728320364746240';d=pd.read_csv('gaia_epoch.csv',dtype={'sid':str}).dropna(subset=['f']);d['s']=np.hypot(d.e/d.f*1.0857,.008);d=d[(d.t>3100)&(d.s<.06)]
fr=np.arange(.02,16,.0004)
def scan(a):
    t,m,s=a;g=np.r_[0,np.cumsum(np.diff(t)>20)];k=np.isin(g,[x for x in np.unique(g) if (g==x).sum()>1]);t,m,s,g=t[k],m[k],s[k],g[k];w=1/s**2;sw=np.sqrt(w)
    G=np.stack([(g==x)*1. for x in np.unique(g)],1)*sw[:,None];Q,_=np.linalg.qr(G);y=m*sw;y=y-Q@(Q.T@y);c0=y@y;b=[]
    for i in range(0,len(fr),4000):
        ph=2*np.pi*np.outer(t-t[0],fr[i:i+4000]);C,S=np.cos(ph)*sw[:,None],np.sin(ph)*sw[:,None];C-=Q@(Q.T@C);S-=Q@(Q.T@S)
        cc,ss,cs=(C*C).sum(0),(S*S).sum(0),(C*S).sum(0);yc,ys=y@C,y@S;D=cc*ss-cs**2+1e-9;b.append((yc**2*ss-2*yc*ys*cs+ys**2*cc)/D)
    b=np.concatenate(b);i=b.argmax();return c0,float(b[i]),float(fr[i]),len(t),b
if __name__=='__main__':
    q=d[d.sid==W];t,m,s=q.t.values,q.m.values,q.s.values;c0,b,f,n,B=scan((t,m,s));o=np.argsort(-B);top=[]
    for i in o:
        if all(abs(fr[i]-x)>.02 for x in top):top.append(fr[i])
        if len(top)==8:break
    print('visits',n,'chi2',c0,'best power',b,'period d',1/f,'top freq/d',np.round(top,3),[round(float(B[abs(fr-x).argmin()]),1) for x in top])
    rng=np.random.default_rng(3);g=np.r_[0,np.cumsum(np.diff(t)>20)];J=[]
    for _ in range(200):
        i=np.arange(len(t))
        for x in np.unique(g):k=np.where(g==x)[0];i[k]=rng.permutation(k)
        J.append((t,m[i],s[i]))
    with Pool(6) as p:r=p.map(scan,J,chunksize=4)
    v=np.array([x[1] for x in r]);print('shuffled best power',np.percentile(v,[50,90,99]),'share as good',np.mean(v>=b));json.dump(dict(n=n,chi2=c0,power=b,period=1/f,shuffled=np.percentile(v,[50,90,99]).tolist(),share=float(np.mean(v>=b)),top=[float(x) for x in top]),open('period.json','w'),indent=1)
