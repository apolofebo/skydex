"""Gaussian likelihood of the k-wave amplitudes of every (ring,m), per data set, marginalised over all other waves; amplitudes in F150W2 DN/deg (other filters scaled by kap)"""
import sys,time,pickle; sys.path.insert(0,'work/wD'); from cfg import *; from scipy.linalg import cholesky,solve_triangular,lapack
X='work/xP/'; M80=80
KL2={r:{0:M80,-1:M80,1:M80} for r in RN}
for r in ('eta','gamma','delta','epsilon'): KL2[r].update({-2:60,2:60})
KL2['delta'].update({-3:50,3:30}); KL2['epsilon'].update({-3:45,3:45}); KL2['gamma'].update({-3:40,3:40})
def mlist():
    L=[];S=[]
    for r,nme in enumerate(RN):
        ka=ND[r]-WP[r]
        for k,M in KL2[nme].items():
            for m in range(0,M+1):
                if m==0 and k<=0: continue
                if m+k<=0 and m>0 and m+k==0: continue      # static
                s=float(sigma(nme,k,np.array(float(m)))) if abs(k)<3 else .4*float(sigma(nme,int(np.sign(k)*2),np.array(float(m))))
                if (nme,abs(k)) in (('delta',3),) : s*=2
                L.append((r,m,k,m*ND[r]+k*ka)); S.append(s)
    # strong known lines get wider priors
    return np.array([l[0] for l in L]),np.array([l[1] for l in L]),np.array([l[2] for l in L]),np.array([l[3] for l in L]),np.array(S)
R_,M_,K_,W_,SG=mlist()
for q,s in {('delta',23,-1):60,('delta',2,-1):80,('delta',21,0):10,('delta',25,-2):10,('delta',27,-3):6,('delta',19,1):6,('epsilon',24,1):400,('epsilon',14,-1):300,('epsilon',23,2):150,('epsilon',25,0):150,('epsilon',13,0):150,('epsilon',15,-2):150,('epsilon',26,-1):80,('epsilon',22,3):60,('gamma',6,-1):60,('gamma',1,1):90,('gamma',0,1):120,('gamma',2,1):60}.items():
    i=np.flatnonzero((R_==RN.index(q[0]))&(M_==q[1])&(K_==q[2])); SG[i]=np.maximum(SG[i],s)
n=len(R_); cu=OFF[R_]+M_; su=OFF[R_]+np.array([MR[RN[r]] for r in R_])+M_; mz=M_==0; su[mz]=cu[mz]
KAP=dict(v=1.,f140=.155,f162=.17,f150=.355,f115=.25)
def add(N,h,j,kap,W=W_):
    if isinstance(j,str): d=np.load(X+'e_%s.npz'%j); ph=np.radians(np.multiply.outer(d['tg'],W)); C=(d['U']@np.cos(ph)).astype('f4'); S=(d['U']@np.sin(ph)).astype('f4')
    else: d=np.load('work/wD/q%02d.npz'%j); C,S=phases(d['tg'],W)
    G,b=d['G'],d['b']; Gcc=G[np.ix_(cu,cu)]; Gcs=G[np.ix_(cu,su)].copy(); Gss=G[np.ix_(su,su)].copy(); Gcs[:,mz]=0; Gss[mz]=0; Gss[:,mz]=0; CC=C.T@C; CS=C.T@S; SS=S.T@S; k2=kap*kap
    N[:n,:n]+=k2*(Gcc*CC+Gcs*CS+Gcs.T*CS.T+Gss*SS); x=k2*(-Gcc*CS+Gcs*CC-Gcs.T*SS+Gss*CS.T); N[:n,n:2*n]+=x; N[n:2*n,:n]+=x.T; N[n:2*n,n:2*n]+=k2*(Gcc*SS-Gcs*CS.T-Gcs.T*CS+Gss*CC)
    bc=b[:,cu]; bs=np.where(mz,0,b[:,su]); h[:n]+=kap*(C*bc+S*bs).sum(0); h[n:2*n]+=kap*(-S*bc+C*bs).sum(0)
    if isinstance(j,str):
        q=d['sb']; Q=np.zeros((6,2*n))
        for a in range(6): bc=q[a][:,cu]; bs=np.where(mz,0,q[a][:,su]); Q[a,:n]=(C*bc+S*bs).sum(0); Q[a,n:]=(-S*bc+C*bs).sum(0)
        dof=float(d['dof'])
    else:
        Lm,_=modes(); r0=np.array([l[0] for l in Lm]); m0=np.array([l[1] for l in Lm]); w0=np.array([l[2] for l in Lm]); n0=len(Lm); global MAP
        try: MAP
        except NameError:
            MAP=np.full(n,-1)
            for i in range(n):
                c=np.flatnonzero((r0==R_[i])&(m0==M_[i])); e=np.abs(w0[c]-W[i]); 
                if len(c) and e.min()<30: MAP[i]=c[np.argmin(e)]
        ok=MAP>=0; Q=np.zeros((6,2*n)); Q[:,:n][:,ok]=d['QS'][:,MAP[ok]]; Q[:,n:][:,ok]=d['QS'][:,n0+MAP[ok]]; dof=89.*float(np.sum(1)) ; dof=np.nan
    N[2*n:,:2*n]+=kap*Q; N[:2*n,2*n:]+=kap*Q.T; N[2*n:,2*n:]+=d['SS']; h[2*n:]+=d['SD']; return float(d['c2']),dof
