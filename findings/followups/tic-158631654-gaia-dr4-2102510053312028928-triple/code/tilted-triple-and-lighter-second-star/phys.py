"""Eclipse times with the three-body effect computed from masses and geometry (quadrupole, round inner orbit), not from free waves.
Potential averaged over the inner orbit gives d(delay)/dt = (n2/n1)^2 (m3/M) (a2/rho)^3 (1-3 s^2), s = sin(tilt) sin(u - node)."""
import numpy as np,pandas as pd,sys
from ratio import *
import emcee
def three(t,P,Tp,ec,w,cosi,node,m3M):
    v=outer(t,P,Tp,ec);M=2*np.pi*(t-Tp)/P;s2=1-cosi**2;d=np.mod(v-M+np.pi,2*np.pi)-np.pi+ec*np.sin(v);k=2*(w-node)
    # integral of (1+e cos v) cos(2v+k) dv
    W=.5*np.sin(2*v+k)+ec*(.5*np.sin(v+k)+np.sin(3*v+k)/6)
    return Pi**2/(2*np.pi*P)*m3M*(1-ec*ec)**-1.5*86400*((1-1.5*s2)*d+1.5*s2*W)
def geom(i1,i2,dO):
    """tilt and place of the mutual node on the outer orbit, counted from its node on the sky"""
    k1=np.array([np.sin(i1)*np.sin(dO),-np.sin(i1)*np.cos(dO),np.cos(i1)]);k2=np.array([0,-np.sin(i2),np.cos(i2)]);z=np.cross(k2,k1);return k1@k2,np.arctan2(z@np.array([0,np.cos(i2),np.sin(i2)]),z[0])
def lin_fit(x,cosi,node,m3M,w=er,y=y):
    P,Tp,ec,om=x;v=outer(t,P,Tp,ec);l=(1-ec**2)/(1+ec*np.cos(v))*np.sin(v+om);X=np.c_[l,np.ones(len(t)),sec,(t-3000)/1000];y2=y-three(t,P,Tp,ec,om,cosi,node,m3M);q=np.linalg.lstsq(X/w[:,None],y2/w,rcond=None)[0];return q,(y2-X@q)/w
PRI=lambda x:np.array([(x[0]-420.80)/.36,(x[1]-To)/5.7,(x[2]-.1535)/.012])     # Gaia's outer orbit (direction left free)
if __name__=='__main__':
    # 1. grid of tilts with the mutual node free
    print('node free: tilt, chi2, delay, angle, node')
    for a in list(range(0,91,10))+[100,110,130,150,180]:
        c=np.cos(np.radians(a));best=min((least_squares(lambda x:np.r_[lin_fit(x[:4],c,x[4],.33)[1],PRI(x)],[Po,To,.1535,np.radians(63),n0],x_scale=[.4,5,.02,.1,.3]) for n0 in(0,.8,1.6,2.4)),key=lambda r:r.cost);q=lin_fit(best.x[:4],c,best.x[4],.33)[0];print('  %d chi2 %.0f delay %.1f angle %.1f node %.0f T %.1f'%(a,2*best.cost,q[0],np.degrees(best.x[3]),np.degrees(best.x[4])%180,best.x[1]))
    # 2. node set by the geometry on the sky
    print('node from geometry: nodes difference on the sky, tilt, chi2, delay')
    for i2 in(76.,104.):
      R=[]
      for dO in range(0,360,10):
        c,n=geom(np.radians(81.),np.radians(i2),np.radians(dO));r=least_squares(lambda x:np.r_[lin_fit(x,c,n,.33)[1],PRI(x)],[Po,To,.1535,np.radians(63)],x_scale=[.4,5,.02,.1]);R.append((2*r.cost,dO,np.degrees(np.arccos(c)),lin_fit(r.x,c,n,.33)[0][0],np.degrees(r.x[3]),np.degrees(n)%180))
      print('  outer i',i2,'chi2 range %.0f..%.0f'%(min(R)[0],max(R)[0]));[print('   dO %d tilt %.0f chi2 %.0f delay %.1f angle %.0f node %.0f'%(z[1],z[2],z[0],z[3],z[4],z[5])) for z in sorted(R)[:5]]
      print('   near one plane: ',[(z[1],round(z[2]),round(z[0])) for z in R if z[2]<35 or z[2]>145])
