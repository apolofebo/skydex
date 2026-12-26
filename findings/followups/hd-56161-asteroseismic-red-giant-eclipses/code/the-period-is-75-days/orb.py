"""One orbit for the giant (velocity 1) and a free look at velocity 2."""
import numpy as np,pandas as pd
from scipy.optimize import least_squares
d=pd.read_csv('RvsEpochParametersDouble.csv').sort_values('obs_time_rv');t=d.obs_time_rv.values+55197.5+.5-57000+.5-.5   # BTJD-like: JD-2457000
t=d.obs_time_rv.values+2455197.5-2457000;v1,e1=d.radial_velocity_primary.values,d.radial_velocity_primary_error.values;v2,e2=d.radial_velocity_secondary.values,d.radial_velocity_secondary_error.values
def kep(M,e):
    M=np.mod(M,2*np.pi);E=M+e*np.sin(M)
    for _ in range(50):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def rv(t,P,T,e,w,K):E=kep(2*np.pi*(t-T)/P,e);f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return K*(np.cos(f+w)+e*np.cos(w))
if __name__=='__main__':
    print(len(t),d.rv_validity_flag_primary.all(),d.rv_validity_flag_secondary.all())
    def lsq(P,y,e,h=3):
        x=2*np.pi*t/P;A=np.array([np.ones(len(t))]+[f(k*x) for k in range(1,h+1) for f in(np.cos,np.sin)]).T/e[:,None];b=np.linalg.lstsq(A,y/e,rcond=None)[0];return ((y/e-A@b)**2).sum()
    for nm,y,e in(('v1',v1,e1),('v2',v2,e2)):
        P=1/np.arange(1/1500,1/3,1/2000/10);c=np.array([lsq(p,y,np.hypot(e,.5)) for p in P]);k=np.argsort(c);out=[]
        for i in k:
            if all(abs(1/P[i]-1/q[0])>1/2000 for q in out):out.append((P[i],c[i]))
            if len(out)>7:break
        print(nm,'const',round(lsq(1e9,y,np.hypot(e,.5),0),0),[(round(a,2),round(b,0)) for a,b in out])
    for P0 in(298.72,149.36,74.68):
        b=None
        for e0 in(.1,.4):
            for w0 in np.arange(0,6.3,.8):
                for T0 in np.arange(0,1,.12):
                    z=least_squares(lambda x:(rv(t,x[0],x[1],min(abs(x[2]),.95),x[3],x[4])+x[5]-v1)/np.hypot(e1,.3),[P0,T0*P0,e0,w0,30,18],x_scale=[1,10,.1,.5,5,5],max_nfev=60)
                    if b is None or z.cost<b.cost:b=z
        print(P0,'chi2',round(2*b.cost,1),b.x.round(4))
