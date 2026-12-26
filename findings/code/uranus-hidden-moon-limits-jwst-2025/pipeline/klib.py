import sys,os,time; os.environ.setdefault('NUMBA_NUM_THREADS','1'); sys.path.insert(0,'work/wF'); from flib import *
KD='work/wK/'; T12=2460955.765057-2460708.568074; U1={1:22.1,2:25.3}
def cleanZ(e):
    c=np.load(FD+'clean_C_%02d.npz'%e.j); Z=e.d['Z'].copy(); Z[:,c['Pb']]+=c['dZ']; return Z
def hvec(e,Z,sp,spn):
    """right-hand side of modes + 6 special terms for data Z"""
    b=Z@e.BW; bn=Z@e.QW; b=b-(bn@e.Ni@e.Gn.T); bc=b[:,CI]; bs=np.where(MZ,0,b[:,SI]); h=np.zeros(2*NM+6); h[:NM]=(e.C*bc+e.S*bs).sum(0); h[NM:2*NM]=(-e.S*bc+e.C*bs).sum(0); ZW=Z*e.w[None]
    for q,x in enumerate(sp): h[2*NM+q]=float(x.multiply(ZW).sum())-(spn[q]@e.Ni*bn).sum()
    return h,bn
K_=int(OFF[-1]); Mc=sparse.csr_matrix((np.ones(NM),(CI,np.arange(NM))),shape=(K_,NM)); Ms=sparse.csr_matrix((np.where(MZ,0.,1.),(SI,np.arange(NM))),shape=(K_,NM))
def coef(C,S,u): A,B=u[:NM],u[NM:2*NM]; return (Mc@(C*A-S*B).T+Ms@(S*A+C*B).T).T.astype('f4')
def specials(e):
    sp=[x.tocsr() for x in specimgs(e.j,e.v,e.Gm,e.EP,e.zi,e.npix)]; return sp,np.stack([(lambda q:q-q.mean(0))(x@e.QW) for x in sp])
def model(e,u,bn,sp,spn,B):
    X=coef(e.C,e.S,u); M=X@B.T
    for q,x in enumerate(sp): a=np.asarray(x.todense()); M+=(u[2*NM+q]*(a-a.mean(0))).astype('f4')
    nu=(bn-X@e.Gn-np.einsum('q,qtk->tk',u[2*NM:],spn))@e.Ni; M+=(nu@e.Q.T).astype('f4'); return M
def fakes():
    """same moons in both visits: list per batch of dict(a,l1,l2,f (visit 1 scale),h,k,kind)"""
    rng=np.random.default_rng(20261225); q=np.load(WD+'limits.npz'); out=[]
    for k in range(4):
        L=[]
        def far(a,l,v,dmin):
            x=a*np.cos(np.radians(l)),a*np.sin(np.radians(l))
            return all(np.hypot(x[0]-p['a']*np.cos(np.radians(p['l%d'%v])),x[1]-p['a']*np.sin(np.radians(p['l%d'%v])))>dmin for p in L)
        def okm(a,l,v): 
            d=lambda c:abs((l-c+180)%360-180)
            return not((a>48500 and d({1:352.2,2:291.1}[v])<16) or (a>51800 and d({1:293.2,2:196.9}[v])<16) or (46900<a<47900 and d({1:208.8,2:247.8}[v])<8) or (v==2 and 46500<a<49000 and d(134.8)<8))
        def add(kind,a,f):
            for _ in range(5000):
                l1,l2=rng.uniform(0,360,2)
                if far(a,l1,1,4000) and far(a,l2,2,4000) and okm(a,l1,1) and okm(a,l2,2): break
            else: return
            ec=rng.uniform(0,.001) if len(L)%2 else 0.; w=rng.uniform(0,2*np.pi); L.append(dict(kind=kind,a=float(a),l1=l1,l2=l2,f=float(f),h=ec*np.sin(w),k=ec*np.cos(w)))
        for f in (4,5,6,7,9,12,17.5,17.5): add('alpha',44825.,f)
        for f in (3.5,4.2,5,6,7,8,10,10): add('beta',45738.,f)
        for i in range(34):
            a=41000+(i+rng.uniform(0,1))*13500/34
            if abs(a-44825)<350: a+=700*(1 if a>44825 else -1)
            if abs(a-45738)<350: a+=700*(1 if a>45738 else -1)
            add('zone',a,min(60.,np.interp(a,q['a'],q['joint1sig'])*7*rng.uniform(.6,1.6)))
        out.append(L)
    return out
def fpath(e,p):
    return e.path(0,0,el=[p['a'],np.radians(p['l%d'%e.v]),p['h'],p['k'],0,0])
