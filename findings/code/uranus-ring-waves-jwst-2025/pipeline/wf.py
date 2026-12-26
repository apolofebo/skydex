"""joint fits of ring waves: every wave is ring r, azimuthal number m, inertial frequency w (deg/day, w = m x pattern speed); m=0 allowed (whole ring brightens and fades)"""
import sys,os,time,pickle,numpy as np
sys.path.insert(0,'work/code'); from geom import *; O='work/out/'; W='work/wC/'
RN=['6','5','4','alpha','beta','eta','gamma','delta','lambda','epsilon']; RA=np.array([41837.092,42234.893,42571.124,44718.473,45661.056,47176.015,47626.170,48300.227,50026.557,51149.279])
ND=np.degrees(meanmotion(RA))*86400
def kappa(a): x=RE/a; return np.degrees(np.sqrt(GM/a**3*(1-1.5*J2*x**2+45/8.*J4*x**4)))*86400
# apsidal rates (deg/day): French et al. 2024 Table 5 where measured, otherwise from the gravity field scaled to them
WD=dict(zip(RN,[2.7619579,2.6715756,2.5980293,2.1855003,2.0308229,1.8107,1.7514650,1.6665,1.4744,1.3632575])); PW=np.array([WD[r] for r in RN]); KP=ND-PW
class Red:
    def __init__(s,js,drop=()):
        s.js=js; s.G=[];s.b=[];s.tg=[];s.st=[];s.c2=0.; s.np=0
        for j in js:
            d=np.load(H+'ring/red_%02d.npz'%j); G=d['G'].astype('f8'); Nn=d['Nn']+np.diag(np.full(len(d['Nn']),1e-9*np.trace(d['Nn']))); K=np.linalg.solve(Nn,d['Gn'].T); G=G-d['Gn']@K; b=d['b']-d['bn']@K; n=len(G); G2=np.zeros((n+1,n+1)); G2[:n,:n]=G; s.G.append(G2); s.b.append(np.concatenate([b,np.zeros((len(b),1))],1)); s.tg.append(d['tg']); s.st.append(d['static']); s.c2+=d['c2'].sum()-np.einsum('ij,ij',d['bn']@np.linalg.inv(Nn),d['bn']); s.np+=9*int(d['npix'])
        s.K=n; s.MF=(n//len(RN)-1)//2; s.st=np.array(s.st); s.I0=np.median(s.st[:,np.arange(10)*(2*s.MF+1)],0); s.t0=np.mean([t.mean() for t in s.tg])
    def ic(s,r,m): r=np.asarray(r);m=np.asarray(m); k=r*(2*s.MF+1); return k+m,np.where(m>0,k+s.MF+m,s.K)
def rot(tg,w):
    ph=np.radians(np.multiply.outer(tg,np.asarray(w,float))); C=np.cos(ph).mean(1); S=np.sin(ph).mean(1); return C-C.mean(0),S-S.mean(0)
def normal(R,r,m,w,b=None,only=None):
    n=len(r); c,sn=R.ic(r,m); N=np.zeros((2*n,2*n)); h=np.zeros(2*n); bb=b or R.b
    for q,(G,bj,tg) in enumerate(zip(R.G,bb,R.tg)):
        if only is not None and q not in only: continue
        C,S=rot(tg,w); Gcc,Gcs,Gss=G[np.ix_(c,c)],G[np.ix_(c,sn)],G[np.ix_(sn,sn)]; CC=C.T@C; CS=C.T@S; SS=S.T@S
        N[:n,:n]+=Gcc*CC+Gcs*CS+Gcs.T*CS.T+Gss*SS; N[:n,n:]+=-Gcc*CS+Gcs*CC-Gcs.T*SS+Gss*CS.T; N[n:,n:]+=Gcc*SS-Gcs*CS.T-Gcs.T*CS+Gss*CC
        h[:n]+=(C*bj[:,c]+S*bj[:,sn]).sum(0); h[n:]+=(-S*bj[:,c]+C*bj[:,sn]).sum(0)
    N[n:,:n]=N[:n,n:].T; return N,h
def solve(N,h,sig):
    P=np.tile(1/np.asarray(sig,float)**2,2); L=np.linalg.cholesky(N+np.diag(P)); u=np.linalg.solve(L.T,np.linalg.solve(L,h)); return u,L,float(u@(2*h-N@u))
def resid(R,r,m,w,u,b=None):
    n=len(r); c,sn=R.ic(r,m); out=[]; A,B=u[:n],u[n:]
    for G,bj,tg in zip(R.G,b or R.b,R.tg):
        C,S=rot(tg,w); X=np.zeros((len(C),R.K+1))
        for i in range(len(C)): np.add.at(X[i],c,A*C[i]-B*S[i]); np.add.at(X[i],sn,A*S[i]+B*C[i])
        out.append(bj-X@G)
    return out
def scan1(R,b,r,m,ws):
    """chi2 gain, amplitude and phase of one added wave (ring r, number m) on a frequency grid, others fixed"""
    c,sn=R.ic(r,m); ws=np.atleast_1d(np.asarray(ws,float)); a11=np.zeros(len(ws));a12=a11.copy();a22=a11.copy();h1=a11.copy();h2=a11.copy()
    for G,bj,tg in zip(R.G,b,R.tg):
        C,S=rot(tg,ws); gc,gx,gs=G[c,c],G[c,sn],G[sn,sn]; CC,CS,SS=(C*C).sum(0),(C*S).sum(0),(S*S).sum(0)
        a11+=gc*CC+2*gx*CS+gs*SS; a22+=gc*SS-2*gx*CS+gs*CC; a12+=-gc*CS+gx*(CC-SS)+gs*CS; h1+=bj[:,c]@C+bj[:,sn]@S; h2+=-bj[:,c]@S+bj[:,sn]@C
    D=np.maximum(a11*a22-a12**2,1e-4*a11*a22); A=(a22*h1-a12*h2)/D; B=(a11*h2-a12*h1)/D; return A*h1+B*h2,A,B
if __name__=='__main__':
    v=int(sys.argv[1]); M=int(sys.argv[2]); t=time.time(); R=Red(list(range(1,11)) if v==1 else list(range(11,17))); r=[];m=[];k=[]
    for i,nme in enumerate(RN):
        for kk in ((-3,-2,-1,0,1,2,3) if nme=='epsilon' else (-2,-1,0,1,2)):
            for mm in range(0,M+1):
                if mm+kk<=0: continue     # static or negative frequency duplicates
                r.append(i);m.append(mm);k.append(kk)
    r,m,k=map(np.array,(r,m,k)); w=m*ND[r]+k*KP[r]; print('visit',v,'waves',len(r),'span %.3f d'%(R.tg[-1].max()-R.tg[0].min()),'t0 %.4f'%R.t0,'chi2/dof start %.3f'%(R.c2/R.np)); I0=np.maximum(R.I0,50)
    N,h=normal(R,r,m,w); print('normal matrix %.0f s'%(time.time()-t),flush=True); sig=0.03*I0[r]/np.sqrt(1+(m/15.)**2); u,L,g=solve(N,h,sig); Li=np.linalg.inv(L); cov=np.einsum('ij,ij->j',Li,Li); n=len(r); s2=(R.c2-g)/R.np; print('chi2/dof after %.3f'%s2,'%.0f s'%(time.time()-t)); A=np.hypot(u[:n],u[n:]); e=np.sqrt((cov[:n]+cov[n:])/2*max(s2,1)); sn=A/e
    pickle.dump(dict(r=r,m=m,k=k,w=w,u=u,e=e,I0=R.I0,s2=s2,t0=R.t0),open(W+'grid_v%d.pkl'%v,'wb'))
    for i,nme in enumerate(RN):
        print(nme,'light %.0f'%R.I0[i]); 
        for kk in sorted(set(k[r==i])): q=(r==i)&(k==kk); o=np.flatnonzero(q); o=o[np.argsort(m[o])]; print('  k=%+d '%kk+' '.join('%d:%.2f%s'%(m[x],100*A[x]/I0[i],'*' if sn[x]>10 else ('.' if sn[x]>5 else '?')) for x in o if m[x]<=52)[:900])
