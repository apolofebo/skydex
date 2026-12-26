"""Third-star search: one circular orbit in Gaia velocities, Gaia positions and the eclipse times of 2026, each alone and together."""
import numpy as np,pandas as pd
from data import transits,base
d=transits();d[:,0]+=57936.375-.5+.5   # JD-2400000
r=pd.read_csv('rv.csv');tv=r.t.values+55197.5;v=r.v.values;e=r.e.values
q=pd.read_csv('../../../../code/ay-muscae-eclipses-are-back/tess_eclipses.csv',comment='#');q=q[(q.sector>=99)&(q.photometry=='own, 1.5 px')&(q.mid_err<.001)];te=q.mid_mjd_bjdtdb.values+.5;ee=np.hypot(q.mid_err.values,1e-4)*1440;E=q.cycle.values;s2=(q.eclipse.values==2)*1.
def prep(A,y,w):Q,_=np.linalg.qr(A*w[:,None]);Y=y*w;Y=Y-Q@(Q.T@Y);return Q,Y
def gain(Q,Y,B):
    B=B-Q@(Q.T@B);b=np.linalg.lstsq(B,Y,rcond=None)[0];return Y@Y-((Y-B@b)**2).sum(),b
wv=1/e;wt=1/ee;jit=.045;t=d.copy();t[:,0]-=57936.375;wp=1/np.hypot(d[:,4],jit)
def curves(P,v=v,ypos=d[:,3],yt=None,acc=1):
    yt=(te-61050.5728-3.205606*(E+s2/2))*1440 if yt is None else yt
    a=prep(np.ones((len(v),1)),v,wv);b=prep(base(t,acc),ypos,wp);c=prep(np.c_[np.ones(len(E)),E,s2],yt,wt);o=[]
    sn,cs=np.sin(d[:,1]),np.cos(d[:,1])
    for p in P:
        x=lambda T:2*np.pi*(T-57936.375)/p
        X=x(tv);g1,b1=gain(*a,np.c_[np.cos(X),np.sin(X)]*wv[:,None]);X=x(d[:,0]);g2,b2=gain(*b,np.c_[sn*np.cos(X),sn*np.sin(X),cs*np.cos(X),cs*np.sin(X)]*wp[:,None]);X=x(te);g3,b3=gain(*c,np.c_[np.cos(X),np.sin(X)]*wt[:,None])
        o.append((g1,g2,g3,np.hypot(*b1),np.linalg.norm(b2)/2**.5,np.hypot(*b3)))
    return np.array(o),(a[1]@a[1],b[1]@b[1],c[1]@c[1])
P=1/np.arange(1/1000,1/20,1/1900/6)
if __name__=='__main__':
    o,c=curves(P);print('chi2 without orbit',np.round(c,1),'n',len(v),len(d),len(E))
    for j,n in enumerate(('velocities','positions','times')):
        k=np.argsort(-o[:,j])[:14];print(n,[(round(P[i],1),round(o[i,j],1),round(o[i,3+j],3)) for i in k])
    k=np.argsort(-(o[:,0]+o[:,1]))[:15];print('vel+pos',[(round(P[i],1),*o[i].round(2)) for i in k])
    rng=np.random.default_rng(3);z=v/e
    def best(vv,ee):
        w=1/ee;A=prep(np.ones((len(vv),1)),vv,w);return max(gain(*A,np.c_[np.cos(X),np.sin(X)]*w[:,None])[0] for X in XX)
    XX=[2*np.pi*(tv-57936.375)/p for p in P];m0=np.average(v,weights=wv**2)
    a=[];b=[]
    for i in range(400):
        j=rng.permutation(24);a.append(best(v[j],e[j]));b.append(best(m0+e*rng.standard_normal(24),e))
    print('best real',o[:,0].max(),'shuffles as good',np.mean(np.array(a)>=o[:,0].max()),np.percentile(a,[50,90,99]).round(1),'pure noise',np.mean(np.array(b)>=o[:,0].max()),np.percentile(b,[50,90,99]).round(1))
