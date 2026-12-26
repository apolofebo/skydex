"""Speed K of each candidate's star along the transit orbit, from noisy Gaia DR4 visit velocities.
Noise (narrow part, wide part, flat outliers; by quoted error) is learned from comparison stars of the same brightness. The same fit is run on those stars at each candidate's period and random phases. -> vel_results.csv, k_curves.csv, control_K.csv"""
import numpy as np,pandas as pd,json,sys
from scipy.optimize import minimize
from concurrent.futures import ProcessPoolExecutor
KG=np.arange(-80,80.1,1.);GG=np.arange(-50,50.1,1.);G_J=1047.57
BINS=((12.5,13.1),(13.1,13.5),(13.5,13.97));EDGE=np.array([0,5,7,9,12,16,22,1e4])
def pdf(r,e,p):
    g=lambda s:np.exp(-.5*(r/s)**2)/s/2.5066;return p[0]*g(p[2]*e)+p[1]*g(p[3]*e)+(1-p[0]-p[1])/2000
def tr(x):a=np.exp(x[:2]);d=1+a.sum();return a[0]/d,a[1]/d,np.exp(x[2]),np.exp(x[2])+np.exp(x[3])
def load(b):
    s=pd.read_csv(f'cs_{b[0]}.csv',dtype={'source_id':str}).set_index('source_id');s=s[(s.radial_velocity_error<1.5*s.radial_velocity_error.median())&s.rv_nb_transits.between(22,70)&(s.radial_velocity.abs()<150)]
    c=pd.read_csv(f'crv_{b[0]}.csv',dtype={'source_id':str});c=c[c.source_id.isin(s.index)].copy();c['r']=c.v-c.source_id.map(s.radial_velocity);return s,c
def noise(c):
    r,e=c.r.values,c.e.values;P=[]
    for lo,hi in zip(EDGE[:-1],EDGE[1:]):
        k=(e>=lo)&(e<hi)
        if k.sum()<150:P.append(None);continue
        o=min((minimize(lambda x:-np.log(pdf(r[k],e[k],tr(x))).sum(),x0,method='Nelder-Mead',options=dict(maxiter=4000)) for x0 in([1,0,0,1],[0,0,.3,.5])),key=lambda z:z.fun);P.append(tr(o.x))
    for i in range(len(P)):    # few visits in a range: take the nearest filled one
        if P[i] is None:P[i]=P[min((j for j in range(len(P)) if isinstance(P[j],tuple)),key=lambda j:abs(j-i))]
    return np.array(P)
def post(t,v,e,g0,P,T0,N):
    s=-np.sin(2*np.pi*(t-T0)/P);p=N[np.digitize(e,EDGE)-1].T[:,:,None,None];x=(v-g0)[:,None,None]-GG[None,:,None]-KG[None,None,:]*s[:,None,None]
    L=np.log(pdf(x,e[:,None,None],p)).sum(0);k=np.exp(L-L.max()).sum(0);return k/k.sum()
mean=lambda k:float((k*KG).sum())
def m_of(K,M,P):
    m=.01
    for _ in range(100):m=K*(P*(M+m)**2)**(1/3)/212.9
    return m*G_J
def one(a):
    r,seed=a;b=min(BINS,key=lambda q:abs(np.clip(r.grvs,*q)-r.grvs));s,c=load(b);N=noise(c);T0=r['T0']-2455197.5;V=pd.read_csv('targets_rv.csv',dtype={'source_id':str});V=V[(V.source_id==r.source_id)].dropna(subset=['v'])
    k=post(V.t.values,V.v.values,V.e.values,r.rv,r['P'],T0,N);u=KG>=0;cu=np.cumsum(k[u])/k[u].sum();Kt=mean(k);sd=float((k*(KG-Kt)**2).sum()**.5);rng=np.random.default_rng(seed)
    C=np.array([mean(post(d.t.values,d.v.values,d.e.values,s.radial_velocity[i],r['P'],T0+rng.uniform(0,r['P']),N)) for i,d in c.groupby('source_id')])
    K1=212.9*.1/(r.mass_flame+.1)**(2/3)/r['P']**(1/3);f=lambda K:float((C<=Kt-K).mean());g=np.arange(0,120,.25);emp=lambda q:float(g[np.argmax([f(x)<=q for x in g])])
    up95,up99=float(KG[u][np.searchsorted(cu,.95)]),float(KG[u][np.searchsorted(cu,.99)]);e95,e99=emp(.05),emp(.01)
    o=dict(id=r.id,visits=len(V),valid=int((V.valid.astype(str).str.lower()=='true').sum()),K=Kt,sd=sd,control_scatter=float(C.std()),control_robust=float(1.4826*np.median(abs(C-np.median(C)))),n_controls=len(C),K_if_0p1=K1,controls_as_low_if_0p1=f(K1),controls_as_high=float((C>=Kt).mean()),odds_0_vs_0p1=float(k[KG==0][0]/np.interp(K1,KG,k)),up95=max(up95,e95),up99=max(up99,e99),MJ95=m_of(max(up95,e95),r.mass_flame,r['P']),MJ99=m_of(max(up99,e99),r.mass_flame,r['P']))
    return o,k,C
if __name__=='__main__':
    d=pd.read_csv('targets.csv',dtype={'source_id':str});d=d[d.grvs<13.95]
    with ProcessPoolExecutor(8) as ex:R=list(ex.map(one,[(r,i) for i,(_,r) in enumerate(d.iterrows())]))
    o=pd.DataFrame([x[0] for x in R]);o.round(3).to_csv('vel_results.csv',index=False);pd.DataFrame({'K':KG,**{x[0]['id']:x[1] for x in R}}).to_csv('k_curves.csv',index=False);pd.DataFrame({x[0]['id']:pd.Series(x[2]) for x in R}).round(2).to_csv('control_K.csv',index=False)
    pd.set_option('display.width',260);print(o.round(3).to_string())
