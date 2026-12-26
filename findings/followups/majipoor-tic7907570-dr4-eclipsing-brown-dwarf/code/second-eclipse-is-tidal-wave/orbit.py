"""Orbit from the Gaia DR4 visits, circular and eccentric, with the transit clock."""
import numpy as np,pandas as pd,json
from scipy.optimize import least_squares
P,T0=1.9481411,2460705.770811;d=pd.read_csv('rv.csv');t=d.t.values+2455197.5-T0;v,e=d.v.values,d.e.values;rng=np.random.default_rng(4);O={}
def kep(M,ec):
    E=M+ec*np.sin(M)
    for _ in range(60):E=E-(E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
    return 2*np.arctan2((1+ec)**.5*np.sin(E/2),(1-ec)**.5*np.cos(E/2))
def rv(p,t):
    K,g,h,k=p;ec=min(.95,np.hypot(h,k));w=np.arctan2(k,h);f=np.pi/2-w;E=2*np.arctan2((1-ec)**.5*np.sin(f/2),(1+ec)**.5*np.cos(f/2));return g+K*(np.cos(kep(2*np.pi*t/P+E-ec*np.sin(E),ec)+w)+h)
def circ(v,ph0=0,jit=0):
    s=np.hypot(e,jit);A=np.stack([-np.sin(2*np.pi*(t/P-ph0)),np.ones(len(t))],1)/s[:,None];c=np.linalg.solve(A.T@A,A.T@(v/s));return c,np.linalg.inv(A.T@A)[0,0]**.5,((v/s-A@c)**2).sum()
def ecc(v):
    c=circ(v)[0];return min((least_squares(lambda p:(rv(p,t)-v)/e,[*c,a,b],bounds=([-60,-60,-.65,-.65],[60,90,.65,.65])) for a,b in((.05,0),(-.05,.05),(0,-.1))),key=lambda r:r.cost)
c,s,x=circ(v);r=ecc(v);cov=np.linalg.inv(r.jac.T@r.jac)**1;er=np.sqrt(np.diag(cov))
O['circular']=dict(K=c[0],err=s,gamma=c[1],chi2=x,dof=len(v)-2);O['eccentric']=dict(K=r.x[0],gamma=r.x[1],ecosw=(r.x[2],er[2]),esinw=(r.x[3],er[3]),e=float(np.hypot(*r.x[2:])),chi2=2*r.cost,dof=len(v)-4)
A=np.stack([np.sin(2*np.pi*t/P),np.cos(2*np.pi*t/P),np.ones(len(t))],1)/e[:,None];q=np.linalg.solve(A.T@A,A.T@(v/e));O['conjunction_offset_cycles']=float(np.angle(-q[0]-1j*q[1])/2/np.pi)
sim=[]
for _ in range(1000):
    y=circ(v)[0];y=y[1]-y[0]*np.sin(2*np.pi*t/P)+rng.normal(size=len(v))*e;z=ecc(y);sim.append((np.hypot(*z.x[2:]),circ(y)[2]-2*z.cost,z.x[2]))
sim=np.array(sim);O['sim_circular']=dict(median_e=float(np.median(sim[:,0])),share_e_as_high=float((sim[:,0]>=O['eccentric']['e']).mean()),share_gain_as_high=float((sim[:,1]>=x-2*r.cost).mean()))
G,MS,MJ=6.674e-11,1.98841e30,1.89813e27;K=c[0];f=P*86400*(K*1e3)**3/2/np.pi/G/MS
from scipy.optimize import brentq
O['mass_MJ']={m:brentq(lambda u:u**3/(m+u)**2-f,1e-4,2)*MS/MJ for m in(1.35,1.465,1.55)};O['mass_err_from_K']=O['mass_MJ'][1.465]*s/K
print(json.dumps(O,indent=1,default=float));json.dump(O,open('orbit.json','w'),indent=1,default=float)
