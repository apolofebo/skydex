import warnings; warnings.filterwarnings("ignore")
import sys; sys.path.insert(0,'work/break_wing/code'); from lib import *
from scipy.optimize import least_squares
import os
EK=1.4867
def setup(tag,rtag=None):
    R=load_rmf(W+'sp/%s.rmf'%(rtag or tag)); d=fits.getdata(W+'sp/%s.pha'%tag,1)['COUNTS'].astype(float)
    c=.5*(R['cl']+R['ch']); a=line(R,EK); s=a.sum()
    return dict(c=c,d=d,a=a/s,b=line(R,1.5575)/s,si=line(R,1.7398)/s,R=R)
# parameters: 0 N,1 shift,2 sigma,3 cont level,4 slope,5 kb frac,6 Si,7 f,8 off,9 width
def mod(p,S,kind):
    c=S['c']; v=S['a']+p[5]*S['b']
    if kind!='plain':
        w=gaussian_filter1d(v,max(p[9],.5)/5) if kind=='wing' else v
        v=v*(1-p[7])+p[7]*shift(w,c,-p[8]/1e3)
    v=shift(gaussian_filter1d(v,max(p[2],.3)/5),c,p[1]/1e3)
    return p[0]*v+p[3]*np.exp(p[4]*(c-1.5))+p[6]*S['si']
def fit(S,kind='plain',lo=1.05,hi=1.95,sigfix=None,offfix=None,d=None,kbmax=.12,wmax=60):
    c=S['c']; d=S['d'] if d is None else d; sel=(c>lo)&(c<hi); D=d[sel]
    N=d[(c>1.4)&(c<1.57)].sum(); C=max(d[(c>1.1)&(c<1.25)].mean(),.05)
    x0=[N,1,8,C,-.3,.02,N*.003+1,.1,75,10]; lb=[0,-40,0,0,-8,0,0,0,30,0]; ub=[N*3,40,60,C*20+5,8,kbmax,N+10,.6,200,wmax]
    if sigfix is not None: lb[2],ub[2],x0[2]=sigfix-1e-6,sigfix+1e-6,sigfix
    if offfix is not None: lb[8],ub[8],x0[8]=offfix-1e-6,offfix+1e-6,offfix
    if kind=='plain': x0,lb,ub=x0[:7],lb[:7],ub[:7]
    def r(p):
        m=np.clip(mod(p,S,kind)[sel],1e-6,None)
        dv=2*(m-D+np.where(D>0,D*np.log(np.clip(D,1e-9,None)/m),0)); return np.sign(D-m)*np.sqrt(np.clip(dv,0,None)+1e-12)
    best=None
    for o,s in (((75,8),(75,1.),(120,8)) if kind!='plain' else ((0,8),(0,20))):
        x=list(x0); 
        if sigfix is None: x[2]=s
        if kind!='plain' and offfix is None: x[8]=o
        q=least_squares(r,x,bounds=(lb,ub),x_scale=np.maximum(np.abs(x),1),diff_step=1e-3,max_nfev=80)
        if best is None or q.cost<best.cost: best=q
    q=best; 
    try: e=np.sqrt(np.diag(np.linalg.pinv(q.jac.T@q.jac)))
    except Exception: e=q.x*0
    return dict(C=2*q.cost,x=q.x,e=e,n=sel.sum(),m=mod(q.x,S,kind))
def show(t,F):
    x,e=F['x'],F['e']; s='%-22s C=%7.1f/%d N=%d sh=%.1f sig=%.1f±%.1f kb=%.3f cont=%.2f slope=%.1f'%(t,F['C'],F['n'],x[0],x[1],x[2],e[2],x[5],x[3],x[4])
    if len(x)>7: s+=' | f=%.3f±%.3f off=%.0f±%.0f w=%.0f'%(x[7],e[7],x[8],e[8],x[9])
    print(s,flush=True)
if __name__=='__main__':
    for t in sys.argv[1:]:
        S=setup(t); A=fit(S); show(t+' plain',A); B=fit(S,'wing'); show(t+' wing',B)
        Z=fit(S,sigfix=0.); show(t+' plain sig0',Z); Y=fit(S,'wing',sigfix=0.,offfix=75.); show(t+' wing sig0 off75',Y)
