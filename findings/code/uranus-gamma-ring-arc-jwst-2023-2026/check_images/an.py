import numpy as np,glob,sys
from numpy.linalg import solve,inv
O='work/xR1/'; NN=180; NAMES=['beta','eta','gamma','delta','eps']; RT=dict(eta=1163.8,gamma=1147.33,delta=1123.4); KP=dict(eta=1163.8-1.83,gamma=1145.58,delta=1123.4-1.66,beta=0,eps=0)
from scipy.linalg import cho_factor,cho_solve
SETS=dict(V1=['v%02d'%i for i in range(1,11)],V2=['v%02d'%i for i in range(11,17)],F140M=['f%d'%i for i in range(9)])
def load(tag,s): return [dict(np.load(O+'n/%s_%s.npz'%(tag,a))) for a in SETS[s]]
# spline symbol: coefficients -> Fourier amplitudes of the ring light   L(th)=sum c_i B(th/2-i)
MM=np.arange(0,90); XI=2*np.pi*MM/NN; SPL=np.sinc(MM/NN)**4   # continuous B-spline transform
def four(c):
    """coefs (…,180) (node i centred on 2 i deg) -> complex amplitudes a_m : L=Re sum a_m exp(i m th) for m<90"""
    f=np.fft.fft(c,axis=-1)[...,:90]*2/NN*SPL; return f   # fft uses exp(-i m 2pi i/180) -> a_m
def field(a,ms,th):
    return np.tensordot(a[...,ms],np.exp(1j*np.outer(ms,th)),1)
def maps(D,prior=(20,60,150,60,200)):
    out=[]
    for d in D:
        H=d['H'].astype('f8')/d['c2']; b=d['b']/d['c2']; P=np.repeat(1/np.array(prior,float)**2,NN)*(0.1 if 1 else 1); C=inv(H+np.diag(P)); out.append((C@b,C))
    return out
def basis(t,name,static,kp=None,dn=0.):
    k=np.radians((KP[name] if kp is None else kp)*t); return ([np.cos(k),np.sin(k)]+([1.] if static else [])) if KP[name] else [1.]
def glob_fit(D,static=False,prior=(20,60,150,60,200),kp=None,simb=None,scale=1.):
    """all exposures of a date: C cos + D sin (+E) per node for eta, gamma, delta; beta and epsilon free per exposure (marginalised)"""
    idx=[1,2,3]; nb=2+static; n=3*nb*NN; A=np.zeros((n,n)); B=np.zeros(n); sel=np.r_[NN:4*NN]; oth=np.r_[0:NN,4*NN:5*NN]
    for q,d in enumerate(D):
        H=d['H'].astype('f8')/d['c2']; b=(d['b'] if simb is None else simb[q])/d['c2']; Hoo=H[np.ix_(oth,oth)]+np.eye(len(oth))*1e-4; cf=cho_factor(Hoo); X=cho_solve(cf,H[np.ix_(oth,sel)]); Hs=H[np.ix_(sel,sel)]-H[np.ix_(sel,oth)]@X; bs=b[sel]-X.T@b[oth]
        W=np.zeros((3*NN,n))
        for i,r in enumerate(idx):
            for k,c in enumerate(basis(float(d['t']),NAMES[r],static,kp)): W[i*NN:(i+1)*NN,(i*nb+k)*NN:(i*nb+k+1)*NN]=c*np.eye(NN)
        A+=W.T@Hs@W; B+=W.T@bs
    P=np.concatenate([np.full(nb*NN,1/(scale*prior[r])**2) for r in idx]); C=inv(A+np.diag(P)); return (C@B).reshape(3,nb,NN),C
def fam(x):
    """x (ring) (nb,180) -> A+, A-  amplitudes per m, in the ring frame at the reference epoch"""
    f=four(x); c,d=f[...,0,:],f[...,1,:]; return (c+1j*d)/2,(c-1j*d)/2
def smooth(p,sig,dth):
    n=p.shape[-1]; k=np.fft.fftfreq(n,1/n)*np.radians(1); g=np.exp(-.5*(np.fft.fftfreq(n,1/n)*np.radians(sig))**2); return np.fft.ifft(np.fft.fft(p,axis=-1)*g,axis=-1).real
