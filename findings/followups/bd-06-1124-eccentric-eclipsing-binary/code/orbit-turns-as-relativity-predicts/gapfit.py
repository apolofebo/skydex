"""Simple check without the joint model: distance from each main eclipse to the next second one, sector by sector. Clock errors cancel."""
import numpy as np,json
P=6.516494
for col in('ap2.3','ap1.6','psf'):
    T=json.load(open(f'fit_{col}.json'))['times'];O=[]
    for s in(5,32,98,110):
        r={k:[] for k in(0,1)}
        for a,k,n,t,e in T:
            if a==s:r[k].append((t-P*n,n))
        a,b=[np.array([x[0] for x in r[k]]) for k in(0,1)];g=b.mean()-a.mean();e=np.hypot(a.std(ddof=1)/len(a)**.5,b.std(ddof=1)/len(b)**.5);y=np.mean([x[1] for k in(0,1) for x in r[k]])*P/365.25;O.append([s,y,g,max(e,3/86400),a.std(ddof=1)*86400,b.std(ddof=1)*86400])
    O=np.array(O);A=np.c_[np.ones(4),O[:,1]];w=1/O[:,3];C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]));q=C@((A*w[:,None]).T@(O[:,2]*w));c=((O[:,2]-A@q)*w)
    print(col,'gaps (d)',O[:,2].round(5),'+- s',(O[:,3]*86400).round(1),'scatter s',O[:,4:].round(1).tolist(),'growth %.1f +- %.1f s/yr'%(q[1]*86400,C[1,1]**.5*86400),'line chi2 %.1f of 2'%(c@c),'flat chi2 %.0f of 3'%(((O[:,2]-np.average(O[:,2],weights=w**2))*w)**2).sum())
    if col=='ap2.3':json.dump(dict(rows=O.tolist(),line=q.tolist()),open('gaps.json','w'))
