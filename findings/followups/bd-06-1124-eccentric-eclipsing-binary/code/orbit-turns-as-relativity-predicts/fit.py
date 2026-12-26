"""Step 1: shape of the eclipses (shared by all) and a free time for each one.."""
import numpy as np,json,sys
from eb import *
from scipy.optimize import least_squares
P,T0=6.516486,4028.2809;S=(5,32,98,110);CAD={5:1800,32:600,98:200,110:200};col=sys.argv[1] if len(sys.argv)>1 else 'ap2.3'
def load(col=col):
    D=[]
    for s in S:
        z=np.load(f's{s}.npz');t=z['t'];bg=z['bg'];f=z[col];md=np.median(bg)
        for k,ph in((0,0),(1,.461)):
            for n in np.arange(np.floor((t[0]-T0)/P)-1,np.ceil((t[-1]-T0)/P)+1):
                c=T0+P*(n+ph);W=.32 if k==0 else .25;m=(abs(t-c)<W)&(bg<2.2*md);full=2*W*86400/CAD[s]
                if m.sum()<.72*full or (m&(t<c-.1)).sum()<.15*full or (m&(t>c+.1)).sum()<.12*full:continue
                x,y=t[m],f[m]
                if s==110:
                    g=np.array([abs(y[i]-np.median(y[max(0,i-3):i+4])) for i in range(len(y))])<.008;x,y=x[g],y[g]
                D.append(dict(s=s,k=k,n=int(n),c=c,t=x,f=y))
    return D
SS={1800:7,600:3,200:1}
# p: r1 r2 cosi e*cos e*sin J u1 v1 L3 ; quadratic term fixed
U2=.2   # quadratic edge darkening, same for both stars
def shape(p,d,tc,w=None,e=None):
    r1,r2,ci,h,k,J,u,v,L3=p;e=np.hypot(h,k) if e is None else e;w=np.arctan2(k,h) if w is None else w;i=np.arccos(ci);q=SS[CAD[d['s']]]
    M0=Mof(conj(e,w,i,d['k']),e);o=(np.arange(q)-(q-1)/2)/q*CAD[d['s']]/86400;tt=(d['t'][:,None]+o).ravel()
    z=sky(M0+2*np.pi*(tt-tc)/P,e,w,i);nrm=J*(r2/r1)**2*(1-v/3-U2/6)/(1-u/3-U2/6);l1=1/(1+nrm);l2=1-l1
    y=1-(1-L3)*(l1*lost(z,r1,r2,u,U2) if d['k']==0 else l2*lost(z,r2,r1,v,U2));return y.reshape(-1,q).mean(1)
def base(d,y):
    x=(d['t']-d['c'])/.3;A=np.stack([y,y*x,y*x*x],1);return A@np.linalg.lstsq(A,d['f'],rcond=None)[0]
def res(p,D,sd,raw=False):
    r=[(d['f']-base(d,shape(p[:9],d,d['c']+p[9+j])))/sd[d['s']] for j,d in enumerate(D)]
    return r if raw else np.r_[np.concatenate(r),(p[6]-.30)/.1,(p[7]-.35)/.1,(p[8])/.01]
if __name__=='__main__':
    D=load();print(len(D),'eclipses',[(d['s'],d['k'],d['n']) for d in D]);sd={5:.0005,32:.0007,98:.0011,110:.0011}
    x0=np.r_[.12,.055,.03,-.06,.34,.6,.3,.35,0,np.zeros(len(D))];best=None
    for ci in(.01,.06):
        for k in(.34,-.34):
            x=x0.copy();x[2]=ci;x[4]=k;q=least_squares(res,x,args=(D,sd),x_scale=np.r_[.01,.005,.01,.005,.02,.05,.1,.1,.01,np.full(len(D),.002)],max_nfev=25,bounds=(np.r_[.03,.01,0,-.3,-.6,.05,-.2,-.2,-.02,np.full(len(D),-.05)],np.r_[.4,.3,.3,.3,.6,3,1,1,.3,np.full(len(D),.05)]))
            print('start',ci,k,'cost %.0f'%(2*q.cost),np.round(q.x[:9],4),flush=True)
            if best is None or q.cost<best.cost:best=q
    for it in range(2):   # noise from the leftovers, per sector
        R=res(best.x,D,{s:1 for s in S},True);sd={s:float(np.sqrt(np.mean(np.concatenate([r for r,d in zip(R,D) if d['s']==s])**2))) for s in S};best=least_squares(res,best.x,args=(D,sd),x_scale='jac',max_nfev=25)
    C=np.linalg.inv(best.jac.T@best.jac);er=np.sqrt(np.diag(C));print('noise',sd)
    for nm,a,b in zip('r1 r2 cosi ecosw esinw J u1 v1 L3'.split(),best.x,er):print(nm,'%.5f +- %.5f'%(a,b))
    T=[]
    for j,d in enumerate(D):T.append([d['s'],d['k'],d['n'],d['c']+best.x[9+j],er[9+j]]);print(d['s'],'main' if d['k']==0 else 'second',d['n'],'%.5f +- %.1f s'%(T[-1][3],er[9+j]*86400),'rms/noise %.2f'%(np.std(R[j])/sd[d['s']]))
    json.dump(dict(x=best.x[:9].tolist(),e=er[:9].tolist(),times=T,noise=sd),open(f'fit_{col}.json','w'))
