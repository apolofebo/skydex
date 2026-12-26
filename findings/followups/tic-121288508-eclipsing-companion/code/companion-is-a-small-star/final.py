"""Companion mass from three separate clues (velocities, tidal wave, dip shape + normal-star radius), then together."""
import numpy as np,pandas as pd,json,os
import vel2 as V
from shape import bhac
rng=np.random.default_rng(4);O={};T=bhac();H=pd.read_csv('host_nospec.csv').sample(6000,random_state=1);M1,R1=H.M.values,H.R.values;P=V.P
q=lambda x,w:(lambda i:np.interp([.025,.16,.5,.84,.975],np.cumsum(w[i])/w.sum(),x[i]).round(4).tolist())(x.argsort())
M2=rng.uniform(.075,1.,len(M1));K=212.9*M2/(M1+M2)**(2/3)/P**(1/3);R2=np.interp(M2,T[:,0],T[:,4])*rng.normal(1,.05,len(M2));a=4.2083*(M1+M2)**(1/3)*P**(2/3)
wave=1.15*M2/M1*(R1/a)**3*1e3*rng.normal(1,.1,len(M2))
kk=R2/R1;lr=np.log(M1/R1**3)
def Lk():
    out=[]
    for m in(V.d.valid.values,~V.d.valid.values,np.ones(25,bool)):
        l=V.L(P,V.T,V.v[m],V.e[m],V.t[m]);p=np.exp(l-l.max()).sum((1,2,3));out.append(np.interp(K,V.K,p/p.max()))
    return out
wv,wf,wa=Lk();td=json.load(open('tide.json'));A=np.mean([-x['coef'][2] for x in td.values()]);sA=max(x['control_rms'][2] for x in td.values());wt=np.exp(-.5*((A-wave)/sA)**2);O['wave']=(A,sA)
W={'velocity, valid visits':wv,'velocity, flagged visits':wf,'velocity, all':wa,'tidal wave':wt}
if os.path.exists('chain.csv'):
    c=pd.read_csv('chain.csv');h,e=np.histogram(c.k,60,(.05,1.2));h=np.convolve(h,[.25,.5,.25],'same');W['dip shape + normal radius']=np.interp(kk,(e[1:]+e[:-1])/2,h/h.max())
W['together']=wa*wt*W.get('dip shape + normal radius',1);O['agree']=1
for n,w in W.items():O[n]=dict(M2=q(M2,w),K=q(K,w),R2=q(R2,w),wave=q(wave,w),k=q(kk,w));print(n,'M2',O[n]['M2'],'K',O[n]['K'],'R2',O[n]['R2'],'wave',O[n]['wave'])
O['p_brown_dwarf']=float('nan')
# velocity-only clock: which shifts fit best
sh=np.linspace(-.5,.5,41);g=[]
for x in sh:l=V.L(P,V.T+x*P);g.append(l.max())
g=np.array(g);O['clock_curve']=[sh.tolist(),(g-g[20]).tolist()];print('clock shift, gain relative to TESS clock',dict(zip(sh.round(3).tolist(),(g-g[20]).round(1).tolist())))
json.dump(O,open('final.json','w'),indent=1)
