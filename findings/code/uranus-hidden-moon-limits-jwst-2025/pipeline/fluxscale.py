"""absolute scale of the fluxes: photom reference (MJy/sr per DN/s), pixel area, ePSF total/peak; radius for a given reflectance"""
import sys,os,numpy as np
sys.path.insert(0,os.path.expanduser('work/wA/code')); from epsf import *; from geom import seg
PH=0.672; PIX=2.23e-14; TG=21.474
# solar flux density at 1 au, Jy, photon-weighted over F150W2 (1.0-2.35 um) from the E490 spectrum values at 1.0..2.3 um
lam=np.array([1.0,1.2,1.4,1.6,1.8,2.0,2.2,2.3]); E=np.array([743,487,342,245,167,118,80,69.])*1e6; Fn=(lam*1e-6)**2*E/2.998e8*1e26; Fs=np.trapezoid(Fn/lam,lam)/np.trapezoid(1/lam,lam); print('solar flux density at 1 au in band: %.3g Jy'%Fs)
for v,j,f,e in ((1,6,22.1,1.6),(2,14,25.3,0.6)):
    EP=np.load(O+'epsf_sw2_v%d.npy'%v); n=EP.shape[0]; Y,X=np.mgrid[:n,:n]; r=np.hypot(X-n//2,Y-n//2)/OV; tot=EP[r<=12].sum()/OV**2; m=meta('sw',j); o=Obs(m); u=uranus(o.emit(o.t0)); sun=seg(0,10,o.emit(o.t0)) if True else 0; rs=np.linalg.norm(u-sun)/AU; dl=o.d/AU; ph=np.degrees(np.arccos(np.dot(u-sun,u-o.p)/np.linalg.norm(u-sun)/np.linalg.norm(u-o.p)))
    k=tot/TG*PH*1e6*PIX*1e9; print('visit',v,'ePSF total/peak within 12 px %.3f'%tot,'nJy per DN peak %.3f'%k,'S/2025 U1 %.1f DN -> %.1f +- %.1f nJy (light inside 0.37 arcsec), %.1f nJy with 5%% more light outside'%(f,f*k,e*k,f*k*1.05),'Sun %.3f au, Webb %.3f au, phase %.2f deg'%(rs,dl,ph))
    for F in (70.,f*k*1.05):
        print('    F=%.0f nJy: radius for reflectance 0.05, 0.07, 0.10:'%F,[round(float(np.sqrt(F*1e-9*rs**2/(Fs*p))*dl*AU),2) for p in (.05,.07,.10)])
