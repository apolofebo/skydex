"""Giant's velocity: inner orbit plus an outer orbit of any period."""
import numpy as np,json
from orb import *
s=np.hypot(e1,.15)
def fin(x):return rv(t,x[0],x[1],abs(x[2]),x[3],x[4])
if __name__=='__main__':
    z0=None
    def f1(x):return (fin(x)+x[5]-v1)/np.hypot(e1,.3)
    for T0 in np.arange(0,75,9):
        for w in(0,1.5,3,4.5):
            z=least_squares(f1,[74.66,T0,.14,w,31,19],x_scale=[.1,5,.1,.5,5,5])
            if z0 is None or z.cost<z0.cost:z0=z
    print('inner only chi2',2*z0.cost,z0.x.round(3));r=v1-fin(z0.x)-z0.x[5];o=np.argsort(t);print('left over',[(int(a),round(b,2)) for a,b in zip(t,r)])
    R=[]
    for Po in np.exp(np.linspace(np.log(150),np.log(8000),60)):
        b=None
        for eo in(.05,.5):
            for To in(0,.33,.66):
                for wo in(0,2.,4.):
                    try:z=least_squares(lambda x:(fin(x)+x[5]+rv(t,Po,x[6],min(abs(x[7]),.93),x[8],x[9])-v1)/s,[*z0.x,To*Po,eo,wo,2.],x_scale=[.1,5,.1,.5,5,5,Po/6,.2,1,2],max_nfev=40)
                    except Exception:continue
                    if b is None or z.cost<b.cost:b=z
        R.append((Po,2*b.cost,b.x));
    R.sort(key=lambda q:q[1])
    for q in R[:8]:print(round(q[0],1),round(q[1],1),q[2].round(3).tolist())
