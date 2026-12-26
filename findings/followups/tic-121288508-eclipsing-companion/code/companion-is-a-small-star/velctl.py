"""Random periods as control for the Gaia visits: same model, same freedom (dip clock fixed, K>=0)."""
import numpy as np,json,vel2 as V
from multiprocessing import Pool
rng=np.random.default_rng(7);PP=np.exp(rng.uniform(np.log(1.2),np.log(30),1000));AL=np.ones(25,bool);va=V.d.valid.values
def one(p):
    r=[]
    for m in(va,~va,AL):
        l=V.L(p,V.T,V.v[m],V.e[m],V.t[m]);k=V.K>=0;r+=[l[k].max()-l[V.K==0].max()]
    return r
if __name__=='__main__':
    r0=one(V.P)
    with Pool(5) as q:r=np.array(q.map(one,PP,chunksize=10))
    O={n:dict(gain=float(r0[i]),share=float((r[:,i]>=r0[i]).mean())) for i,n in enumerate(['valid','flagged','all'])};O['both_halves']=float(((r[:,0]>=r0[0])&(r[:,1]>=r0[1])).mean());O['n']=len(PP);print(O);json.dump(O,open('velctl.json','w'),indent=1)
