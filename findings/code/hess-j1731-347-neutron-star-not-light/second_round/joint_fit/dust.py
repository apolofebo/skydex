# dust.py: dust layout -> Psi(v), the one function that fixes both the X-ray halo images and the light lost from the spectra
# v = 40.7 um * k[1/arcsec]/E[keV];  Psi(v) = sum_i T_i (1 - g_amax((1-x_i) v));  halo transform at energy E = exp(-tau1(E) Psi(v))
import sys; sys.dont_write_bytecode=True
import numpy as np
for p in ('work/halo','work/distance'):
    if p not in sys.path: sys.path.insert(0,p)
from model import gdust,_rho,tau1,Rad,khat_king,AS
from dl2 import curves,FINE,NODES,BL,lay2
V0=1.239842e-3/AS/(2*np.pi)
AM=np.round(np.arange(.20,.3501,.01),2)
VF=np.r_[0,np.geomspace(1e-3,400,500)]; LV=np.log(VF[1:]); dLV=LV[1]-LV[0]
Gt=np.array([np.interp(VF,_rho,gdust(amax=a),right=0.) for a in AM])
VJ=np.geomspace(.03,60,16)
import os
CUR=curves()[os.environ.get('CURVE','decaps6')]; ED=np.r_[0,FINE,5.0]; SB=.30
# parameter vector q (last axis): D, lf=ln(f/0.10), s1..s4 (block ln-shift in units of 30%), xl, Tl, amax
def sheets(q):
    q=np.atleast_2d(q); D=q[:,:1]; e=np.minimum(ED[None],D); a=np.interp(e,NODES,CUR); m=.5*(e[:,1:]+e[:,:-1]); dA=np.diff(a,axis=1)
    b=np.clip(np.searchsorted(BL,m)-1,0,3); s=np.exp(SB*np.take_along_axis(q[:,2:6],b,1)); T=.10*np.exp(q[:,1:2])*s*dA; x=np.minimum(m/D,.995)
    return np.c_[x,q[:,6]],np.c_[T,q[:,7]],np.c_[dA*s,q[:,7]/(.10*np.exp(q[:,1]))]
def psi(q,v=VJ):
    q=np.atleast_2d(q); x,T,_=sheets(q); u=(1-x)[:,:,None]*v; l=np.clip((np.log(np.maximum(u,1e-30))-LV[0])/dLV,0,len(LV)-1.001); i=l.astype(int); w=l-i
    a=np.clip((q[:,8]-.20)/.01,0,len(AM)-1.001); j=a.astype(int); wa=(a-j)[:,None,None]; j=j[:,None,None]
    g=(Gt[j,i+1]*(1-w)+Gt[j,i+2]*w)*(1-wa)+(Gt[j+1,i+1]*(1-w)+Gt[j+1,i+2]*w)*wa
    return (T[:,:,None]*(1-g)).sum(1)
def tolay(q):
    x,T,_=sheets(q); return [(round(float(a),4),float(t)) for a,t in zip(x[0],T[0]) if t>1e-5]
# ---- exact loss of light in a circle of radius Rap, minus halo light that falls in the background region
KG=dict(pn=(5.85,1.60),mos1=(5.0,1.47),mos2=(5.0,1.47),acis=(0.5,1.8))
WIDE=os.environ.get('WIDE','')!=''
EL=np.array(([.35,.45,.57] if WIDE else [])+[.7,.85,1.,1.15,1.3,1.5,1.75,2.,2.3,2.7,3.2,4.,5.,7.])
_R={}
def loss(q,cam,Rap,bkg,v=np.r_[1e-4,np.geomspace(1e-3,300,260)]):
    """-ln(kept share) at EL. bkg=('ann',r1,r2) or ('circ',offset) ; q one parameter vector"""
    key=(cam,Rap,bkg)
    if key not in _R:
        R=[Rap]+([bkg[1],bkg[2]] if bkg[0]=='ann' else [bkg[1]-25,bkg[1]+25] if bkg[0]=='circ' else [])
        rad=Rad(R,dk=5e-4,kmax=3.) if cam!='acis' else Rad(R,dk=2e-3,kmax=40.); kh=khat_king(rad.k,*KG[cam]); _R[key]=(rad,kh,rad.enc(kh),R)
    rad,kh,e0,R=_R[key]; P=psi(q,v)[0]; o=[]
    for E in EL:
        F=rad.enc((np.exp(-float(tau1(E))*np.interp(V0*rad.k/E,v,P)))*kh); d=np.exp(-float(tau1(E))*P[-1]); f=F[0]
        if len(R)>1: h=(F-d*e0); f=f-(h[2]-h[1])*Rap**2/(R[2]**2-R[1]**2)
        o.append(-np.log(f/e0[0]))
    return np.array(o)
