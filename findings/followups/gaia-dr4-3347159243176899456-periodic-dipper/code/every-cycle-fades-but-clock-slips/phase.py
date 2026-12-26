"""Phase of the fades month by month: ZTF nights and TESS cycles on one clock. TESS from the fit and from plain pixel sums. Which pixel holds the signal?"""
import numpy as np,json,pandas as pd
from per import load,nightly
from clock import ph
from tesspix import scene
C=json.load(open('clock.json'));P,t0=C['P'],C['t0'];w=lambda x:(x+.5)%1-.5;rng=np.random.default_rng(5);O=dict(tess=[],ztf=[],field=[])
for s in(6,33,44,45,71,72):
    z=np.load(f'l{s}.npz');t=z['t'];i=[n.endswith('899456') for n in z['near']].index(True);bg=z['bg'];ok=bg<np.median(bg)*1.6+20;b=np.floor(t/.0834);u=np.unique(b[ok]);T=np.array([t[ok&(b==k)].mean() for k in u]);B=lambda y:np.array([np.median(y[ok&(b==k)]) for k in u])
    fl=lambda y:y-np.polyval(np.polyfit((T-T.mean())/13,y,2),(T-T.mean())/13)
    y=fl(B(z['q'][i]));y2=fl(B(z['raw'].sum(0)-9*bg));cyc=np.floor((T-t0)/P);cu=np.unique(cyc)
    def boot(y):
        q=w(ph(T,-y,P)[0]-t0/P);e=[]
        for _ in range(300):
            k=np.concatenate([np.where(cyc==c)[0] for c in rng.choice(cu,len(cu))]);e.append(w(w(ph(T[k],-y[k],P)[0]-t0/P)-q))
        return q,np.std(e)
    a,e=boot(y);a2,e2=boot(y2);O['tess'].append([s,float(T.mean()),float(a),float(e),float(a2),float(e2)]);print('S%d phase %.3f +- %.3f  pixel sum %.3f +- %.3f'%(s,a,e,a2,e2))
    tt,F,X,Y,R,i0,G=scene('t',s,87.895899,15.050127)
    f=np.exp(2j*np.pi*tt/P);bb=np.median(F,(1,2));g=bb<np.percentile(bb,70);A=np.c_[f.real,f.imag,np.ones(len(tt)),tt-tt.mean(),bb][g];c=np.linalg.lstsq(A,F[g].reshape(g.sum(),-1),rcond=None)[0];qq=a+t0/P;amp=-(c[0]*np.cos(2*np.pi*qq)+c[1]*np.sin(2*np.pi*qq)).reshape(15,15)
    yy,xx=np.mgrid[:15,:15];m=(np.hypot(xx-X[i0],yy-Y[i0])<2.6);v=np.maximum(amp-0*amp,0)*m;cx,cy=(v*xx).sum()/v.sum(),(v*yy).sum()/v.sum();j=[list(G['source_id'].astype(str)).index(n) for n in('3347159341960850816','3347159238881958656')]
    O['field'].append([s,float(np.hypot(cx-X[i0],cy-Y[i0]))]+[float(np.hypot(cx-X[k],cy-Y[k])) for k in j]);print('    centre of the signal: %.2f px from the dipper, %.2f and %.2f from the two bright neighbours'%tuple(O['field'][-1][1:]))
n=nightly(load())
for lo in np.arange(1200,4100,60):
    x=n[(n.t>=lo)&(n.t<lo+60)]
    if len(x)<14:continue
    q=w(ph(x.t.values,x.r.values,P)[0]-t0/P);e=[]
    for _ in range(300):
        i=rng.integers(0,len(x),len(x));e.append(w(w(ph(x.t.values[i],x.r.values[i],P)[0]-t0/P)-q))
    O['ztf'].append([float(x.t.mean()),float(q),float(np.std(e)),len(x)]);print('ZTF %.0f %.3f +- %.3f n %d'%tuple(O['ztf'][-1]))
json.dump(O,open('phase.json','w'))
