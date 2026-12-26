"""Is the white dwarf steady within hours and days? Gaia visits, before and after the fade, against 48 stars of similar brightness on the same scans."""
import pandas as pd,numpy as np,json
from scipy.optimize import minimize_scalar
d=pd.read_csv('gaia_epoch.csv',dtype={'sid':str}).dropna(subset=['f']);W='4199728320364746240';N='4199728324662635904';O={}
d['s']=d.e/d.f*1.0857
def groups(q,gap=1.5):   # visits within the same few days: remove each group's own mean, so slow changes drop out
    g=np.r_[0,np.cumsum(np.diff(q.t.values)>gap)];return g
def ml(q,slow=False):
    m,s=q.m.values,q.s.values;g=groups(q);k=np.isin(g,[a for a in np.unique(g) if (g==a).sum()>1]);m,s,g=m[k],s[k],g[k]
    if len(m)<4:return np.nan,np.nan,0,0
    def nl(j):
        w=1/(s*s+j*j);t=0
        for a in np.unique(g):i=g==a;mu=(w[i]*m[i]).sum()/w[i].sum();t+=.5*(w[i]*(m[i]-mu)**2).sum()-.5*np.log(w[i]).sum()+.5*np.log(w[i].sum())
        return t
    J=np.linspace(0,.15,301);v=np.array([nl(j) for j in J]);c2=sum((((m[g==a]-np.average(m[g==a],weights=1/s[g==a]**2))/s[g==a])**2).sum() for a in np.unique(g));p=np.exp(v.min()-v);c=np.cumsum(p)/p.sum();return J[v.argmin()],v[0]-v.min(),c2/(len(m)-len(np.unique(g))),len(m),np.interp([.16,.84],c,J)
for nm,lo,hi in(('before',0,3020),('after',3100,4000)):
    R={}
    for sid,q in d.groupby('sid'):
        q=q[(q.t>lo)&(q.t<hi)&(q.s<.06)];R[sid]=ml(q)
    w=R[W];c=[R[s] for s in R if s!=W and R[s][3]>5];j=np.array([x[0] for x in c]);x2=np.array([x[2] for x in c]);print(nm,'WD excess %.3f gain %.1f chi %.2f n %d'%w[:4],w[4] if len(w)>4 else '','| neighbour',np.round(R[N][:4],3),'| controls',len(c),'median excess',np.median(j),'max',np.sort(j)[-4:],'chi median',np.median(x2),'max',np.sort(x2)[-3:].round(2));O[nm]=dict(wd=[float(x) for x in w[:4]],range=w[4].tolist(),neighbour=[float(x) for x in R[N][:4]],controls=len(c),control_median=float(np.median(j)),control_max=float(j.max()),control_chi_max=float(x2.max()),control_chi_median=float(np.median(x2)))
# pairs 1.8 h apart
w=d[(d.sid==W)&(d.s<.06)]
for nm,lo,hi in(('before',0,3020),('onset',3020,3100),('after',3100,4000)):
    def pr(q):
        t,m,s=q.t.values,q.m.values,q.s.values;i=np.where((np.diff(t)<.3))[0];return (m[i+1]-m[i])/np.hypot(s[i],s[i+1]),m[i+1]-m[i]
    z,dm=pr(w[(w.t>lo)&(w.t<hi)]);zc=np.concatenate([pr(q[(q.t>lo)&(q.t<hi)&(q.s<.06)])[0] for a,q in d.groupby('sid') if a!=W]);print(nm,'pairs',len(z),'WD largest sigma',abs(z).max().round(1),'step',dm[abs(z).argmax()].round(3),'rms sigma',np.sqrt((z**2).mean()).round(2),'controls rms',np.sqrt((zc**2).mean()).round(2),1.4826*np.median(abs(zc)).round(2),'share >4',np.mean(abs(zc)>4).round(4),len(zc));O['pairs '+nm]=dict(n=len(z),biggest=float(abs(z).max()),step=float(dm[abs(z).argmax()]),rms=float(np.sqrt((z**2).mean())),ctrl_rms=float(np.sqrt((zc**2).mean())),ctrl_over_4=float(np.mean(abs(zc)>=4)))
json.dump(O,open('quick.json','w'),indent=1)
