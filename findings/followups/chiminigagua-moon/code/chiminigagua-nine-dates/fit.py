"""Fit two point sources in individual native HST detector cutouts without an orbit prior."""
import numpy as np
import pandas as pd
from scipy.interpolate import RectBivariateSpline
from scipy.optimize import least_squares
from scipy.ndimage import gaussian_filter
from rebuild import ROOT,FOCI,LOC

def library():
    out={}
    for tag in LOC:
        s=np.loadtxt(ROOT/('psf_'+tag+'.csv'),delimiter=',').reshape(-1,81,81)/1.e6
        t=np.arange(-40,41)/4
        for foc,p in zip(FOCI,s):
            out[tag,foc]=RectBivariateSpline(t,t,p)
    return out

PSF=library()
Y,X=np.mgrid[-8:9,-8:9]
K=np.hypot(X,Y)<7.
x,y=X[K].astype(float),Y[K].astype(float)
GRID=np.linspace(-208.,208.,105)
N,E=np.meshgrid(GRID,GRID,indexing='ij')
MASK=(np.hypot(N,E)>=57)&(np.hypot(N,E)<=205)

def matrix(r):
    return np.array([[r.xx,r.xy],[r.yx,r.yy]])

def profile(psf,X,Y):
    return psf.ev(np.clip(Y,-10,10),np.clip(X,-10,10))

def calc(w,psf):
    # Position, brightness, constant background and optional relative offset and flux.
    a,b,F,c=w[:4]
    zz=F*profile(psf,x-a,y-b)+c
    if len(w)>4:
        l,m,g=w[4:]
        zz+=F*g*profile(psf,x-a-l,y-b-m)
    return zz

def joint(r,z,f,guess=None,prior=None,scale=3.):
    psf=PSF[r.template,f]
    sigma=np.sqrt(r.sky+16+np.maximum(z,0))
    def fun(w):
        return (calc(w,psf)-z)/sigma
    if guess is None:
        start=[0.,0.,max(3000.,np.median(z[np.hypot(x,y)<=1])*10),0.]
        bounds=([-.85,-.85,500,-120],[.85,.85,1.e5,120])
    else:
        l,m=np.linalg.solve(matrix(r),guess)
        a,b,F,c=prior
        start=[*prior,l,m,.06]
        bounds=([a-.40,b-.40,.7*F,-120,l-1.30,m-1.30,0.],
                [a+.40,b+.40,1.3*F,120,l+1.30,m+1.30,.16])
    return least_squares(fun,start,bounds=bounds,loss='cauchy',f_scale=scale,x_scale='jac',max_nfev=35)

def scan(r,z,single,f):
    # Capped excess in detector counts, projected to a common east/north grid.
    from scipy.ndimage import map_coordinates
    w=single.x
    v=np.zeros_like(X,dtype=float)
    b=z-calc(w,PSF[r.template,f])
    v[K]=np.clip(b/w[2],-.012,.012)
    u,vv=(np.linalg.inv(matrix(r))@np.stack([E.ravel(),N.ravel()])).reshape(2,*E.shape)
    return map_coordinates(gaussian_filter(v,.7),[vv+8+w[1],u+8+w[0]],order=1)

def peak(grid):
    i=np.unravel_index(np.argmax(np.where(MASK,grid,-np.inf)),N.shape)
    return np.array([E[i],N[i]])

def pair(r,z,singles,seed,scale=3.):
    results=[]
    for f,s in singles.items():
        m=joint(r,z,f,seed,s.x,scale=scale)
        results.append((m.cost,f,m))
    return min(results,key=lambda v:v[0])

def fit_all():
    tab=pd.read_csv(ROOT/'frames.csv')
    data=np.loadtxt(ROOT/'detector.csv',delimiter=',').reshape(-1,17,17)[:,K]
    results=[]
    for (visit,broad),part in tab.groupby(['visit',tab.filt=='F350LP']):
        trials={}
        grids=[]
        for r in part.itertuples():
            z=data[r.Index]
            trials[r.id]={f:joint(r,z,f) for f in FOCI}
            f,s=min(trials[r.id].items(),key=lambda a:a[1].cost)
            grids.append(scan(r,z,s,f))
        seed=peak(np.median(grids,axis=0))
        for r,g in zip(part.itertuples(),grids):
            single=trials[r.id]
            f,s=min(single.items(),key=lambda a:a[1].cost)
            loss,k,m=pair(r,data[r.Index],single,seed)
            mat=matrix(r)
            offset=mat@m.x[4:6]
            results.append([r.id,visit,r.filt,r.mjd,*seed,*peak(g),f,k,s.cost,loss,s.cost-loss,
                            *offset,np.linalg.norm(offset),*m.x])
        print(visit,'F350LP' if broad else 'colour',seed,flush=True)
    return pd.DataFrame(results,columns='id visit filt mjd start_E start_N individual_E individual_N focus1 focus2 cost1 cost2 improvement E N separation x y flux bg dx dy ratio'.split())

if __name__=='__main__':
    t=fit_all()
    t.to_csv(ROOT/'fits.csv',index=False,float_format='%.11g')
    print(t[['id','start_E','start_N','individual_E','individual_N','E','N','ratio','improvement']].round(3).to_string(index=False))
