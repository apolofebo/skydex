"""joint fit of ring brightness patterns K_r(phi,t)=sum_k K_{r,k}(phi) exp(i k kappa t) in the frame co-moving with each ring, all exposures of a visit together, static scene free per exposure and 12 nuisance terms free per time step"""
import sys,os,time,pickle,numpy as np
sys.path.insert(0,os.path.expanduser('work/code')); from geom import *; WD=os.path.expanduser('work/wD/'); O=os.path.expanduser('work/out/')
RN=['6','5','4','alpha','beta','eta','gamma','delta','lambda','epsilon']; RA=[41837.092,42234.893,42571.124,44718.473,45661.056,47176.0,47626.170,48300.227,50026.557,51149.279]
WP=np.array([2.762,2.6716,2.598,2.1855,2.0308,1.81,1.7515,1.666,1.47,1.3633]); ND=np.array([np.degrees(meanmotion(a))*86400 for a in RA])
OC,OO,OX=1074.5227,956.4184,776.584   # Cordelia, Ophelia, Cressida mean motions (deg/day)
class Red:
    def __init__(s,js,tag=''):
        s.js=js; s.G=[];s.b=[];s.tg=[];s.c2=0;s.np=0;s.KN=[]
        for j in js:
            d=np.load(WD+'r%02d.npz'%j); Nn=d['Nn']+np.diag(1e-7*np.diag(d['Nn'])); K=np.linalg.solve(Nn,d['Gn'].T.astype('f8')); s.G.append((d['G']-(d['Gn']@K).astype('f4'))); 
            q=np.load(WD+'b%s%02d.npz'%(tag,j)) if tag else d
            s.b.append(q['b']-q['bn']@K); s.tg.append(d['tg']); s.c2+=q['c2'].sum()-np.einsum('ij,ij',q['bn']@np.linalg.inv(Nn),q['bn']); s.np+=89*int((d['w']>0).sum()); s.KN.append((np.linalg.inv(Nn),d['Gn']))
        s.K=len(s.G[0]); s.MF=(s.K//len(RN)-1)//2
    def ic(s,r,m): k=np.asarray(r)*(2*s.MF+1); return k+m,k+s.MF+m
def modeset(kk,Mmax):
    """list of (ring, m, omega deg/day): kk dict ring-> list of k (multiples of the epicyclic frequency)"""
    L=[]
    for r,nme in enumerate(RN):
        for m in range(0,Mmax.get(nme,Mmax['*'])+1):
            for k in kk.get(nme,kk['*']):
                if m==0 and k<=0: continue
                ka=ND[r]-WP[r]; L.append((r,m,m*ND[r]+k*ka))
    return L
def extra():
    L=[]; e=RN.index('epsilon'); d=RN.index('delta'); g=RN.index('gamma'); h=RN.index('eta')
    for a in (-2,-1,0,1,2): L+= [(e,24+a,24*OC),(e,14+a,14*OO),(e,48+a,48*OC),(e,28+a,28*OO)]
    for a in (-4,-2,0,2,4): L+=[(d,23+a,23*OC+a/2*2*562.516)]
    return L
def phases(tg,om): ph=np.radians(np.multiply.outer(tg,om)); C=np.cos(ph); S=np.sin(ph); return (C-C.mean(0)).astype('f4'),(S-S.mean(0)).astype('f4')
def build(R,modes,rhs=True,bs=None):
    n=len(modes); ri=np.array([q[0] for q in modes]); mm=np.array([q[1] for q in modes]); om=np.array([q[2] for q in modes],float); c,sn=R.ic(ri,mm); z=mm==0; N=np.zeros((2*n,2*n),'f8'); h=np.zeros(2*n)
    for G,bj,tg in zip(R.G,bs or R.b,R.tg):
        C,S=phases(tg,om); Gcc=G[np.ix_(c,c)].copy(); Gcs=G[np.ix_(c,sn)].copy(); Gss=G[np.ix_(sn,sn)].copy()
        # for m=0 the "sin" column is absent: pattern A cos(wt)-B sin(wt)
        Gcs[:,z]=0; Gss[z]=0; Gss[:,z]=0
        CC=C.T@C; CS=C.T@S; SS=S.T@S
        N[:n,:n]+=Gcc*CC+Gcs*CS+Gcs.T*CS.T+Gss*SS; N[:n,n:]+=-Gcc*CS+Gcs*CC-Gcs.T*SS+Gss*CS.T; N[n:,n:]+=Gcc*SS-Gcs*CS.T-Gcs.T*CS+Gss*CC
        bc=bj[:,c]; bs_=np.where(z,0,bj[:,sn]); h[:n]+=(C*bc+S*bs_).sum(0); h[n:]+=(-S*bc+C*bs_).sum(0)
    N[n:,:n]=N[:n,n:].T; return N,h
def solve(N,h,sig):
    P=np.tile(1/np.asarray(sig)**2,2); L=np.linalg.cholesky(N+np.diag(P+1e-9*np.trace(N)/len(N))); u=np.linalg.solve(L.T,np.linalg.solve(L,h)); return u,float(u@(2*h-N@u)),L
def coefs(R,modes,u,tg):
    """time series of ring Fourier coefficients (nt,K) for solution u"""
    n=len(modes); ri=np.array([q[0] for q in modes]); mm=np.array([q[1] for q in modes]); om=np.array([q[2] for q in modes],float); c,sn=R.ic(ri,mm); C,S=phases(tg,om); A,B=u[:n],u[n:]; X=np.zeros((len(tg),R.K),'f4'); XC=C*A-S*B; XS=S*A+C*B; XS[:,mm==0]=0
    T=np.zeros((R.K,len(tg)),'f4'); np.add.at(T,c,XC.T); np.add.at(T,sn,np.where(mm[:,None]==0,0,XS.T)); return T.T
