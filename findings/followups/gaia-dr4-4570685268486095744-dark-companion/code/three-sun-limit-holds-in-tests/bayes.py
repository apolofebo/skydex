"""Mass of an unseen companion from Gaia epoch astrometry of an unfinished orbit: the full probability, not only the lowest allowed value.
For each trial period, eccentricity and timing the rest of the problem is linear (position, motion, parallax, four orbit constants) and is solved exactly;
draws from it are weighted to fair priors: period flat in log, eccentricity and timing flat, directions random, companion mass flat in log, stars spread evenly in space. The companion is taken as dark."""
import numpy as np
def kep(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi;E=M+.85*e*np.sign(np.sin(M))
    for _ in range(12):E=E-np.clip((E-e*np.sin(E)-M)/(1-e*np.cos(E)),-.7,.7)
    return E
def geo(T):   # A,B,F,G -> size, |cos i|
    A,B,F,G=T;u=(A*A+B*B+F*F+G*G)/2;v=A*G-B*F;a2=u+np.sqrt(np.maximum(u*u-v*v,0));return np.sqrt(a2),np.minimum(abs(v)/a2,1)
class Star:
    """d columns: year, scan angle (rad), parallax factor, along-scan position (mas), error (mas); extra = other linear terms to solve for"""
    def __init__(s,d,t0=2017.5,extra=None):
        s.t=d[:,0]-t0;s.w=1/d[:,4];s.S,s.C=np.sin(d[:,1]),np.cos(d[:,1]);s.pf=d[:,2]*s.w;L=[s.S,s.C,s.t*s.S,s.t*s.C]+([] if extra is None else list(extra));s.Q=np.linalg.qr(np.stack(L,1)*s.w[:,None])[0];s.y=s.pr(d[:,3]*s.w);z=s.pr(s.pf);s.z=z;s.p5=z@s.y/(z@z);s.chi5=float(((s.y-z*s.p5)**2).sum());s.n=len(d)
    def pr(s,v):return v-(v@s.Q)@s.Q.T
    def solve(s,P,e,tp):   # -> chi2, parameters (plx,A,B,F,G), lower triangle of covariance, half log det
        E=kep(2*np.pi*(s.t[None]-tp[:,None])/P[:,None],e[:,None]);X,Y=(np.cos(E)-e[:,None])*s.w,np.sqrt(1-e*e)[:,None]*np.sin(E)*s.w
        M=np.stack([np.broadcast_to(s.z,X.shape),s.pr(X*s.C),s.pr(X*s.S),s.pr(Y*s.C),s.pr(Y*s.S)],-1);N=np.einsum('kni,knj->kij',M,M);sc=np.sqrt(np.einsum('kii->ki',N))+1e-30;N=N/sc[:,:,None]/sc[:,None,:]+1e-10*np.eye(5);b=np.einsum('kni,n->ki',M,s.y)/sc
        L=np.linalg.cholesky(N);x=np.linalg.solve(N,b[...,None])[...,0];c=(s.y@s.y)-(x*b).sum(1);ld=-np.log(np.einsum('kii->ki',L)).sum(1)-np.log(sc).sum(1);return c,x,L,sc,ld
def mass(k,m1):   # k = m2^3/(m1+m2)^2
    m=np.maximum(k,(k*m1*m1)**(1/3))
    for _ in range(60):
        f=m**3-k*(m+m1)**2;m=np.maximum(m-f/(3*m*m-2*k*(m+m1)),m*.3)
    return m
def posterior(s,rng,m1=.85,sm1=.08,pmin=1.,pmax=100.,mlo=.02,mhi=200.,n=24000,rounds=6,draws=6,light=None):
    """returns weighted draws: P, e, tp, plx, a, cosi, m2, weight"""
    lo,hi=np.log(pmin),np.log(pmax);U=np.c_[rng.uniform(lo,hi,4*n),rng.uniform(0,.95,4*n),rng.random(4*n)];lq=np.zeros(4*n);best=None;OUT=[]
    for r in range(rounds+1):
        c=[];X=[];LL=[];SC=[];LD=[]
        for i in range(0,len(U),4000):
            u=U[i:i+4000];P=np.exp(u[:,0]);z=s.solve(P,u[:,1],(u[:,2]-.5)*P);[a.append(b) for a,b in zip((c,X,LL,SC,LD),z)]
        c,X,LL,SC,LD=map(np.concatenate,(c,X,LL,SC,LD));cm=c.min();T=max(1.,(60/(2.5**r)))    # early rounds use a softened likelihood
        lw=-.5*(c-cm)/T
        keep=np.where(lw>-25)[0];g=rng.normal(size=(len(keep),draws,5));v=np.linalg.solve(np.swapaxes(LL[keep],1,2)[:,None],g[...,None])[...,0]
        if r<rounds:v=v*np.sqrt(T)
        th=(X[keep][:,None]+v)/SC[keep][:,None];pl=th[...,0];a,ci=geo(np.moveaxis(th[...,1:],-1,0));P=np.exp(U[keep,0])[:,None];ok=pl>.02;pls=np.where(ok,pl,1.);M1=np.abs(rng.normal(m1,sm1,pl.shape))+1e-3;k=(a/pls)**3/P**2;m2=mass(k,M1);dl=(1+m2/3/(M1+m2)*1)/1.  # d ln a / d ln m2 = 1 - (2/3) m2/(m1+m2)
        dl=1-2/3*m2/(M1+m2);lp=np.where(ok&(m2>mlo)&(m2<mhi),-4*np.log(a)-np.log(np.maximum(1-ci*ci,1e-9))-np.log(dl)-4*np.log(pls),-np.inf)   # flat constants -> fair priors
        W=lw[keep][:,None]+LD[keep][:,None]-lq[keep][:,None]+lp;W=np.where(np.isfinite(W),W,-np.inf);w=np.exp(W-W.max())
        if r==rounds:
            f=w.ravel();rep=lambda x:np.broadcast_to(x[:,None],pl.shape).ravel();o=dict(P=rep(np.exp(U[keep,0])),e=rep(U[keep,1]),tp=rep((U[keep,2]-.5)*np.exp(U[keep,0])),plx=pl.ravel(),a=a.ravel(),cosi=ci.ravel(),m2=m2.ravel(),w=f/f.sum(),chi=rep(c[keep]));o['th']=th.reshape(-1,5);nw=w.sum(1);o['ess']=float(nw.sum()**2/(nw**2).sum());o['chi_min']=float(cm);return o
        nw=w.sum(1);nw/=nw.sum();j=rng.choice(len(keep),n,p=nw);q=U[keep[j]];tpq=(q[:,2]-.5)
        # mixture proposal: local steps scaled to the spread of near points, plus a broad part
        cen=U[keep];cov=np.cov(np.c_[cen[:,0],cen[:,1],cen[:,2]].T,aweights=nw)+np.diag([1e-4,1e-5,1e-6]);ne=max(5.,1/(nw**2).sum());h=ne**(-1/7)*.55;H=np.linalg.cholesky(cov)*h;K=min(1500,n);jj=rng.choice(len(keep),K,p=nw);cc=cen[jj];step=rng.normal(size=(n,3))@H.T/np.sqrt(rng.chisquare(5,n)/5)[:,None];new=cc[rng.integers(0,K,n)]+step;good=(new[:,0]>lo)&(new[:,0]<hi)&(new[:,1]>=0)&(new[:,1]<.97)&(new[:,2]>=0)&(new[:,2]<1);new=new[good];Hi=np.linalg.inv(H);A=new@Hi.T;Bc=cc@Hi.T;lq=np.empty(len(new))
        for i in range(0,len(new),2000):d2=((A[i:i+2000,None]-Bc[None])**2).sum(-1);lq[i:i+2000]=np.log(((1+d2/5)**-4).mean(1)+1e-300)
        U=new
def q(o,k='m2',p=(.0015,.025,.16,.5,.84,.975)):i=o[k].argsort();return np.interp(p,np.cumsum(o['w'][i]),o[k][i]).round(3).tolist()
if __name__=='__main__':
    import time;d=np.loadtxt('gaia_transits.csv',delimiter=',',skiprows=1);s=Star(d);print('straight line',s.chi5,'n',s.n)
    # check of the prior conversion: Jacobian of (A,B,F,G) against size^3 (1-cos^2 i)
    r=np.random.default_rng(0)
    def ti(x):a,w,O,ci=x;c,S=np.cos,np.sin;return a*np.array([c(w)*c(O)-S(w)*S(O)*ci,c(w)*S(O)+S(w)*c(O)*ci,-S(w)*c(O)-c(w)*S(O)*ci,-S(w)*S(O)+c(w)*c(O)*ci])
    for _ in range(3):
        x=np.r_[r.uniform(.5,3),r.uniform(0,6,2),r.uniform(-1,1)];J=np.stack([(ti(x+1e-6*np.eye(4)[i])-ti(x-1e-6*np.eye(4)[i]))/2e-6 for i in range(4)],1);print('jacobian ratio',abs(np.linalg.det(J))/x[0]**3/(1-x[3]**2),geo(ti(x)),x[0],x[3])
    for sd in(1,2,3):t=time.time();o=posterior(s,np.random.default_rng(sd));print('ess',round(o['ess']),'chi',o['chi_min'],'M2',q(o),'P',q(o,'P'),'e',q(o,'e'),'plx',q(o,'plx'),'P(>1.4,2.5,3,5)',[round(float(o['w'][o['m2']>x].sum()),4) for x in(1.4,2.5,3,5)],round(time.time()-t),'s',flush=True)
