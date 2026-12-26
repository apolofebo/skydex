"""how much signal a circular equatorial trial orbit keeps for a moon on an eccentric or inclined orbit (geometry of the real exposures, blurred by the measured point-spread function)"""
import sys,os,json,numpy as np
sys.path.insert(0,os.path.expanduser('work/wA/code')); from epsf import *; from orbfit import orbit; from prep import kernel; from prep2 import hpk
from scipy.optimize import minimize
F0=fits('sw'); rng=np.random.default_rng(1); out={}
EP=np.load(O+'epsf_sw2_v1.npy'); K=hpk(kernel(EP)); n=EP.shape[0]; from scipy.ndimage import map_coordinates
# response of the matched filter to a source displaced by r pixels (azimuthal mean)
def amp(dx,dy): 
    h=K.shape[0]//2; Y,X=np.mgrid[-h:h+1,-h:h+1]; return (K*map_coordinates(EP,[(Y-dy)*OV+HW*OV,(X-dx)*OV+HW*OV],order=1,mode='constant')).sum()
rr=np.arange(0,9,.25); pr=np.array([np.mean([amp(r*np.cos(t),r*np.sin(t)) for t in np.arange(0,2*np.pi,np.pi/4)]) for r in rr]); pr/=pr[0]
def pos(j,p):
    q,m,o,cam,T,co=S[j]; te=(o.emit(T[:,::3].ravel())-q['epoch'])*86400; xi,eta=o.proj(orbit(p,te)); x,y=cam.sky2pix(xi,eta,*q['cen'][j]); return x,y
for v,js in ((1,range(1,11)),(2,range(11,17))):
    S={j:setup('sw',j,F0) for j in js}
    for a in (60000.,100000.,135000.):
        for kind,vals in (('e',(0.002,.005,.01,.02,.03,.05)),('inc',(.25,.5,1.,2.))):
            for val in vals:
                R=[]
                for t in range(5):
                    w,l0=rng.uniform(0,2*np.pi,2); p=[a,l0,val*np.sin(w),val*np.cos(w),0,0] if kind=='e' else [a,l0,0,0,np.radians(val)*np.sin(w),np.radians(val)*np.cos(w)]; P=[pos(j,p) for j in js]
                    def f(u):
                        s=0;c=0
                        for j,(x,y) in zip(js,P): x2,y2=pos(j,[a+u[0]*1000,l0+u[1]*.01,0,0,0,0]); d=np.hypot(x-x2,y-y2); s+=np.interp(d,rr,pr,right=0).sum(); c+=len(d)
                        return -s/c
                    best=min((minimize(f,u0,method='Nelder-Mead',options=dict(maxiter=70,xatol=.02,fatol=1e-3,initial_simplex=np.array([u0,[u0[0]+.5,u0[1]],[u0[0],u0[1]+.8]]))).fun for u0 in ([0,0],[.6*val*a/1000 if kind=='e' else 0,1.5*val/.01 if kind=='e' else 0],[-.6*val*a/1000 if kind=='e' else 0,-1.5*val/.01 if kind=='e' else 0]))); R.append(-best)
                out['%d_%d_%s_%g'%(v,a,kind,val)]=[float(np.median(R)),float(min(R))]
        print('visit',v,'a %.0f'%a,'signal kept (median/worst of 5):',' '.join('%s=%g: %.2f/%.2f'%(k.split('_')[2],float(k.split('_')[3]),*x) for k,x in out.items() if k.startswith('%d_%d_'%(v,a))),flush=True)
json.dump(out,open(os.path.expanduser('work/wA/out/eloss.json'),'w'))
