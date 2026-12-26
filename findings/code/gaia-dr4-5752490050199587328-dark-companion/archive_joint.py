"""joint.py ID EPOCHFILE BIAS M1 G : Gaia epochs + PS1/ZTF yearly positions; does the archive prefer the orbit, and what companion mass does the joint fit allow?"""
import sys,csv; sys.path[:0]=['arch','scripts']; csv.field_size_limit(10**8)
import numpy as np,orbit,pos; from floor import floor; from screen import m2dark
i,f,b,m1,G=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])
rows=list(csv.DictReader(open(f))); ra0,de0=float(rows[0]['ra0']),float(rows[0]['dec0']); print('ref',ra0,de0); d=orbit.reduce_epochs(rows); o=orbit.fit(d); k0=max(1,o['chi2']/(len(d['t'])-12)); d['s']=d['s']*k0**.5
A,tg=pos.load(i,ra0,de0,G); print('keys',{k:np.shape(v) for k,v in d.items()})
def rowsof(A):
    t=np.array([a[2]-2017.5 for a in A for _ in(0,1)]); y=np.array([z for a in A for z in a[3:5]]); s=np.array([z for a in A for z in a[5:7]]); psi=np.array([z for _ in A for z in(np.pi/2,0.)]); return dict(t=t,psi=psi,f=np.zeros(len(t)),y=y,s=s)
a=rowsof(A); J={q:np.concatenate([d[q],a[q]]) for q in('t','psi','f','y','s')}; print('archive rows',len(a['t']))
w=1/d['s']; wa=1/a['s']
# straight line / jerk extrapolations vs orbit
for nm,o1 in(('straight',1),('accel',2),('jerk',3)):
    p,c=orbit.lsq(orbit.base(d,o1),d['y'],w); print(nm,'Gaia chi2 %.1f, archive chi2 of extrapolation %.1f; joint chi2 %.1f'%(c,np.sum(((a['y']-orbit.base(a,o1)@p)*wa)**2),orbit.lsq(orbit.base(J,o1),J['y'],1/J['s'])[1]))
g=orbit.fit(d); print('Gaia-only best P %.1f e %.2f chi2 %.1f'%(g['P'],g['e'],g['chi2'])); g['chi2']=min(g['chi2'],len(w)-12)
f0=floor(d,g,b,m1,n=30000); oj=dict(g); fj=floor(J,oj,b,m1,n=60000)
for n,x in(('Gaia only',f0),('Gaia+archive',fj)): print(n,'best M2 %.2f P %.1f e %.2f | floors 1/2/3 sigma %.2f %.2f %.2f | P(2s) %.1f-%.1f'%(x['Mbest'],x['Pbest'],x['ebest'],x['M1'],x['M2'],x['M3'],*x['P2']),'margin %.2f'%(x['A3']/x['lim']))
# joint posterior by simple MCMC
rng=np.random.default_rng(3); W=1/J['s']
def ev(q):
    P,e,T=np.exp(q[0]),q[1],q[2]
    if not(0<=e<.99 and .5<P<300 and abs(T)<P): return 1e18,None
    M=np.hstack([orbit.base(J),orbit.orbit_cols(J,P,e,T)]); p,c=orbit.lsq(M,J['y'],W); return c,(P,e,T,p)
