# model.py: halo light distribution with all orders of scattering, via Hankel transforms
import numpy as np
from scipy.special import j1, kv, gamma
from astropy.io import fits
AS=np.pi/180/3600; NH0=2.1
_T=fits.getdata('work/mm/root/envs/heas/heasoft/spectral/modelData/xscat_MRN_v1.1.0.fits',1)
_q=(_T['DUSTPOS']==0)&(_T['RADEXTR']==10); _E=_T['ENERGY'][_q]; _S=_T['SIGMA'][_q]; _o=np.argsort(_E); _E=_E[_o].astype(float); _S=_S[_o].astype(float)
def tau1(E):
    """total optical depth for strength 1 (xscat MRN, NH=2.1e22)"""
    E=np.asarray(E,float); return np.where(E<=2.99,np.interp(E,_E,_S),np.interp(2.99,_E,_S)*(2.99/np.maximum(E,2.99))**2)*NH0*1e22
def Gs(z):
    z=np.clip(z,1e-9,2); r=np.sqrt(np.maximum(1-(z/2)**2,0))
    return np.where(z>=2,0,r*(1+z**2/8)+0.5*z**2*(1-(z/4)**2)*np.log(z/(2+np.sqrt(np.maximum(4-z**2,0)))))
_rho=np.concatenate([[0],np.geomspace(1e-5,2,4000)])  # um
def gdust(amin=0.005,amax=0.25,q=3.5,na=400):
    a=np.geomspace(amin,amax,na); w=a**(4-q)*a; w/=w.sum()
    g=np.array([ (w*Gs(r/a)).sum() if r>0 else 1. for r in _rho]); return g
G0=gdust()
def shat(k,E,x,g=None):   # k in 1/arcsec ; transform of the normalised single-scattering pattern of a sheet at x
    lam=1.239842e-3/E  # um
    return np.interp((1-x)*k/AS*lam/(2*np.pi),_rho,G0 if g is None else g,right=0.)
def khat_king(k,r0,al):
    n=al-1; u=np.maximum(k*r0,1e-12); return np.where(u<1e-6,1.,2/gamma(n)*(u/2)**n*kv(n,u))
class Rad:
    def __init__(s,R,dk=4e-4,kmax=4.0):
        s.k=(np.arange(int(kmax/dk))+0.5)*dk; s.dk=dk; s.R=np.asarray(R,float)
        s.J=s.R[:,None]*j1(s.R[:,None]*s.k[None,:])*dk
    def enc(s,Ik):   # enclosed fraction inside each R
        return s.J@Ik
_C={}
def oneminus(k,E,x,g=None):
    key=(len(k),round(float(k[-1]),6),round(float(E),5),x,0 if g is None else id(g))
    if key not in _C:
        if len(_C)>3000: _C.clear()
        if isinstance(x,tuple):
            xs=x[0]+(x[1]-x[0])*(np.arange(30)+0.5)/30; _C[key]=1-np.mean([shat(k,E,xx,g) for xx in xs],axis=0)
        elif x=='u':
            xs=(np.arange(40)+0.5)/40; _C[key]=1-np.mean([shat(k,E,xx,g) for xx in xs],axis=0)
        else: _C[key]=1-shat(k,E,x,g)
    return _C[key]
def expo(k,E,sheets,g=None):
    ex=0.
    for x,T in sheets: ex=ex-T*tau1(E)*oneminus(k,E,x,g)
    return np.exp(ex)*np.ones(len(k))
def expo_old(k,E,sheets,g=None):
    """sheets: list of (x,T) ; x may be 'u' (evenly spread) """
    ex=0
    for x,T in sheets:
        if x=='u':
            xs=(np.arange(40)+0.5)/40; sh=np.mean([shat(k,E,xx,g) for xx in xs],axis=0)
        else: sh=shat(k,E,x,g)
        ex=ex-T*tau1(E)*(1-sh)
    return np.exp(ex)
if __name__=='__main__':
    from phys import sig_out
    R=np.array([10,30,60,120,240,600.]); rad=Rad(R)
    for E in (1.0,1.5,2.0,3.0):
        for x in (0.5,0.9):
            # weak-scattering check of the transform vs direct integration, with a narrow blur
            T=1e-3; I=expo(rad.k,E,[(x,T)])*khat_king(rad.k,1.0,3.0); f=rad.enc(I); f0=rad.enc(khat_king(rad.k,1.0,3.0))
            so,tot=sig_out(R/(1-x),E); print(E,x,'transform out-frac',np.round((f0-f)/(T*tau1(E)),4),'direct',np.round(so/tot,4))
