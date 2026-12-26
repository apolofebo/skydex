"""Velocities of the lines against the eclipse clock, masses, light of the third star, and the in-eclipse shift."""
import numpy as np,pandas as pd,json
from orb import rv
rng=np.random.default_rng(5);R=json.load(open('recount_summary.json'));P,Tp,e0,w=R['p_out_d'],R['tp_j20175']+936.875,R['e_out'],np.radians(R['omega_deg'])
d=pd.read_csv('rv.csv');d=d[d.valid.astype(str).str.lower()=='true'];t=d.t.values+2455197.5-2457000;v=d.v.values;e=np.hypot(d.e.values,5.5);Pi=2.9294
def fit(t,v,e,sh=0,Pin=Pi):
    A=np.array([np.ones(len(t)),np.cos(2*np.pi*t/Pin),np.sin(2*np.pi*t/Pin),rv(t+sh,P,Tp,e0,w,1.)]).T/e[:,None];b=np.linalg.lstsq(A,v/e,rcond=None)[0];return b,((v/e-A@b)**2).sum()
b,c=fit(t,v,e);print('outer speed of the lines %.1f, chi2 %.1f, n %d'%(b[3],c,len(t)),'inner',np.hypot(b[1],b[2]).round(1))
g=np.r_[0,np.cumsum(np.diff(t)>1)];n=g.max()+1;B=[]
for _ in range(3000):
    i=np.concatenate([np.where(g==q)[0] for q in rng.integers(0,n,n)]);B.append(fit(t[i],v[i],e[i])[0][3])
B=np.array(B);print('groups',n,'bootstrap',np.percentile(B,[2.5,16,50,84,97.5]).round(1),'negative',(B<0).mean())
for Pn in(2.9294,1.4647):print('inner period',Pn,'chi2',fit(t,v,e,0,Pn)[1].round(1))
sh=np.arange(-760,760,10.);x=[fit(t,v,e,s) for s in sh];i=np.argmin([q[1] if q[0][3]>0 else 1e9 for q in x]);print('best shift of the outer orbit (d)',sh[i],'chi2',x[i][1].round(1),'range',sh[[q[1]<x[i][1]+1 and q[0][3]>0 for q in x]][[0,-1]])
m=4000;K3=rng.choice(B[B>5],m);A=rng.normal(697.5,14.3,m);si=np.sin(np.radians(rng.normal(106.97,.92,m)));a12=A/499.005/si;a3=K3*P*86400*np.sqrt(1-e0**2)/2/np.pi/1.495979e8/si;ar=a12+a3;M=ar**3/(P/365.25)**2;F=a12/ar;M3=M*F;a0=rng.normal(1.0202,.0141,m)/rng.normal(1.5389+.04,.02,m)
pc=lambda q:np.percentile(q,[16,50,84]).round(3)
print('pair speed',pc(A*299792.458*2*np.pi/P/86400));print('mass ratio pair/third',pc(1/F-1),'total',pc(M),'third',pc(M3),'pair',pc(M-M3));f1,f2=F+a0/ar,F-a0/ar;print('light of the third star: solution 1',pc(f1),'solution 2',pc(f2));print('shift coefficient expected 1',pc(f1/(f1-F)),'2',pc(f2/(f2-F)))
# entry: M12 fixed to 3.279
print('entry predicts lines speed if third star',(10.24*3.279/1.626))
from pos2 import go,used,k as K_
import pos2
c0=[go(used,j) for j in(.02,.03,.05)];print('measured',[(round(q[0],2),round(q[1],2),round(q[2],1)) for q in c0]);s=np.array([go(rng.permutation(used))[0] for _ in range(5000)]);print('shuffled as high',(s>=c0[2][0]).sum(),'of 5000; sd %.2f'%s.std())
for i in np.where(used>.005)[0]:
    q=used.copy();mk=np.ones(len(used),bool);mk[i]=False;print('without',round(pos2.tt[i]),go(q,.05,mask=mk)[0].round(2))
