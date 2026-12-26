"""waves and co-moving clumps in the narrow rings from the reduced data of ringred.py: greedy search in (ring, m, pattern speed) with joint refits"""
import sys,os,time,pickle,numpy as np
sys.path.insert(0,os.path.expanduser('work/code')); from geom import *; O=os.path.expanduser('work/out/')
RN=['6','5','4','alpha','beta','eta','gamma','delta','lambda','epsilon']; RA=[41837.092,42234.893,42571.124,44718.473,45661.056,47176.0,47626.170,48300.227,50026.557,51149.279]
ND=np.array([np.degrees(meanmotion(a))*86400 for a in RA])
class Red:
    def __init__(s,js):
        s.js=js; s.G=[];s.b=[];s.tg=[];s.st=[];s.c2=0; s.np=0
        for j in js:
            d=np.load(H+'ring/red_%02d.npz'%j); G=d['G'].astype('f8'); Nn=d['Nn']+np.diag(np.full(len(d['Nn']),1e-9*np.trace(d['Nn']))); K=np.linalg.solve(Nn,d['Gn'].T); s.G.append(G-d['Gn']@K); s.b.append(d['b']-d['bn']@K); s.tg.append(d['tg']); s.st.append(d['static']); s.c2+=d['c2'].sum()-np.einsum('ij,ij',d['bn']@np.linalg.inv(Nn),d['bn']); s.np+=9*int(d['npix'])
        s.K=len(s.G[0]); s.MF=(s.K//len(RN)-1)//2; s.st=np.array(s.st)
    def ic(s,r,m): k=r*(2*s.MF+1); return k+m,k+s.MF+m   # indices of the cos and sin terms
def rot(tg,m,om):
    """mean-subtracted 2x2 rotation per integration (cos,sin)<-(A,B) for m*Omega (deg/day); averaged over the 9 group differences; (ni,...)"""
    ph=np.radians(np.multiply.outer(tg,np.asarray(m)*np.asarray(om))); C=np.cos(ph).mean(1); S=np.sin(ph).mean(1); return C-C.mean(0),S-S.mean(0)
def solve(R,modes,sig=None,b=None):
    """joint fit; modes: list of (ring index, m, Omega); returns u (nmode,2), cov diag, chi2 gain"""
    n=len(modes); ri=np.array([q[0] for q in modes]); mm=np.array([q[1] for q in modes]); om=np.array([q[2] for q in modes],float); c,sn=R.ic(ri,mm); N=np.zeros((2*n,2*n)); h=np.zeros(2*n); bb=b or R.b
    for G,bj,tg in zip(R.G,bb,R.tg):
        C,S=rot(tg,mm,om); Gcc,Gcs,Gss=G[np.ix_(c,c)],G[np.ix_(c,sn)],G[np.ix_(sn,sn)]
        # cos-term = A C - B S ; sin-term = A S + B C
        CC=C.T@C; CS=C.T@S; SS=S.T@S   # sums over integrations [u,v]
        N[:n,:n]+=Gcc*CC+Gcs*CS+Gcs.T*CS.T+Gss*SS
        N[:n,n:]+=-Gcc*CS+Gcs*CC-Gcs.T*SS+Gss*CS.T
        N[n:,n:]+=Gcc*SS-Gcs*CS.T-Gcs.T*CS+Gss*CC
        h[:n]+=(C*bj[:,c]+S*bj[:,sn]).sum(0); h[n:]+=(-S*bj[:,c]+C*bj[:,sn]).sum(0)
    N[n:,:n]=N[:n,n:].T; P=np.zeros(2*n) if sig is None else np.tile(1/np.asarray(sig)**2,2); L=np.linalg.cholesky(N+np.diag(P+1e-12*np.trace(N)/n)); u=np.linalg.solve(L.T,np.linalg.solve(L,h)); return np.stack([u[:n],u[n:]],1),N,h,float(u@(2*h-N@u))
def resid(R,modes,u,b=None):
    ri=np.array([q[0] for q in modes]); mm=np.array([q[1] for q in modes]); om=np.array([q[2] for q in modes],float); c,sn=R.ic(ri,mm); out=[]
    for G,bj,tg in zip(R.G,b or R.b,R.tg):
        C,S=rot(tg,mm,om); X=np.zeros((len(C),R.K)); 
        for i in range(len(C)): np.add.at(X[i],c,u[:,0]*C[i]-u[:,1]*S[i]); np.add.at(X[i],sn,u[:,0]*S[i]+u[:,1]*C[i])
        out.append(bj-X@G)
    return out
def scan(R,b,om,ms=None):
    """power of a single added wave for every ring, m, pattern speed: chi2 gain"""
    ms=np.arange(1,R.MF+1) if ms is None else np.asarray(ms); nr=len(RN); P=np.zeros((nr,len(ms),len(om))); N11=np.zeros_like(P);N12=np.zeros_like(P);N22=np.zeros_like(P);h1=np.zeros_like(P);h2=np.zeros_like(P)
    r_,m_=np.meshgrid(np.arange(nr),ms,indexing='ij'); c,sn=R.ic(r_,m_)
    for G,bj,tg in zip(R.G,b,R.tg):
        C,S=rot(tg,ms[:,None],om[None,:]) if False else (lambda ph:(np.cos(ph).mean(1),np.sin(ph).mean(1)))(np.radians(tg[:,:,None,None]*(ms[:,None]*om[None,:]))); C=C-C.mean(0); S=S-S.mean(0)
        gcc,gcs,gss=G[c,c][:,:,None],G[c,sn][:,:,None],G[sn,sn][:,:,None]; CC,CS,SS=(C*C).sum(0)[None],(C*S).sum(0)[None],(S*S).sum(0)[None]
        N11+=gcc*CC+2*gcs*CS+gss*SS; N22+=gcc*SS-2*gcs*CS+gss*CC; N12+=-gcc*CS+gcs*(CC-SS)+gss*CS
        bc,bs=bj[:,c],bj[:,sn]; h1+=np.einsum('imo,irm->rmo',C,bc)+np.einsum('imo,irm->rmo',S,bs); h2+=-np.einsum('imo,irm->rmo',S,bc)+np.einsum('imo,irm->rmo',C,bs)
    D=N11*N22-N12**2; P=(N22*h1**2-2*N12*h1*h2+N11*h2**2)/np.maximum(D,1e-3*N11*N22); A=np.sqrt(((N22*h1-N12*h2)**2+(N11*h2-N12*h1)**2))/np.maximum(D,1e-3*N11*N22); return P,A
if __name__=='__main__':
    v=int(sys.argv[1]); t=time.time(); R=Red(list(range(1,11)) if v==1 else list(range(11,17))); print('loaded %.0f s'%(time.time()-t),'chi2/dof start %.3f'%(R.c2/R.np)); I0=np.median(R.st[:,np.arange(10)*(2*R.MF+1)],0); print('ring light DN/deg',dict(zip(RN,I0.round(0)))); print('mean motions',dict(zip(RN,ND.round(1))))
    om=np.arange(400,2400,10.); modes=[]; b=R.b; used=set(); nround=int(sys.argv[2]) if len(sys.argv)>2 else 12
    for it in range(nround):
        P,A=scan(R,b,om); new=[]; Q=P.copy()
        for k in range(24):
            i=np.unravel_index(np.argmax(Q),Q.shape); pk=Q[i]
            if pk<60: break
            new.append((int(i[0]),int(i[1])+1,float(om[i[2]]),pk,A[i])); Q[:,i[1],max(0,i[2]-int(1500/(i[1]+1)/10)):i[2]+int(1500/(i[1]+1)/10)+1]=0
            if len(new)>=12: break
        if not new: break
        modes+=[q[:3] for q in new]; sig=[0.05*max(I0[q[0]],50) for q in modes]; u,N,h,g=solve(R,modes,sig); b=resid(R,modes,u); print('round',it,'n modes',len(modes),'chi2/dof %.3f'%((R.c2-g)/R.np),'%.0f s'%(time.time()-t),' | '.join('%s m=%d %.0f (%.0f)'%(RN[q[0]],q[1],q[2],np.sqrt(q[3])) for q in new[:12]),flush=True)
    am=np.hypot(u[:,0],u[:,1]); o=np.argsort(-am/np.array([max(I0[q[0]],50) for q in modes]))
    print('strongest relative to ring light'); 
    for k in o[:60]: q=modes[k]; print('%8s m=%3d speed %6.0f amp %6.1f DN/deg = %5.2f%%  phase %.1f'%(RN[q[0]],q[1],q[2],am[k],100*am[k]/max(I0[q[0]],50),np.degrees(np.arctan2(u[k,1],u[k,0]))/q[1]))
    pickle.dump(dict(modes=modes,u=u,I0=I0),open(O+'ringwave_v%d.pkl'%v,'wb'))
