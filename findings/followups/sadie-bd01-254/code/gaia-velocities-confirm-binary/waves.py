"""Tide, boosting and reflection outside the eclipses, with the same fit at other periods as control."""
import numpy as np,json
from eclipses import load,P
L=load();out={}
def f(t,y,Q,mask,deg):
    a=2*np.pi*t/Q;k=mask;b=np.floor((t-t[0])/7.0);cols=[]
    seg=np.cumsum(np.r_[0,np.diff(t)>.7])
    for s in np.unique(seg):
        w=seg==s
        if w.sum()<30:k=k&~w;continue
        x=np.zeros(len(t));x[w]=2*(t[w]-t[w].min())/np.ptp(t[w])-1
        n=max(1,int(round(np.ptp(t[w])/deg)));cols+=[np.where(w,np.polynomial.legendre.Legendre.basis(j)(x),0) for j in range(n+1)]
    A=np.stack([np.sin(a),np.cos(a),np.sin(2*a),np.cos(2*a)]+cols,1);k=k.copy()
    for _ in range(4):
        c=np.linalg.lstsq(A[k],y[k],rcond=None)[0];r=y-A@c;s=1.4826*np.median(abs(r[k]));k&=abs(r)<4*s
    return 1e6*c[:4],1e6*s
for nm,(t,y) in L.items():
    m=(abs((t/P*2+.5)%1-.5)*P/2>.085)
    for deg in(4.,6.):
        c,s=f(t,y,P,m,deg);C=np.array([f(t,y,Q,m,deg)[0] for Q in np.r_[np.linspace(2.4,2.95,12),np.linspace(3.55,4.6,12)]])
        out[f'{nm}_{deg:.0f}']=dict(sin1=c[0],cos1=c[1],sin2=c[2],cos2=c[3],control_scatter=C.std(0).tolist());print(nm,deg,'sin1 cos1 sin2 cos2',np.round(c),'controls rms',np.round((C**2).mean(0)**.5),'noise',round(s))
json.dump(out,open('waves.json','w'),indent=1,default=float)
