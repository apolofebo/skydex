"""Masses of the three stars from Gaia's single velocities (inner swing), the 420.8 d orbit and the eclipse delay."""
import numpy as np,pandas as pd
from scipy.optimize import least_squares
V=pd.read_csv('rv.csv');T=pd.read_csv('all_10_sector_spoc_timings.csv');t=V.t.values+2455197.5-2457000;y,er=V.v.values,V.e.values
P0,Pi=3315.427436892648,1.7870428509930838;C=299792.458
Po,To,e,w=420.80,936.875+62.93,.1535,np.radians(62.63)          # Gaia orbit of the light
def outer(t,P=Po,Tp=To,e=e):
    M=2*np.pi*(t-Tp)/P;E=M.copy()
    for _ in range(60):E=M+e*np.sin(E)
    return 2*np.arctan2((1+e)**.5*np.sin(E/2),(1-e)**.5*np.cos(E/2))
def ltt(t,A,w):v=outer(t);return A*(1-e*e)/(1+e*np.cos(v))*np.sin(v+w)/86400
g=T[T.inlier&(T.secondary==0)]
def delay(t):return np.interp(t%Po,*D)
# sign and phase of the delay come from the eclipse times themselves
A=[(o:=least_squares(lambda x:(g.obs_oc_s-x[0]-x[1]*(g.t_mid-3000)/1000-ltt(g.t_mid.values,x[2],x[3])*86400)/np.hypot(g.err_s,8),[0,0,270,w0],x_scale=[10,10,50,.3])) for w0 in(0,1.5,3,4.5)];o=min(A,key=lambda o:o.cost);AA,wt=o.x[2:];
if AA<0:AA,wt=-AA,wt+np.pi
if __name__=='__main__':print('eclipse delay: size %.1f s, angle %.0f deg (Gaia light orbit 63 or 243)'%(AA,np.degrees(wt)%360))
def model(x,t,out=True,sh=0):
    v=outer(t+sh);d=ltt(t,AA,wt);return x[0]-x[1]*np.sin(2*np.pi*(t-d-P0)/Pi)+(x[2]*(np.cos(v+wt)+e*np.cos(wt)) if out else 0)
def fit(out=True,sh=0,j=2.):
    return least_squares(lambda x:(y-model(x,t,out,sh))/np.hypot(er,j),[-30,87,14],x_scale=[5,5,5])
def comp(f,m):
    x=.5
    for _ in range(300):x=(f*(m+x)**2)**(1/3)
    return x
if __name__=='__main__':
    for out in(False,True):
        r=fit(out);J=r.jac[:,:3 if out else 2];c=np.sqrt(np.diag(np.linalg.inv(J.T@J)));res=y-model(r.x,t,out);print('outer' if out else 'inner only','chi2(2 km/s added) %.1f'%(2*r.cost),'x',r.x.round(2),'+-',c.round(2),'rms %.2f'%res.std())
    print('residuals',pd.Series(res).round(1).tolist())
    sc=res.std()/np.hypot(er,2).mean();K1,s1=r.x[1],c[1]*max(1,sc);K3,s3=r.x[2],c[2]*max(1,sc)
    print('expected outer speed from delay: %.2f km/s'%(2*np.pi*AA*C/(Po*86400*(1-e*e)**.5)))
    print('moved phases of the outer motion, chi2:',[round(2*fit(True,s*Po).cost,0) for s in np.arange(0,1,.1)])
    f1=1.0361e-7*K1**3*Pi;print('mass function pair %.4f'%f1)
    a=AA*C/1.495978707e8;print('pair orbit a sin i %.4f au'%a)
    for m1 in(1.4,1.5,1.6,1.7,1.8):
        m2=comp(f1/np.sin(np.radians(83.2))**3,m1);m12=m1+m2;f3=(a/np.sin(np.radians(76)))**3/(Po/365.25)**2;m3=comp(f3,m12);print('M1 %.2f M2 %.2f pair %.2f third %.2f'%(m1,m2,m12,m3))
    print('third star against total pair mass:',[(m,round(comp(f3,m),2)) for m in(2.4,2.6,2.8,3.0,3.1,3.2)])
    a=270.5*C/1.495978707e8
    for m1 in(1.4,1.6,1.8):
        m2=comp(f1/np.sin(np.radians(80.))**3,m1);f3=(a/np.sin(np.radians(76)))**3/(Po/365.25)**2;print('with the delay of the tilted model (270.5 s): M1 %.1f M2 %.2f third %.2f'%(m1,m2,comp(f3,m1+m2)))
