"""Planted third stars: how often do the two tests see them? Each planted case is tested against the other cases, not against itself."""
import numpy as np,json,joint as J
from data import pair
rng=np.random.default_rng(9);O={}
q=json.load(open('times.json'))['ap1.6'];e=np.array(q['e']);k=np.array(q['n']);C=np.diag(e**2+1.5**2)+1e4+.0025*np.outer(k-k.mean(),k-k.mean());Ci=np.linalg.inv(C);ll=lambda d:-.5*np.einsum('...i,ij,...j->...',d,Ci,d)
for lo,hi in J.W:
    n='%d'%round((lo+hi)/2);F=np.loadtxt(f'shifts_{n}.csv',delimiter=',');b=[]
    for i in rng.choice(len(F),200):
        y=F[i]+rng.normal(0,np.hypot(e,1.5));l=ll(y-np.delete(F,i,0));b.append(np.logaddexp.reduce(l)-np.log(len(l))-ll(y))
    b=np.array(b);z=[]
    for _ in range(200):
        y=rng.normal(0,np.hypot(e,1.5));l=ll(y-F);z.append(np.logaddexp.reduce(l)-np.log(len(l))-ll(y))
    O[n]=dict(times_planted=np.percentile(b,[5,16,50]).round(2).tolist(),times_steady=np.percentile(z,[50,84,95]).round(2).tolist())
    # velocities
    LW=[];OO=[]
    for P in rng.uniform(lo,hi,40):
        l,o,K,ap,ci,ee=J.orbits(P,250,rng,.04);LW.append(np.repeat(l,8));OO.append(np.concatenate([o,-o],1).reshape(-1,len(J.vr)))
    LW=np.concatenate(LW);OO=np.concatenate(OO);w=np.exp(LW-LW.max());w/=w.sum();pk=rng.choice(len(w),(40,),p=w);r=dict(planted=[],none=[])
    for i in pk:
        for nm,a in(('planted',1),('none',0)):
            y=20+62*J.I[:,1]+a*OO[i]+rng.normal(0,np.hypot(J.ve,8));L=J.rvlike(y,OO);r0=J.rvlike(y,np.zeros((1,len(y))))[0];r[nm].append(np.log(w@np.exp(L-r0)))
    O[n]['velocity_planted']=np.percentile(r['planted'],[5,16,50]).round(2).tolist();O[n]['velocity_none']=np.percentile(r['none'],[50,84,95]).round(2).tolist();print(n,O[n],flush=True)
json.dump(O,open('plant.json','w'))
