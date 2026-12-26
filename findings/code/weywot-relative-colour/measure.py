"""Native-pixel forced photometry of Weywot at published astrometric offsets."""
import numpy as np
import pandas as pd
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import gaussian_filter,map_coordinates
from scipy.optimize import least_squares
from source import ROOT
from functools import lru_cache

META=pd.read_csv(ROOT/'frames.csv')
AST=pd.read_csv(ROOT/'astrometry.csv').set_index('visit')
BANDS=('F606W','F814W')
VISITS=list(AST.index)
IM=np.loadtxt(ROOT/'pixels.csv',delimiter=',').reshape(-1,39,39)
P=np.loadtxt(ROOT/'psfs.csv',delimiter=',').reshape(3,101,101)
Y,X=np.mgrid[-19:20,-19:20]
GRID=np.arange(-50,51)/4
def point(band,mix=.5):
    return P[2] if band=='F814W' else (1-mix)*P[0]+mix*P[1]
def spline(z):
    return RectBivariateSpline(GRID,GRID,z)
@lru_cache(maxsize=50)
def response(band,mix=.5,blur=0.):
    a=point(band,mix)
    if blur>0:
        a=gaussian_filter(a,4*blur)
    return spline(a)
def primary(im,r,mix=.5,good=None):
    u=np.hypot(X,Y)<=4.8
    if good is not None:u&=good
    x,y=X[u],Y[u]
    sky=np.median(im)
    z=im[u]
    sigma=np.sqrt(.75**2+np.maximum(z,0)/7)
    p=point(r.band,mix)
    def func(par):
        a,b,F,c,s=par
        q=spline(gaussian_filter(p,4*s)).ev(y-b,x-a)
        return (q*F+c-z)/sigma
    start=[0.,0.,max(np.sum(z-sky),3000),sky,.20]
    fit=least_squares(func,start,bounds=([-1.5,-1.5,2000.,-6.,.025],[1.5,1.5,50000.,25.,.75]),
                     x_scale='jac',loss='soft_l1',f_scale=2.5)
    return fit.x
def bases(mix=.5):
    return np.array([primary(IM[r.Index],r,mix) for r in META.itertuples()])
def direction(row):
    mat=np.array([[row.xx,row.xy],[row.yx,row.yy]])
    u=AST.loc[row.visit,['east','north']].to_numpy(dtype=float)
    return np.linalg.solve(mat,u)
def fit_moon(r,z,para,uv,mix=.5,R=3.4,blur=0.,method='local',frame=None,gradient=True,robust=True,good=None):
    a,b,F,c,s=para
    X0,Y0=X-a,Y-b
    dx,dy=X0-uv[0],Y0-uv[1]
    use=np.hypot(dx,dy)<R
    if good is not None:use&=good
    x,y=dx[use],dy[use]
    signal=z[use]
    if method=='half':
        signal=signal-map_coordinates(z,[19+2*b-Y[use],19+2*a-X[use]],order=3)
    if method=='template':
        signal=signal-frame[use]
    if method=='model':
        signal=signal-F*response(r.band,mix,s).ev(Y0[use],X0[use])
    vals=response(r.band,mix,blur).ev(y,x)
    A=np.column_stack([vals,np.ones(len(vals)),x,y]) if gradient else np.column_stack([vals,np.ones(len(vals))])
    w=np.ones(len(y))
    for _ in range(4 if robust else 1):
        coeff=np.linalg.lstsq(A*w[:,None],signal*w,rcond=None)[0]
        resid=signal-A@coeff
        w=(1+(resid/4.)**2)**(-.5)
    return coeff[0]/F,coeff[1],np.median(abs(resid)),coeff[0]
def template(row,par):
    i=row.Index
    ix=META.index[(META.visit!=row.visit)&(META.band==row.band)]
    return np.median([map_coordinates(IM[j],[Y+19+par[j,1]-par[i,1],X+19+par[j,0]-par[i,0]],order=3)
                      *par[i,2]/par[j,2] for j in ix],axis=0)

def analyse(par,mix=.5,R=3.4,blur=0.,method='local',gradient=True,robust=True):
    rows=[]
    for r in META.itertuples():
        if r.visit not in VISITS:continue
        i=r.Index;uv=direction(r)
        extra=template(r,par) if method=='template' else None
        vals=fit_moon(r,IM[i],par[i],uv,mix,R,blur,method,extra,gradient,robust)
        rows.append([r.id,r.visit,r.band,r.pair,*uv,*par[i],*vals])
    return pd.DataFrame(rows,columns='id visit band pair dx dy a b F c s ratio baseline mad moon'.split())

def colors(s):
    t=s.pivot(index=['visit','pair'],columns='band',values='ratio')
    return -2.5*np.log10(t.F606W/t.F814W)

