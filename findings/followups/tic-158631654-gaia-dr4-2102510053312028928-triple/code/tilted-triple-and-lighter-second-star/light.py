"""Eclipse shapes in TESS (sectors 40, 41, 81): radii, light share of the second star, room for a third light."""
import numpy as np,batman
from astropy.io import fits
from scipy.optimize import least_squares
import pandas as pd
P0,Pi=3315.427436892648,1.7870428509930838;T=pd.read_csv('all_10_sector_spoc_timings.csv')
def data(s):
    d=fits.getdata(f'qlp/158631654_{s}_SPOC.fits',1);g=(d['QUALITY']==0)&np.isfinite(d['SAP_FLUX'])&np.isfinite(d['TIME']);t,f=d['TIME'][g].astype(float),d['SAP_FLUX'][g].astype(float)
    off=np.median(T[(T.sector==s)&(T.secondary==0)].obs_oc_s)/86400;return t-off,f/np.median(f),np.median(np.diff(t))
def model(x,t,exp,nl=None):
    ra,k,b,J,l3=x[:5];a=1/ra;pm=batman.TransitParams();pm.t0=0;pm.per=Pi;pm.rp=k;pm.a=a;pm.inc=np.degrees(np.arccos(b/a));pm.ecc=0;pm.w=90;pm.limb_dark='quadratic';pm.u=[.22,.30]
    ph=(t-P0+Pi/2)%Pi-Pi/2;f1=batman.TransitModel(pm,ph,supersample_factor=5,exp_time=exp).light_curve(pm)
    q=batman.TransitParams();q.t0=0;q.per=Pi;q.rp=1/k;q.a=a/k;q.inc=pm.inc;q.ecc=0;q.w=90;q.limb_dark='quadratic';q.u=[.30,.27]
    p2=(t-P0)%Pi-Pi/2;f2=batman.TransitModel(q,p2,supersample_factor=5,exp_time=exp).light_curve(q)
    L=J*k*k;return ((f1+L*f2)/(1+L))*(1-l3)+l3
def fit(l3fix=None,ss=(40,41,81)):
    D=[]
    for s in ss:
        t,f,e=data(s);D.append((t,f,e))
    def res(x,full=False):
        R=[]
        for t,f,e in D:
            m=model(np.r_[x[:4],l3fix if l3fix is not None else x[4]],t,e);ph=2*np.pi*(t-P0)/Pi;tn=2*(t-t.min())/np.ptp(t)-1
            X=np.c_[np.ones(len(t)),tn,tn**2,tn**3,tn**4,np.cos(ph),np.sin(ph),np.cos(2*ph),np.sin(2*ph)]*m[:,None];c=np.linalg.lstsq(X,f,rcond=None)[0];r=f-X@c
            R.append(r/.0006/np.sqrt(len(t)/4000))
        return np.concatenate(R)
    best=None
    for b in(.2,.6,.9):
        for k in(.5,.7):
            r=least_squares(res,[.2,k,b,.45]+([] if l3fix is not None else [.02]),x_scale=[.02,.1,.1,.1]+([] if l3fix is not None else [.05]),loss='soft_l1',bounds=([.1,.3,0,.05]+([] if l3fix is not None else [-.3]),[.4,1.2,1.4,1.2]+([] if l3fix is not None else [.5])))
            if best is None or r.cost<best.cost:best=r
    return best
if __name__=='__main__':
    G=6.674e-11;K1=93.7e3
    for l3 in(None,0.,.016,.05,.25):
        r=fit(l3);ra,k,b,J=r.x[:4];sini=np.sqrt(1-(b*ra)**2);w=2*np.pi/(Pi*86400);g2=w*K1/(sini*(ra*k)**2);L=J*k*k
        rho=3*np.pi/(G*(Pi*86400)**2)/ra**3   # (M1+M2)/R1^3
        print('third light',l3 if l3 is not None else 'free %.3f'%r.x[4],'cost %.0f'%r.cost,'R1/a %.4f R2/a %.4f b %.3f i %.1f J %.3f L2/L1 %.3f log g2 %.3f'%(ra,ra*k,b,np.degrees(np.arcsin(sini)),J,L,np.log10(g2*100)))
        for m1 in(1.4,1.6,1.8):
            f1=1.0361e-7*93.7**3*Pi/sini**3;m2=1.
            for _ in range(200):m2=(f1*(m1+m2)**2)**(1/3)
            a=((m1+m2)*(Pi/365.25)**2)**(1/3)*215.03;print('    M1 %.1f M2 %.2f R1 %.2f R2 %.2f'%(m1,m2,a*ra,a*ra*k))
