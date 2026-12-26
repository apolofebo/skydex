"""Do the eclipses change with time? One shared star shape; per sector either the tilt of the orbit (impact parameter) or a dilution is free."""
import numpy as np,sys,pandas as pd
from astropy.io import fits
from scipy.optimize import least_squares
from light import model,P0,Pi,T
SEC=[14,40,41,53,54,74,75,80,81,82]
def load(s,kind='SAP'):
    h=fits.open(f'qlp/158631654_{s}_SPOC.fits');d=h[1].data;C=h[1].header.get('CROWDSAP',1.);t=d['TIME'].astype(float);q=d['QUALITY']==0
    if kind=='QLP':
        a=fits.getdata(f'qlp/158631654_{s}_QLP.fits',1);_,i,j=np.intersect1d(a['CADENCENO'],d['CADENCENO'],return_indices=True);f=np.full(len(t),np.nan);f[j]=a['SAP_FLUX'][i];C=1.
    else:f=d['SAP_FLUX' if kind=='SAP' else 'PDCSAP_FLUX'].astype(float);C=C if kind=='SAP' else 1.
    g=q&np.isfinite(t)&np.isfinite(f)&(f>0);t,f=t[g],f[g];m=np.median(f);f=(f-(1-C)*m)/(C*m)
    off=np.median(T[(T.sector==s)&(T.secondary==0)&T.inlier].obs_oc_s)/86400;t=t-off;dt=np.median(np.diff(t));ph=((t-P0)/Pi+.25)%1-.25
    # slow trend: running median of light outside eclipses (1.787 d window)
    out=(abs(ph)>.055)&(abs(ph-.5)>.055);w=.6;c=np.polyfit(((t-t.mean())/10)[out],f[out],4);f=f/np.polyval(c,(t-t.mean())/10)
    b=np.floor(ph/.0025).astype(int);u,i,n=np.unique(b,return_inverse=True,return_counts=True);md=np.array([np.median(f[i==k]) for k in range(len(u))]);r=abs(f-md[i]);s0=1.4826*np.median(r);k=r<5*s0+.004;t,f,ph,i=t[k],f[k],ph[k],i[k]
    n=np.maximum(np.bincount(i,minlength=len(u)),0);z=n>1;F=(np.bincount(i,f,len(u))/np.maximum(n,1))[z];X=(np.bincount(i,ph,len(u))/np.maximum(n,1))[z];return X,F,np.hypot(s0/np.sqrt(n[z]),4e-4),dt,C
def resid(x,s,D,l3):
    X,F,e,dt,_=D;ra,k,b,J,dil,dt0=x;m=model([ra,k,b,J,l3],P0+X*Pi-dt0,dt);m=1+(m-1)*dil;p=2*np.pi*X
    A=np.c_[np.ones(len(X)),np.cos(p),np.sin(p),np.cos(2*p),np.sin(2*p)]*m[:,None];c=np.linalg.lstsq(A/e[:,None],F/e,rcond=None)[0];return (F-A@c)/e
def run(D,mode,l3=.016,drop=()):
    S=[s for s in D if s not in drop];n=len(S)
    def f(z):
        ra,k,b,J=z[:4];v=z[4:4+n];o=z[4+n:4+2*n]*1e-3;R=[]
        for j,s in enumerate(S):R.append(resid((ra,k,b+(v[j] if mode=='b' else 0),J,1+(v[j] if mode=='dil' else 0),o[j]),s,D[s],l3))
        return np.r_[np.concatenate(R),v.sum()/1e-4 if mode!='none' else v]
    r=least_squares(f,np.r_[.175,.79,.984,.373,np.zeros(2*n)],x_scale=np.r_[.01,.05,.01,.02,np.full(n,.01),np.ones(n)],loss='soft_l1');J=np.linalg.pinv(r.jac.T@r.jac);rr=f(r.x);chi=(rr**2).sum();return S,r.x,np.sqrt(np.diag(J)),chi,len(rr)
if __name__=='__main__':
    for kind in sys.argv[1:] or ['SAP','PDC','QLP']:
        D={s:load(s,kind) for s in SEC};tm=np.array([T[T.sector==s].t_mid.mean() for s in SEC])
        print('##',kind,'light share of the star in the aperture',[round(float(D[s][4]),3) for s in SEC])
        for mode in('none','dil','b'):
            S,x,e,chi,n=run(D,mode);sc=np.sqrt(chi/n);print(mode,'chi2 %.0f of %d'%(chi,n),'shape',x[:4].round(4))
            if mode!='none':
                v,ev=x[4:14],e[4:14]*max(1,sc);print('   per sector',v.round(4),'+-',ev.round(4))
                yr=(tm-3000)/365.25;w=1/np.hypot(ev,.002 if mode=='b' else .004);A=np.c_[np.ones(10),yr];C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]));q=C@((A*w[:,None]).T@(v*w));print('   slope per year %.5f +- %.5f, scatter around it %.4f'%(q[1],C[1,1]**.5,(v-A@q).std()),flush=True)
