"""My times against orbits: masses from the clock, and the same fit with the outer orbit moved in phase or changed in period."""
import numpy as np
from clock import *
from predict import g
K,Po,e,w,T=[g[k] for k in('K','P','e','w','T')]
def giantx(t,P=Po,T=T):
    M=2*np.pi*(t-T)/P;E=M.copy()
    for _ in range(60):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n=2*np.arctan2((1+e)**.5*np.sin(E/2),(1-e)**.5*np.cos(E/2));return (1-e*e)/(1+e*np.cos(n))*np.sin(n+w)
f=1.0361e-7*K**3*Po*(1-e*e)**1.5;size=K/299792.458*Po*(1-e*e)**.5/(2*np.pi)*1440
if __name__=="__main__":
  for ap,tw in((1.5,1.5),(2.3,1.5),(1.5,1.)):
      o,_,_=run(ap,tw,False);o=np.array([r for r in o if r[0] not in(43,45)]);t,y,s=o[:,2],o[:,3],np.hypot(o[:,4],.3)
      def fit(col,neg=False):
          X=np.c_[np.ones(len(t)),(t-3000)/1000,*( [col] if col is not None else [])]/s[:,None];q=np.linalg.lstsq(X,y/s,rcond=None)[0];C=np.linalg.inv(X.T@X);return ((y/s-X@q)**2).sum(),q[-1],C[-1,-1]**.5
      c0=fit(None)[0];cq=fit(((t-3000)/1000)**2)[0];c,A,sA=fit(-giantx(t)*size);print('ap',ap,'trend',tw,'n',len(t),'chi2 steady %.0f, steady change %.0f, Gaia orbit %.1f; A = %.3f +- %.3f'%(c0,cq,c,A,sA),end=' ')
      Mp=f*(1+A)**2;print('pair %.2f giant %.2f'%(Mp,A*Mp),'per sector',(y).round(1))
      ph=np.arange(0,1,.01);R=np.array([fit(-giantx(t,T=T+p*Po)*size) for p in ph]);ok=(R[:,1]>.2)&(R[:,1]<2);print('   phases with chi2 within 4 of the true one and 0.2<A<2:',ph[ok&(R[:,0]<c+4)].round(2),' share %.2f'%(ok&(R[:,0]<c+4)).mean())
      P2=np.exp(np.random.default_rng(1).uniform(np.log(200),np.log(3000),1500));T2=np.random.default_rng(2).uniform(0,1,1500);R=np.array([fit(-giantx(t,P=a,T=T+b*a)*size*(a/Po)**(2/3)) for a,b in zip(P2,T2)]);print('   random outer orbits (period 200-3000 d) as good, 0.2<A<2: %.3f'%((R[:,0]<=c)&(R[:,1]>.2)&(R[:,1]<2)).mean())
