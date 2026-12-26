"""Lightest dark companion any acceptable orbit allows. Use when less than about one cycle is covered.

floor(d, o, bias, M1): d from orbit.reduce_epochs, o from orbit.fit, bias = tentative_parallax_bias, M1 = host mass.
Explores P < 300 yr, e < 0.99 and returns, for s = 1, 2, 3 sigma: M{s} (companion floor), A{s} (AMRF floor), P{s} (period
range), plus the best fit and lim (inner-pair AMRF limit). Pass if A3 > 1.05 * lim. A period range that reaches 300 yr
means the period is unknown. Injections (1,867-star acceleration hunt): kept 136/150 dark 1.4-2.5 Msun companions,
0/108 ordinary pairs. Fixed 24 Dec 2026: floors now include parallax and orbit-size errors; before, they
were 0.07-0.11 Msun (once 0.28) too high, and the injection rates above are for that older version. Follow with a jackknife: glitches survive this test but not dropping 1-3 visits.
"""
import numpy as np
import orbit
from screen import amrf_max, m2dark


def siglnf(A,w,p,bias,k):
    """1-sigma error of ln(mass function) from the linear parameters (parallax and Thiele-Innes terms) at fixed P, e, Tp."""
    C=np.linalg.pinv((A*w[:,None]).T@(A*w[:,None]))*k; g=np.zeros(len(p)); g[2]=-3/(p[2]-bias); a0=orbit.campbell(*p[5:9])[0]
    for j in range(5,9):
        q=p.copy(); h=1e-4*a0; q[j]+=h; g[j]=3*np.log(orbit.campbell(*q[5:9])[0]/a0)/h
    return float(np.sqrt(g@C@g))


def floor(d,o,bias,M1,n=9000,seed=1):
    """Lightest dark companion allowed at 2 and 3 sigma over all orbits with P<300 yr (profile likelihood explored by MCMC)."""
    rng=np.random.default_rng(seed); w=1/d['s']; k=max(1.,o['chi2']/(len(w)-12)); S=[]
    def ev(q):
        P,e,Tp=np.exp(q[0]),q[1],q[2]
        if not(0<=e<.99 and .5<P<300): return np.inf,None
        A=np.hstack([orbit.base(d),orbit.orbit_cols(d,P,e,Tp)]); p,c=orbit.lsq(A,d['y'],w); a,i=orbit.campbell(*p[5:9]); pc=p[2]-bias
        return c/k,((a/pc)**3/P**2 if pc>0 else np.inf,P,e,i,siglnf(A,w,p,bias,k) if pc>0 else 0.)
    starts=[(np.log(o['P']),o['e'],o['Tp'])]
    for P0,e0 in((30,.6),(80,.8)):
        b=min(((ev((np.log(P0),e0,t))[0],t) for t in np.arange(-12,12,.25))); starts.append((np.log(P0),e0,b[1]))
    for q in starts:
        q=np.array(q); c,x=ev(q); V=np.diag([.05,.03,.05])**2; ch=[]
        for j in range(n//3):
            if j in(300,700,1200,1800): V=np.cov(np.array(ch[j//2:]).T)*1.9+1e-8*np.eye(3)
            t=rng.multivariate_normal(q,V); ct,xt=ev(t)
            if np.log(rng.random())<(c-ct)/2: q,c,x=t,ct,xt
            ch.append(q)
            if x: S.append((c,)+x)
    S=np.array(S); m=S[:,0].min(); out={}
    for s,dc in((1,1),(2,4),(3,9)):
        g=S[S[:,0]<m+dc]; out[f'f{s}']=float((g[:,1]*np.exp(-g[:,5]*np.sqrt(m+dc-g[:,0]))).min()); out[f'P{s}']=[float(g[:,2].min()),float(g[:,2].max())]
    b=S[S[:,0].argmin()]; out.update(fbest=float(b[1]),Pbest=float(b[2]),ebest=float(b[3]),ibest=float(b[4]))
    for s in(1,2,3): out[f'A{s}']=(out[f'f{s}']/M1)**(1/3); out[f'M{s}']=float(m2dark(np.array([out[f'f{s}']]),np.array([M1]))[0])
    out['Mbest']=float(m2dark(np.array([out['fbest']]),np.array([M1]))[0]); out['lim']=float(amrf_max(M1,1)); return out
