"""As lc.py, but with steady light of a third star in the total (share L3), and the wave the pair should then show."""
import numpy as np,json,lc
from scipy.optimize import least_squares
def wave(rho,k,sb,ci,q=1.,L3=0.,al=1.12,refl=1.):
    """half range (mmag) of the twice-per-orbit wave: stretched stars minus mutual heating"""
    r1=rho/(1+k);r2=k*r1;f1=1/(1+sb*k*k);f2=1-f1;s2=1-ci*ci
    e=al*(f1*q*r1**3+f2/q*r2**3)*s2*1.086e3
    # heated half: Lambert sphere, bolometric albedo 1; band response 0.4 of the bolometric change
    h=refl*.4*(2/3)*(f2*r1**2+f1*r2**2)*.18*s2*1.086e3
    return (1-L3)*(e-h),(1-L3)*e
if __name__=='__main__':
    lc.sig=5e-4;out=[]
    for k in(.7,1.,1.3):
        for L in(0,.1,.2,.3,.4,.5,.6,.7,.75):
            def res(p,full=False):
                r=[]
                for s in lc.D:
                    for (n,m,x,y),e in zip(lc.D[s],lc.model([p[0],k,*p[1:]],s,lc.D[s])):
                        z=y-(1-L)*e;A=np.vander(x/.32,4);b=np.linalg.lstsq(A,z,rcond=None)[0];r.append(z-A@b)
                return np.concatenate(r)/lc.sig
            b=None
            for rh in(.2,.3):
                z=least_squares(res,[rh,.75,.05,.053,.01,.01],x_scale=[.05,.1,.01,.01,.01,.01],loss='soft_l1',f_scale=2)
                if b is None or z.cost<b.cost:b=z
            p=b.x;w=wave(p[0],k,p[1],p[0]-p[3],L3=L);print('k %.1f L3 %.1f cost %.1f rho %.4f sb %.3f overlap %.4f %.4f cos i %.4f  wave expected %.2f (without heating %.2f) mmag'%(k,L,b.cost,p[0],p[1],p[2],p[3],p[0]-p[3],*w),flush=True);out.append([k,L,b.cost,*p,*w])
    json.dump(out,open('lc3.json','w'))
