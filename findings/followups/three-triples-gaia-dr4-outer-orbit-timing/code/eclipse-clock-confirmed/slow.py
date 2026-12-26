"""ASAS-SN only: Gaia's curve of free size, with and without a slow bend (parabola). Also V and g separately."""
import sys,json
from asn import *
from scipy.optimize import minimize
tic=int(sys.argv[1]);k=Clock(tic)
def run(k,bend,size=True,f=0):
    S=k.shape(f);U=((k.t-2000)/1000)**2
    def g(x):return k.fit((x[0],1.),S=(x[1] if size else 0)*S+(x[-1] if bend else 0)*U)[0]
    n=1+size+bend;best=None
    for q0 in((-6,0,6) if bend else (0,)):
        x0=[X0]+([SG*k.A0] if size else [])+([q0] if bend else []);sim=np.vstack([x0]+[np.array(x0)+np.eye(n)[i]*[1.5,3,3][i] for i in range(n)])
        r=minimize(g,x0,method='Nelder-Mead',options=dict(initial_simplex=sim,xatol=.02,fatol=.05,maxiter=400))
        if best is None or r.fun<best.fun:best=r
    return best,g
from score import SG as SS
SG=SS.get(tic,1);X0=k.best(A=0.)[0][0];r0,_=run(k,0,False)
# refresh errors and outliers with the full model
for _ in range(2):
    r3,_=run(k,1);x=r3.x;_,r,_=k.fit((x[0],1.),S=x[1]*k.shape()+x[2]*((k.t-2000)/1000)**2);k.sig(np.maximum(pd.Series(r).groupby(k.z).transform(lambda v:1.4826*np.median(abs(v))).values,.006));k.w[:]=1;k.w[abs(r)>4*k.s]=0
r0,_=run(k,0,False);r1,_=run(k,0);r2,_=run(k,1,False);r3,g=run(k,1);c=r3.fun/k.w.sum()
def err(i,h):
    b=[]
    for s in(-h,h):
        def gg(y):z=np.insert(y,i,r3.x[i]+s);return g(z)
        b.append(minimize(gg,np.delete(r3.x,i),method='Nelder-Mead',options=dict(xatol=.02,fatol=.05)).fun)
    return h*(2*c/max(sum(b)-2*r3.fun,.01))**.5
e=[err(1,2.),err(2,2.)]
F=np.arange(.05,1,.05);mv=np.array([(r2.fun-run(k,1,True,f)[0].fun)/c for f in F])
print(tic,'n',int(k.w.sum()),'chi2 drops from steady: Gaia curve %.0f, bend %.0f, both %.0f'%tuple((r0.fun-r.fun)/c for r in(r1,r2,r3)),'| size %.1f+-%.1f (Gaia %.1f) bend %.2f+-%.2f min/(1000 d)^2'%(r3.x[1],e[0],SG*k.A0,r3.x[2],e[1]),'| with bend: moved phases as good %d/%d (best %.0f vs %.0f)'%((mv>=(r2.fun-r3.fun)/c).sum(),len(F),mv.max(),(r2.fun-r3.fun)/c),flush=True)
