"""TIC 454244928: is the hint of motion robust? Valid and invalid visits, halves, leave-one-out, other periods. After vel.py."""
import numpy as np,pandas as pd,vel
r=pd.read_csv('targets.csv',dtype={'source_id':str}).set_index('id').loc['tic-454244928-01'];s,c=vel.load(vel.BINS[1]);N=vel.noise(c)
V=pd.read_csv('targets_rv.csv',dtype={'source_id':str});V=V[V.source_id==r.source_id].dropna(subset=['v']);T0=r['T0']-2455197.5;f=lambda d,P=r['P']:vel.mean(vel.post(d.t.values,d.v.values,d.e.values,r.rv,P,T0,N))
V['ph']=((V.t-T0)/r['P'])%1;print(V.sort_values('ph')[['t','ph','v','e','valid']].round(3).to_string())
print('all',f(V),'valid only',f(V[V.valid.astype(str).str.lower()=='true']),'invalid only',f(V[V.valid.astype(str).str.lower()!='true']))
L=np.array([f(V.drop(i)) for i in V.index]);print('leave one out',L.min(),L.max());a=V.t<V.t.median();print('halves',f(V[a]),f(V[~a]))
rng=np.random.default_rng(1);Q=np.array([f(V,p) for p in rng.uniform(1.2,3,150)]);print('other periods scatter',Q.std(),'share >= real',(Q>=f(V)).mean())
