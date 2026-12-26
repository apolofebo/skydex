# sims.py FIRST N [ATM]: fake stars at 2.5 kpc with the repaired set-up; posterior under a and b, and rise of the profile at the true mass
from prof import *; import warnings; warnings.filterwarnings('ignore')
def opt(lp,x0,lo,hi,n,rng,jit):
    w=hi-lo; b=(None,-np.inf); I=np.arange(len(lo)); h=2e-4
    def fg(u):
        X=np.repeat(u[None],1+2*len(u),0); X[1+2*I,I]+=h; X[2+2*I,I]-=h; X=np.clip(X,0,1); l=lp(lo+X*w); l=np.where(np.isfinite(l),l,-1e5); return -l[0],-(l[1::2]-l[2::2])/(X[1+2*I,I]-X[2+2*I,I])
    for s in range(n):
        u=np.clip(((x0 if s==0 else x0+rng.normal(size=len(x0))*jit)-lo)/w,.002,.998)
        for _ in range(3): o=minimize(fg,u,jac=True,method='L-BFGS-B',bounds=[(.0005,.9995)]*len(u)); u=np.clip(o.x,.001,.999)
        if -o.fun>b[1]: b=(lo+o.x*w,-o.fun)
    return b
def truths(j,rng,T=((.77,10.4),(1.4,12.)),D=2.5):
    """noise model of the images; true dust = best image layout at D; T, N_H from the real spectra"""
    im=j.img; z=im.e.z(psi(im.Q)); zb=z[im(psi(im.Q)).argmin()]; n=len(zb); f=lambda Z:(terms(np.clip(Z,-9,9),im.e.deg)@im.e.c)[:,0]; h=.25; HH=np.zeros((n,n)); I=np.eye(n)*h
    for a in range(n):
        for b in range(n): HH[a,b]=(f((zb+I[a]+I[b])[None])-f((zb+I[a]-I[b])[None])-f((zb-I[a]+I[b])[None])+f((zb-I[a]-I[b])[None]))[0]/(4*h*h)
    w,V=np.linalg.eigh(HH); Sn=V/np.sqrt(np.maximum(w,2.)/(2*XSC))
    g=lambda q: lnprior(np.insert(q,0,D,axis=1))-.5*im(psi(np.insert(q,0,D,axis=1)))/XSC; qb,_=opt(g,np.r_[-.6,0,0,0,0,.90,.19,.25],LO[1:],HI[1:],4,rng,np.r_[.1,.3,.3,.3,.3,.01,.03,.03]); q=np.r_[D,qb]; o={}
    for M,R in T:
        g2=lambda x: j.lp(np.c_[x[:,0],np.full(len(x),M),np.full(len(x),R),x[:,1],np.repeat(q[None],len(x),0),np.zeros(len(x))]); xb,l=opt(g2,np.r_[2.0,2.2],np.r_[1.0,.5],np.r_[3.6,4.],4,rng,np.r_[.2,.1]); o[M]=np.r_[xb[0],M,R,xb[1],q,0.]; print('truth',np.round(o[M],3),'lp',round(l,1),flush=True)
    return o,zb,Sn
def rise(j,ch,lp,Mt,x):
    g=[.5,.77,1.,1.2,1.4,1.6,1.9]; P={m:fitM(j,m,starts_from(ch,lp,m,1),2) for m in g}
    for m in g[1:]:   # one sweep with the neighbour's solution, both ways
        k=g[g.index(m)-1]; b=fitM(j,m,[P[k][0]],1); P[m]=b if b[1]<P[m][1] else P[m]
    for m in g[-2::-1]: k=g[g.index(m)+1]; b=fitM(j,m,[P[k][0]],1); P[m]=b if b[1]<P[m][1] else P[m]
    b=fitM(j,Mt,[x],2); P[Mt]=b if b[1]<P[Mt][1] else P[Mt]
    c=np.array([P[m][1] for m in g]); mb=ranges(g,c)[0]; y=min(c.min(),fitM(j,mb,starts_from(ch,lp,mb,1),2)[1],-2*lp.max()); return dict(rise=round(P[Mt][1]-y,2),LR=round(P[.77][1]-P[1.4][1],2),best=round(mb,2),r=[round(v,2) for v in ranges(g,c)[1:]],curve=(c-y).round(2).tolist())
if __name__=='__main__':
    SC=float(os.environ.get('SCAL','1')); S0,N=int(sys.argv[1]),int(sys.argv[2]); at=(sys.argv[3:]+['carbatm'])[0]; import gfit
    ja=joint('a',at); rng=np.random.default_rng(100); ja.ref(rng); jb=Joint(ja.sd,ja.img,ja.le,atmo=at,Dp='fk'); sd,im=ja.sd,ja.img; T,zb,Sn=truths(ja,rng)
    for s in range(S0,S0+N):
        for M,x in T.items():
            rg=np.random.default_rng(1000*s+int(10*M)); ff=ja.ff(x[None]); im.shift=None; sd.build(ff); m=sd.counts(ff)[0]; mc=np.maximum(m+SC*sd.B@rg.normal(size=sd.B.shape[1])+sd.X@rg.normal(size=sd.X.shape[1]),1.)
            net=rg.poisson(mc+sd.aB)-sd.aB+rg.normal(size=len(m))*np.sqrt(sd.vb); im.shift=im.e.z(psi(x[None,4:13]))[0]+Sn@rg.normal(size=len(zb))-zb; gfit.DP['fk']=(2.5+.13*rg.normal(),.12,.14)
            o=dict(tM=M,seed=s,atm=at,Dobs=gfit.DP['fk'][0])
            for k,j in (('a',ja),('b',jb)):
                t=time.time(); r,ch,lp=run('s',j,n=2500,burn=800,seed=s,net=net,quiet=True,save=False); j.L0[1]=.3; q=rise(j,ch,lp,M,x); j.L0[1]=.6; o[k]=dict(M=r['M'],R=r['R'],D=r['D'],rank=round(float((ch[:,1]<M).mean()),3),t=round(time.time()-t),**q)
                print(s,M,at,k,'M',r['M'],'| profile best',q['best'],'rise at truth',q['rise'],'LR .77-1.4',q['LR'],q['r'],'t',o[k]['t'],flush=True)
            open('sims.jsonl' if SC==1 else 'sims_s.jsonl','a').write(json.dumps(o)+'\n')
