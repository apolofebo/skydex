"""Eclipse times. Two discs crossing give the shape; each kind of eclipse has its own shape, each event its own time and scale."""
import numpy as np,pandas as pd,json
from scipy.optimize import least_squares
from astropy.io import fits
def over(z,a,b):
    c1=np.clip((z*z+a*a-b*b)/np.maximum(2*z*a,1e-9),-1,1);c2=np.clip((z*z+b*b-a*a)/np.maximum(2*z*b,1e-9),-1,1);return (a*a*(np.arccos(c1)-c1*np.sqrt(1-c1**2))+b*b*(np.arccos(c2)-c2*np.sqrt(1-c2**2)))/(np.pi*b*b)
def shape(x,W,k,b,ex):   # W: half-length when touching (d); k: size ratio; b: closest approach in units of r1+r2
    o=(np.arange(7)-3)/7*ex if ex>.005 else [0];s=0
    for d in o:u=(x+d)/W;z=np.sqrt(b*b+u*u*(1-b*b));s=s+over(np.minimum(z,1)*(1+k),1,k)
    return s/len(o)
EV=[('p',11,1602.215,1/48),('p',38,2356.79,1/144),('p',65,3089.2,200/86400),('s',65,3078.955,200/86400)];D=[]
for ty,s,c,ex in EV:
    z=np.load(f's{s}.npz');m=abs(z['t']-c)<.45;t,f=z['t'][m],z['psf'][m];k=abs(t-c)>.15;p=np.polyfit(t[k]-c,f[k],1);f=f/np.polyval(p,t-c);k=abs(t-c)>.15;D.append((ty,s,c,ex,t,f,np.std(f[k])))
# secondary of sector 11: frames flagged for stray light, plain aperture
h=fits.open('cache/t_s11.fits')[1].data;t=h['TIME'].astype(float);F=h['FLUX'].astype(float);m=abs(t-1614.1)<.45;bg=np.median(F[:,[0,1,13,14]][:,:,[0,1,13,14]],(1,2));f=(F[:,6:9,6:9]-np.median(F.reshape(len(F),-1),1)[:,None,None]).sum((1,2));t,f=t[m],f[m];print('S11 secondary frames',np.c_[(t-1614.1).round(3),f.round(0)][::2].tolist());
k=abs(t-1614.1)>.12;f=f/np.polyval(np.polyfit(t[k]-1614.1,f[k],2),t-1614.1);k2=abs(t-1614.1+.146)>.01;k=k&k2;D.append(('s',-11,1614.1,1/48,t[k2],f[k2],np.std(f[k])))
g=pd.read_csv('gep.csv');gt=g.g_obs_time.values+2455197.5-2457000;gm=np.median(g.g_flux);gf=g.g_flux.values/gm;ge=np.maximum(g.g_flux_error.values/gm,.012)   # model error of a perfect shape: 1.2%
G=[('p',c,(abs(gt-c)<.3)) for c in(1335.9,26.5)]+[('s',1369.95,abs(gt-1369.95)<.3)]
def res(v,full=False):
    P=dict(p=v[0:4],s=v[4:8]);r=[];n=len(D);T=v[8:8+n]
    for (ty,s,c,ex,t,f,e),x in zip(D,T):W,k,b,d=P[ty];r.append((f-1+d*shape(t-c-x,W,k,b,ex))/e)
    for (ty,c,m),x in zip(G,v[8+n:]):W,k,b,d=P[ty];r.append((gf[m]-1+d*v[-1]*shape(gt[m]-c-x,W,k,b,0))/ge[m])
    r.append([(v[-1]-1)/.05]);return np.concatenate(r)   # TESS and Gaia depths may differ by 5%
lo=[.08,.2,0,.1]+[.03,.2,0,.05]+[-.12]*5+[-.2]*3+[.7];hi=[.2,1.,.95,1]+[.15,1.,.97,1]+[.12]*5+[.2]*3+[1.3]
if __name__=='__main__':
    best=None
    for b0 in(.2,.5,.8):
        for g1 in(-.05,.05):
            r=least_squares(res,[.13,.9,b0,.6]+[.08,.9,b0,.3]+[0]*5+[0,g1,0]+[1],bounds=(lo,hi),x_scale=[.01,.1,.1,.1]*2+[.002]*8+[.05])
            print(b0,g1,round(2*r.cost,1),r.x.round(4))
            if best is None or r.cost<best.cost:best=r
    J=np.linalg.pinv(best.jac.T@best.jac);sd=np.sqrt(np.diag(J)*max(1,2*best.cost/(len(best.fun)-len(best.x))));print('chi2',2*best.cost,len(best.fun));O=[]
    P0,T0=22.1938,1602.215
    for i,(a,c) in enumerate([(f'TESS S{abs(d[1])} {d[0]}',d[2]) for d in D]+[(f'Gaia {x[0]}',x[1]) for x in G]):
        O.append((a,c+best.x[8+i],sd[8+i]));print(a,'%.4f +- %.4f d (%.1f min)'%(c+best.x[8+i],sd[8+i],sd[8+i]*1440))
    json.dump(dict(times=O,par=best.x.tolist(),sd=sd.tolist()),open('times.json','w'),indent=1)
