"""Map JPL's 2009 covariance into the 2026 state. Use BCRS states throughout."""
from pathlib import Path
import json,pandas as pd,numpy as np
from jplephem.spk import SPK
from test_orbits import GM,ROT,start,axis
J=json.load(open('sbdb.json'))['orbit']
P=J['covariance']
T=float(P['epoch'])
T1=float(J['epoch'])
mean={v['name']:float(v['value']) for v in P['elements']}
mean=np.array([mean[k] for k in ['e','q','tp','om','w','i']])
L=np.linalg.cholesky(np.array(P['data'],float))
def proj(deltas):
    e,q,tp,O,w,i=(mean+deltas@L.T).T
    a=q/(1-e)
    M=(T-tp)*np.sqrt(GM[0]/a**3)*180/np.pi
    df=pd.DataFrame(dict(a=a,e=e,M=M,w=w,Om=O,inc=i))
    eph=SPK.open('de440s.bsp')
    def sun(t):
        return np.array(eph[0,10].compute_and_differentiate(t)).reshape(2,3)/149597870.7
    def equat(z):
        return ((z.reshape(-1,3)@ROT).reshape(-1,6))
    s=equat(start(df))+(sun(T)-sun(T1)).flatten()
    x,v=s[:,:3],s[:,3:]
    g=np.linspace(T,T1,2*int(np.ceil((T1-T)/5))+1)
    planets=np.stack([eph[0,k].compute(g).T/149597870.7 for k in [10,1,2,3,4,5,6,7,8]],axis=1)
    def acc(x,t):
        r=planets[t]-x[:,None,:]
        return (r*(GM/np.sum(r*r,axis=-1)**1.5)[:,:,None]).sum(1)
    for j in range(0,len(g)-1,2):
        h=g[j+2]-g[j]
        a=acc(x,j)
        b=acc(x+v*h/2,j+1)
        c=acc(x+v*h/2+h*h*a/4,j+1)
        d=acc(x+v*h+h*h*b/2,j+2)
        x=x+h*v+(a+b+c)*(h*h/6)
        v=v+(a+2*b+2*c+d)*(h/6)
    return np.c_[x,v]
if __name__=='__main__':
    import orbit as o
    s0=o.z['seed']
    basis=np.eye(6)*.01
    s=proj(np.vstack([np.zeros(6),basis,-basis]))
    D=(s[1:7]-s[7:])/.02
    p=np.stack([o.res(s0+z)-o.res(s0-z) for z in D],axis=-1)*.5
    print('raw integration minus catalog',s[0]-s0,'d predicted', (o.res(s[0])-o.res(s0))[[0,49,50,-1]])
    print('cov pred stdev',np.sqrt((p**2).sum(axis=-1))[[0,49,50,-1]])
    print('bary a',axis(s[:1]),axis(s0[None,:]), np.linalg.norm((axis(s0+D)-axis(s0-D))/2))
    np.savetxt('state_derivatives.csv',D,delimiter=',',fmt='%.15g')
    np.save('p.npy',p)