S=[];
for P0,e0 in((fj['Pbest'],fj['ebest']),(20,.7),(60,.85)):
    T0=min((ev((np.log(P0),e0,t))[0],t) for t in np.arange(-4,4,.05))[1]; q=np.array([np.log(P0),e0,T0]); c,x=ev(q); V=np.diag([.05,.02,.03])**2; ch=[]
    for j in range(20000):
        if j in(500,1500,4000): V=np.cov(np.array(ch[j//2:]).T)*1.9+1e-9*np.eye(3)
        u=rng.multivariate_normal(q,V); cu,xu=ev(u)
        if np.log(rng.random())<(c-cu)/2: q,c,x=u,cu,xu
        ch.append(q)
        if j>6000 and j%15==0:
            P,e,T,p=x; M=np.hstack([orbit.base(J),orbit.orbit_cols(J,P,e,T)])*W[:,None]; z=rng.multivariate_normal(p,np.linalg.pinv(M.T@M),method='svd'); aa=orbit.campbell(*z[5:9])[0]; S.append((c,P,e,T+2017.5,(aa/max(z[2]-b,1e-3))**3/P**2,1000/(z[2]-b)))
S=np.array(S); S=S[S[:,0]<S[:,0].min()+25]; M2=m2dark(S[:,4],np.full(len(S),m1)); q=lambda v:np.percentile(v,[2.5,16,50,84,97.5]).round(2)
print('JOINT chi2min %.1f for %d data'%(S[:,0].min(),len(W)),'M2',q(M2),'P',q(S[:,1]),'e',q(S[:,2]),'Tp',q(S[:,3]),'d',q(S[:,5]))
if len(wa)==0: sys.exit()
x=S[S[:,0].argmin()]; M=lambda D:np.hstack([orbit.base(D),orbit.orbit_cols(D,x[1],x[2],x[3]-2017.5)]); p,_=orbit.lsq(M(J),J['y'],W); print('at joint best: Gaia chi2 %.1f (alone %.1f), archive chi2 %.1f for %d'%(np.sum(((d['y']-M(d)@p)*w)**2),o['chi2']/k0,np.sum(((a['y']-M(a)@p)*wa)**2),len(wa)))
# out-of-sample: orbits allowed by Gaia alone, no refit to the archive. Systematic floor on positions already in sigma.
w=1/d['s']; rng=np.random.default_rng(4)
def ev(q):
    P,e,T=np.exp(q[0]),q[1],q[2]
    if not(0<=e<.99 and .5<P<300 and abs(T)<P): return 1e18,None
    p,c=orbit.lsq(np.hstack([orbit.base(d),orbit.orbit_cols(d,P,e,T)]),d['y'],w); return c,(P,e,T,p)
Z=[]
for P0,e0 in((f0['Pbest'],f0['ebest']),(20,.7),(60,.85)):
    T0=min((ev((np.log(P0),e0,t))[0],t) for t in np.arange(-4,4,.05))[1]; q=np.array([np.log(P0),e0,T0]); c,x_=ev(q); V=np.diag([.05,.02,.03])**2; ch=[]
    for j in range(20000):
        if j in(500,1500,4000): V=np.cov(np.array(ch[j//2:]).T)*1.9+1e-9*np.eye(3)
        u=rng.multivariate_normal(q,V); cu,xu=ev(u)
        if np.log(rng.random())<(c-cu)/2: q,c,x_=u,cu,xu
        ch.append(q)
        if j>6000 and j%30==0:
            P,e,T,p=x_; B_=np.hstack([orbit.base(d),orbit.orbit_cols(d,P,e,T)])*w[:,None]; z=rng.multivariate_normal(p,np.linalg.pinv(B_.T@B_),method='svd'); y=np.hstack([orbit.base(a),orbit.orbit_cols(a,P,e,T)])@z; Z.append((c,y))
c0=min(z[0] for z in Z); Y=np.array([z[1] for z in Z if z[0]<c0+25]); mu=Y.mean(0); C=np.cov(Y.T)+np.diag(a['s']**2); r=a['y']-mu
print('PREDICTION from Gaia-only orbits: archive chi2 %.1f for %d (prediction spread included)'%(r@np.linalg.solve(C,r),len(r)))
L=orbit.base(d,1); p,_=orbit.lsq(L,d['y'],w); 
# fair straight line: free line through archive+Gaia mean position and motion, i.e. proper motion fitted to the archive alone
La=orbit.base(a,1)[:,[0,1,3,4]] if orbit.base(a,1).shape[1]==5 else orbit.base(a,1); pa,ca=orbit.lsq(La,a['y'],1/a['s']); cov=np.linalg.pinv((La/a['s'][:,None]).T@(La/a['s'][:,None])); print('archive-only straight line: chi2 %.1f, params'%ca,pa.round(2),'+-',np.sqrt(np.diag(cov)).round(2)); print('Gaia straight-line params',p.round(2))
