"""Orbit of the giant, geometry of the eclipses, and the 35-year clock."""
import numpy as np,json
from orb2 import *
rng=np.random.default_rng(1)
def fit(i,x0=(74.655,43.5,.142,4.8,31.6,19.)):
    z=least_squares(lambda x:(rv(t[i],x[0],x[1],abs(x[2]),x[3],x[4])+x[5]-v1[i])/1.5,x0,x_scale=[.1,5,.1,.5,5,5],loss='soft_l1');return z.x
a=fit(np.arange(52));r=v1-fin(a)-a[5];grp=np.r_[0,np.cumsum(np.diff(t)>1)];n=grp.max()+1;print('groups',n,'rms %.2f'%r.std())
B=np.array([fit(np.concatenate([np.where(grp==g)[0] for g in rng.integers(0,n,n)])) for _ in range(400)]);sd=1.4826*np.median(abs(B-np.median(B,0)),0);print('P T e w K gamma',a.round(3),sd.round(3))
def conj(x,which):
    P,T,e,w=x[0],x[1],abs(x[2]),x[3];f=(np.pi/2 if which=='front' else 1.5*np.pi)-w;E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(f/2));return T+P*(E-e*np.sin(E))/2/np.pi
off=[(conj(b,'front')-conj(b,'back'))%b[0]/b[0] for b in B];print('other conjunction after eclipse, share of the orbit',np.percentile(off,[2.5,50,97.5]).round(3))
b0=[conj(b,'back')+b[0]*np.round((2207.925-conj(b,'back'))/b[0]) for b in B];print('eclipse of 2020 predicted from 2014-2020 velocities',np.percentile(b0,[2.5,50,97.5]).round(2),'seen 2207.93')
# same velocity in even and odd orbits?
ph=((t-a[1])/a[0]);c=np.floor(ph).astype(int);print('left over even/odd orbits %.2f %.2f'%(r[c%2==0].mean(),r[c%2==1].mean()),'mod 4',[round(r[c%4==k].mean(),2) for k in range(4)],'error',round(r.std()/13**.5,2))
f=1.0361e-7*a[4]**3*a[0]*(1-a[2]**2)**1.5;print('mass function %.4f'%f)
R=[]
for M1 in(1.2,1.4,1.7,2.0,2.5,3.0):
    m=1.
    for _ in range(100):m=(f*(M1+m)**2)**(1/3)
    aa=4.2083*a[0]**(2/3)*(M1+m)**(1/3);e=a[2];sp=aa*(1-e*e)/(1-e*np.sin(a[3]));sa=aa*(1-e*e)/(1+e*np.sin(a[3]));v=2*np.pi*aa/a[0]*(1-e*np.sin(a[3]))/(1-e*e)**.5;R.append((M1,round(m,2),round(aa,1),round(sp,1),round(sa,1),'half chord %.2f'%(v*20.4/24/2),'K2 %.1f'%(a[4]*M1/m)))
for x in R:print(x)
T=np.array([-8545.70,2207.92542,3701.64078,4299.08287]);N=np.array([-144,0,20,28]);p=(T[1]-T[0])/144;print('mean period 1991-2020 %.4f; 2020-2025 %.5f; 2025-2026 %.5f'%(p,(T[2]-T[1])/20,(T[3]-T[2])/8))
h=np.loadtxt('hip.csv',delimiter=',',skiprows=1);x=h[:,0]-17000;m=np.median(h[:,1])
q=(x-2207.925+37.34)%74.68-37.34
for w,nm in((0,'eclipse'),(36.7,'other conjunction')):
    k=abs((x-2207.925-w+37.34)%74.68-37.34)<1.2;print(nm,[(round(x[i],2),round(((x[i]-2207.925-w+37.34)%74.68-37.34),2),round((h[i,1]-m),3)) for i in np.where(k)[0]])
json.dump(dict(orbit=a.tolist(),err=sd.tolist(),f=f,rows=R),open('final.json','w'),default=float)