SETS=dict(v1=[(j,'v') for j in range(1,11)],v2=[(j,'v') for j in range(11,17)],f140=[('%02d'%j,'f140') for j in range(9)],f162=[('%02d'%j,'f162') for j in (20,21,22,23,24,25,26,27,28)],f150=[('40','f150'),('41','f150'),('42','f115'),('43','f115')])
SETS.update(v1o=SETS['v1'][::2],v1e=SETS['v1'][1::2],v2o=SETS['v2'][::2],v2e=SETS['v2'][1::2],f140o=SETS['f140'][::2],f140e=SETS['f140'][1::2],f162o=SETS['f162'][::2],f162e=SETS['f162'][1::2],v1x=SETS['v1'][2:8],**{'v2a%d'%j:[(j,'v')] for j in range(11,17)},**{'v2b%d'%j:[(i,'v') for i in range(11,17) if i!=j] for j in range(11,17)},**{'v1a%d'%j:[(j,'v')] for j in (4,5,6)},**{'v1b%d'%j:[(i,'v') for i in range(3,9) if i!=j] for j in (4,5,6)})
def assemble(tag,W=W_):
    N=np.zeros((2*n+6,2*n+6)); h=np.zeros(2*n+6); c2=0;dof=0
    for j,f in SETS[tag]: a,b=add(N,h,j,KAP[f],W); c2+=a; dof+=b
    return N,h,c2,dof
def post(N,h,scale=1.5):
    P=np.r_[1/(SG*scale)**2,1/(SG*scale)**2,np.full(6,1e-4)]; A=N.copy(); i=np.arange(len(P)); A[i,i]+=P+3e-10*np.trace(N)/len(P)+1e-6*N[i,i]; L=cholesky(A,lower=True,overwrite_a=True,check_finite=False); C,_=lapack.dpotri(L,lower=1); C=np.tril(C)+np.tril(C,-1).T; return C@h,C,P
def groups():
    g={}
    for i in range(n): g.setdefault((R_[i],M_[i]),[]).append(i)
    return g
if __name__=='__main__':
    for tag in sys.argv[1:]:
        t=time.time(); N,h,c2,dof=assemble(tag); N[2*n:,2*n:]+=(np.eye(6)*1e9 if tag[2:3] in ("a","b") and len(tag)>3 else 0); u,C,P=post(N,h); s2=(c2-u@h)/dof if dof==dof else 1.; out={}
        for q,ix in groups().items():
            ix=np.array(ix); jx=np.r_[ix,ix+n]; Cb=C[np.ix_(jx,jx)]; Lam=np.linalg.inv(Cb)-np.diag(P[jx]); out[tuple(int(a) for a in q)]=dict(k=K_[ix],w=W_[ix],u=u[jx],C=Cb,Lam=Lam,eta=np.linalg.solve(Cb,u[jx]))
        pickle.dump(dict(u=u,var=np.diag(C)[:2*n],s2=s2,g=out),open(X+'like_%s.pkl'%tag,'wb')); sn=np.hypot(u[:n],u[n:2*n])/np.sqrt((np.diag(C)[:n]+np.diag(C)[n:2*n])/2); print(tag,'n',n,'s2 %.3f'%s2,'>5:',(sn>5).sum(),{RN[r]:int(((sn>5)&(R_==r)).sum()) for r in range(10)},'%.0f s'%(time.time()-t),flush=True)
