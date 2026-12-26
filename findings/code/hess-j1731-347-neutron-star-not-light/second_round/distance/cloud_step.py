# where do Gaia stars vanish? semi-empirical: reference field stars, deconvolved in distance, times transmission T(d), against the dense field. Gaia only, no colours.
import numpy as np, pandas as pd, sys; B='work/break_wall/data/'
from scipy.optimize import minimize; from scipy.special import gammaln
z=np.load(B+'atot.npz'); AT,L,X,Y=z['AT'],z['L'],z['X'],z['Y']; x0,y0=X.mean(),Y.mean(); inn=np.hypot(X-x0,Y-y0)<19.5
f0=pd.read_pickle(B+'full.pkl'); NW=(14,19,20); g=np.arange(.3,6,.05)
def run(name,mask,smask,sn=6,shift=0.,refhi=12.1,quiet=False,boot=None,sys_=.0):
    f=f0.copy(); f['p']=f.p+shift; f=f[(f.p/f.ep>sn)&(f.p<2.5)&(f.p>.18)]; ref=f[(f.AT<refhi)]; Ar=((AT<refhi)&inn).sum()*.25; den=f[smask(f)]; Ad=(mask&inn).sum()*.25
    e=np.hypot(ref.ep.values,sys_); Lk=np.exp(-.5*((ref.p.values[:,None]-1/g)/e[:,None])**2); rho=np.ones(len(g))
    for _ in range(12): w=Lk*rho; w/=w.sum(1,keepdims=True); n=w.sum(0); n=np.convolve(np.pad(n,2,mode='edge'),np.ones(5)/5,'valid'); rho=n/1.
    ed=1/np.array([.5,.8,1.,1.2,1.35,1.5,1.6,1.7,1.8,1.9,2.,2.1,2.2,2.35,2.6,3.,4.,6.]); ed=ed[::-1]; J=np.digitize(ref.p.values,ed)-1; nb=len(ed)-1
    M=np.array([w[J==j].sum(0) for j in range(nb)])*Ad/Ar; nd=np.histogram(den.p.values,ed)[0]
    if boot is not None: nd=boot(M)
    def lam(T): return M@T+1e-3
    ll=lambda T:(nd*np.log(lam(T))-lam(T)).sum()
    base=lambda a0,a1: np.where(g<1.25,a0,a1)
    best={}; D=np.arange(1.45,2.71,.05); one=[]
    def opt(fun,x): r=minimize(lambda q:-ll(fun(np.exp(q))),np.log(x),method='Nelder-Mead',options=dict(maxiter=600,xatol=.01,fatol=.01)); return -r.fun,np.exp(r.x)
    for d in D: sm=1/(1+np.exp((g-d)/.02)); one.append(opt(lambda q:np.where(g<1.25,q[0],q[1])*sm+min(q[2],q[1])*(1-sm),[1,.8,.05]))
    l1=np.array([o[0] for o in one]); i=l1.argmax(); P=np.exp(l1-l1.max()); P/=P.sum(); c=np.cumsum(P)
    out=dict(nd=nd[::-1],D1=D[i],pars=one[i][1].round(2),ci=[round(float(np.interp(t,c,D)),2) for t in (.025,.5,.975)],l=l1.max(),prof=(l1-l1.max()).round(1),D=D)
    if not quiet:
        print(f'{name:16s} S/N>{sn} shift {shift:+.3f} n {len(den)} one wall at {D[i]:.2f} 95% {out["ci"][0]}-{out["ci"][2]}; levels (<1.25, 1.25-wall, behind) {out["pars"]}; lnL(1.80)-max {l1[np.argmin(abs(D-1.8))]-l1.max():.1f}, (2.0) {l1[np.argmin(abs(D-2.))]-l1.max():.1f}')
    return out,M,ll,opt,D,l1
def two(M,ll,opt,D,l1):
    b=(-1e9,)
    for i,d1 in enumerate(D[:-3]):
        s1=1/(1+np.exp((g-d1)/.02))
        for d2 in D[i+3:]:
            s2=1/(1+np.exp((g-d2)/.02)); r=opt(lambda q:np.where(g<1.25,q[0],q[1])*(s1+(1-s1)*s2*min(q[2],1))+(1-s2)*min(q[3],q[1]),[1,.85,.5,.05])
            if r[0]>b[0]: b=(r[0],d1,d2,r[1])
    print(f'      two steps: {b[1]:.2f} and {b[2]:.2f}, share of stars still seen between {min(b[3][2],1):.2f}, levels {b[3].round(2)}, lnL gain over one {b[0]-l1.max():.1f}'); return b
if __name__=='__main__':
    inNW=np.isin(L,NW); sets=[('NW regions',inNW,lambda f:f.L.isin(NW)),('reg 14',L==14,lambda f:f.L==14),('reg 19',L==19,lambda f:f.L==19),('dense 14-18',(AT>=14)&(AT<18),lambda f:(f.AT>=14)&(f.AT<18)),('dense >18',AT>=18,lambda f:f.AT>=18),('dense >15 in SNR',(AT>=15)&(L>2),lambda f:(f.AT>=15)&(f.L>2)),('dense >15 outside',(AT>=15)&(L<=2),lambda f:(f.AT>=15)&(f.L<=2))]
    for nm,m,s in sets:
        for sn in (5,6,10):
            r=run(nm,m,s,sn)
        r=run(nm,m,s,6,quiet=True); two(*r[1:])
    for sh in (-.015,.015): run('NW regions',sets[0][1],sets[0][2],6,sh); run('dense >15',AT>=15,lambda f:f.AT>=15,6,sh)
    run('dense >15',AT>=15,lambda f:f.AT>=15,6); r=run('dense >15',AT>=15,lambda f:f.AT>=15,8); two(*r[1:])
    print(r[0]['prof'],r[0]['D'].round(2)); print(r[0]['nd'],(r[1].sum(1)[::-1]).round(1))
