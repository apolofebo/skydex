"""Orbit of BD+01 254 from 29 Gaia DR4 visit velocities; compared with the eclipse clock."""
import numpy as np,pandas as pd,json
from scipy.optimize import least_squares
d=pd.read_csv('rv.csv');P0=3.236933;t=d.t.values+2455197.5-2457431.5514;v,e=d.v.values,d.e.values;E0=0.;out={}
rng=np.random.default_rng(3)
# 1. period search with velocities only (sine)
def chis(P,v,e):
    a=2*np.pi*(t-t.mean())/P;A=np.stack([np.ones(len(t)),np.cos(a),np.sin(a)],1)/e[:,None];c,*_=np.linalg.lstsq(A,v/e,rcond=None);return ((v/e-A@c)**2).sum()
F=np.arange(.02,2.0,1/(t.max()-t.min())/12);J=np.hypot(e,1.5)
C=np.array([chis(1/f,v,J) for f in F]);i=np.argsort(C)[:40];pk=[]
for k in i:
    if all(abs(F[k]-q[0])>.003 for q in pk):pk.append((F[k],1/F[k],C[k]))
print('best velocity-only periods',[(round(p[1],4),round(p[2],1)) for p in pk[:5]],'flat',((v-np.average(v,weights=1/J**2))**2/J**2).sum())
sh=[min(chis(1/f,v[p],J[p]) for f in F[::1]) for p in (rng.permutation(len(v)) for _ in range(20))];print('shuffled best chi2 min',min(sh))
out['period_search']=dict(best=pk[:3],shuffled_min=min(sh))
# 2. Kepler fits
def kep(M,ec):
    E=M+ec*np.sin(M)
    for _ in range(50):E=E-(E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
    return 2*np.arctan2((1+ec)**.5*np.sin(E/2),(1-ec)**.5*np.cos(E/2))
def rv(p,t):
    P,tc,K,g,h,k=p;ec=np.hypot(h,k);w=np.arctan2(k,h)   # h=e cos w, k=e sin w, tc=conjunction, companion in front
    f=np.pi/2-w;E=2*np.arctan2((1-ec)**.5*np.sin(f/2),(1+ec)**.5*np.cos(f/2));M0=E-ec*np.sin(E)
    return g+K*(np.cos(kep(2*np.pi*(t-tc)/P+M0,ec)+w)+h)
def fit(v,j,circ=False,p0=None):
    s=np.hypot(e,j);x0=np.array(p0 if p0 is not None else [P0,E0,65,-10,0,0]);sc=np.array([1e-4,.02,1,1,.01,.01]);n=4 if circ else 6
    f=lambda q:(rv(np.r_[q*sc[:n]+x0[:n],np.zeros(6-n)],t)-v)/s
    r=least_squares(f,np.full(n,.1),diff_step=1e-3);cov=np.linalg.inv(r.jac.T@r.jac);return r.x*sc[:n]+x0[:n],np.sqrt(np.diag(cov))*sc[:n],2*r.cost
for nm,c in(('circular',True),('eccentric',False)):
    j=0
    for _ in range(60):
        p,s,x=fit(v,j,c);n=len(v)-len(p)
        if x<n and j==0:break
        j=max(0,j*(x/n)**.5 if j else .5)
        if abs(x/n-1)<.01:break
    p0,s0,x0=fit(v,0,c);print(nm,'chi2 no jitter',round(x0,1),'jitter',round(j,2),'chi2',round(x,1),'dof',n);print('  P tc K g h k',np.round(p,6),np.round(s,6));cyc=round((p[1]-E0)/P0)
    print('  conjunction minus eclipse (min)',(p[1]-E0-cyc*P0)*1440,'+-',s[1]*1440)
    out[nm]=dict(P=(p[0],s[0]),tc=(p[1],s[1]),K=(p[2],s[2]),gamma=(p[3],s[3]),h=(p[4],s[4]) if not c else None,k=(p[5],s[5]) if not c else None,jitter=j,chi2_nojit=x0,dof=n,offset_min=(p[1]-E0)*1440,offset_err=s[1]*1440)
    q=np.r_[p,np.zeros(6-len(p))];d['res_'+nm]=v-rv(q,t)
d['phase']=((t-E0)/P0+.5)%1-.5;d.to_csv('rv_phase.csv',index=False);print(d.drop(columns='source_id').round(3).to_string())
K,P=out['circular']['K'][0],P0;G=6.674e-11;fm=P*86400*(K*1e3)**3/2/np.pi/G/1.98841e30;print('mass function',fm)
from scipy.optimize import brentq
for M1 in(1.0,1.1,1.19,1.3,1.4):print(M1,'Mmin',brentq(lambda m:m**3/(M1+m)**2-fm,.01,9))
json.dump(out,open('orbit.json','w'),indent=1,default=float)
