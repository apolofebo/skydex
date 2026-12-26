"""Tidal wave: a star stretched by a close companion brightens twice per orbit. TESS, dips removed, slow trends fitted at the same time; every other period as control."""
import numpy as np,json
P0,T0=3.0270769,3581.9188;O={}
def load(ap,gap=.3,edge=.5,knot=2.5):
    out=[]
    for s in(7,34,61,88,99):
        z=np.load(f's{s}.npz');t,f,bg=z['t'],z[ap],z['bg'];k=np.isfinite(f)&(bg<np.quantile(bg,.85));t,f=t[k],f[k];ph=((t-T0+P0/2)%P0-P0/2)*24;k=abs(ph)>1.4;t,f=t[k],f[k]
        b=np.floor(t*12);_,i=np.unique(b,return_inverse=True);n=np.bincount(i);m=np.array([np.median(f[i==j]) for j in range(len(n))]);t=np.bincount(i,t)/n;g=n>=.5*np.median(n);t,m=t[g],m[g]
        sg=np.concatenate([[0],np.cumsum(np.diff(t)>gap)]);
        for q in np.unique(sg):
            i=sg==q;a=t[i];y=m[i];c=(a>a[0]+edge)&(a<a[-1]-edge);a,y=a[c],y[c]
            if len(a)<30 or a[-1]-a[0]<4:continue
            y=y/np.median(y);nk=max(2,int(round((a[-1]-a[0])/knot))+1);kn=np.linspace(a[0],a[-1],nk);B=np.stack([np.interp(a,kn,np.eye(nk)[j]) for j in range(nk)],1);B=np.c_[B,((a-a.mean())/3)**2] if nk<4 else B
            r=y-B@np.linalg.lstsq(B,y,rcond=None)[0];sd=1.4826*np.median(abs(r));g=abs(r)<4*sd;a,y,B=a[g],y[g],B[g];Q,_=np.linalg.qr(B);out.append((s,a,y-Q@(Q.T@y),Q,sd))
    return out
def fit(D,P,hs=(1,2)):
    M=0;R=0
    for s,a,y,Q,sd in D:
        x=2*np.pi*(a-T0)/P;H=np.stack([g(h*x) for h in hs for g in(np.cos,np.sin)],1);H=H-Q@(Q.T@H);M=M+H.T@H/sd**2;R=R+H.T@y/sd**2
    C=np.linalg.inv(M);return C@R*1e3,np.sqrt(np.diag(C))*1e3
for ap in('ap1.0','ap1.6','psf'):
  for knot in(2.5,4.):
    D=load(ap,knot=knot);a,e=fit(D,P0);PC=np.r_[np.linspace(2.4,2.95,120),np.linspace(3.1,3.8,120)];C=np.array([fit(D,p)[0] for p in PC]);rs=(C**2).mean(0)**.5
    # signal recovery
    rec=[]
    for ph in np.arange(0,1,.125):
        E=[(s,q,(lambda r:r-Q@(Q.T@r))(y-1e-3*np.cos(4*np.pi*(q-T0)/P0-2*np.pi*ph)),Q,sd) for s,q,y,Q,sd in D];b=fit(E,P0)[0]-a;rec.append(np.hypot(b[2],b[3]))
    print(ap,knot,'segments',len(D),'cos1 sin1 cos2 sin2 ppt',a.round(2),'formal',e.round(2),'control rms',rs.round(2),'injected 1 ppt recovered',np.round(rec,2).min())
    for s in(7,34,61,88,99):
        q=[d for d in D if d[0]==s]
        if len(q):print('    s',s,fit(q,P0)[0].round(2))
    O[f'{ap} knot {knot}']=dict(coef=a.tolist(),formal=e.tolist(),control_rms=rs.tolist(),recovered=min(rec))
json.dump(O,open('tide.json','w'),indent=1)
