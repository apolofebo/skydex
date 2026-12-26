"""Velocity amplitude K of TIC 138825562 at the transit period and phase, from noisy Gaia DR4 visit velocities.
The noise model (narrow part, wide part, flat outliers) is learned from comparison stars of the same magnitude; the method is then tested on those stars, with and without an added orbit."""
import numpy as np,pandas as pd,json
from scipy.optimize import minimize
P,T0=2.8513392,2459174.4639-2455197.5
C=pd.read_csv('control_rv.csv',dtype={'source_id':str}).dropna(subset=['radial_velocity']);S=pd.read_csv('control_stars.csv',dtype={'source_id':str}).set_index('source_id')
q=S[(S.radial_velocity_error<4)&(S.rv_nb_transits.between(25,55))&(S.radial_velocity.abs()<150)];C=C[C.source_id.isin(q.index)];C['r']=C.radial_velocity-C.source_id.map(q.radial_velocity)
r,e=C.r.values,C.radial_velocity_error.values;print('control stars',C.source_id.nunique(),'visits',len(C))
B=np.array([0,9,12,16,22,1e4])      # noise fitted separately for five ranges of the quoted error
def pdf(r,e,p):
    f1,f2=p[0],p[1];s1,s2=p[2]*e,p[3]*e;g=lambda s:np.exp(-.5*(r/s)**2)/s/2.5066;return f1*g(s1)+f2*g(s2)+(1-f1-f2)/2000
PAR=[]
def tr(x):a=np.exp(x[:2]);d=1+a.sum();return a[0]/d,a[1]/d,np.exp(x[2]),np.exp(x[2])+np.exp(x[3])
for lo,hi in zip(B[:-1],B[1:]):
    k=(e>=lo)&(e<hi);o=min((minimize(lambda x:-np.log(pdf(r[k],e[k],tr(x))).sum(),x0,method='Nelder-Mead',options=dict(maxiter=4000)) for x0 in([1,0,0,1],[0,0,.3,.5])),key=lambda z:z.fun);PAR.append(tr(o.x));print(f'quoted error {lo}-{hi}: n={k.sum()} narrow {PAR[-1][0]:.2f} (x{PAR[-1][2]:.2f}) wide {PAR[-1][1]:.2f} (x{PAR[-1][3]:.2f})')
PAR=np.array(PAR);KG=np.arange(-80,80.1,1.);GG=np.arange(-50,50.1,1.)
def post(t,v,e,g0,P=P,T0=T0,K0=0.):
    s=-np.sin(2*np.pi*(t-T0)/P);v=v+K0*s;p=PAR[np.digitize(e,B)-1].T[:,:,None,None];x=(v-g0)[:,None,None]-GG[None,:,None]-KG[None,None,:]*s[:,None,None]
    L=np.log(pdf(x,e[:,None,None],p)).sum(0);k=np.exp(L-L.max()).sum(0);return k/k.sum()
def summ(k):
    m=(k*KG).sum();u=KG>=0;c=np.cumsum(k[u])/k[u].sum();return dict(K=float(m),sd=float((k*(KG-m)**2).sum()**.5),up95=float(KG[u][np.searchsorted(c,.95)]),up99=float(KG[u][np.searchsorted(c,.99)]),odds_0_vs_16=float(k[KG==0][0]/k[KG==16][0]))
if __name__=='__main__':
    O={'noise':PAR.tolist(),'n_control_stars':int(C.source_id.nunique())};R=np.genfromtxt('rv.csv',delimiter=',',skip_header=1)[:,:3];R=R[np.isfinite(R[:,1])];t,v,er=R.T;k=post(t,v,er,-18.);O['target']=dict(n=len(t),near=int((abs(v+18)<100).sum()),**summ(k));print('target',O['target'])
    pd.DataFrame(dict(K=KG,chance=k)).to_csv('k_chance.csv',index=False)
    rng=np.random.default_rng(3);ids=C.source_id.unique();ph=rng.uniform(0,P,len(ids));T={}
    for K0 in(0,16):
        T[K0]=pd.DataFrame([summ(post(c.obs_time_rv.values,c.radial_velocity.values,c.radial_velocity_error.values,q.radial_velocity[i],T0=T0+a,K0=K0)) for (i,a) in zip(ids,ph) for c in [C[C.source_id==i]]],index=ids);z=T[K0];O[f'controls_K{K0}']=dict(mean=float(z.K.mean()),median=float(z.K.median()),scatter=float(z.K.std()),robust=float(1.4826*(z.K-z.K.median()).abs().median()),typical_sd=float(z.sd.median()),share_with_up95_at_or_below_target=float((z.up95<=O['target']['up95']).mean()),share_K_at_or_below_target=float((z.K<=O['target']['K']).mean()),odds_at_least_target=float((z.odds_0_vs_16>=O['target']['odds_0_vs_16']).mean()));print(K0,O[f'controls_K{K0}'])
    pd.concat([T[0][['K','sd']].add_suffix('_plain'),T[16][['K','sd']].add_suffix('_with_16')],axis=1).round(2).to_csv('control_K.csv');json.dump(O,open('vel.json','w'),indent=1)
