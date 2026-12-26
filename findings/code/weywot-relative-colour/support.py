"""Aperture check, common astrometric perturbations and published comparison."""
import numpy as np
import pandas as pd
from measure import ROOT,IM,META,VISITS,AST,X,Y,direction,fit_moon
from tests import read,stat,NAMES,reference

def offsets():
    par=read('centres').values
    rows=list(META.iloc[:12].itertuples())
    delta=[IM[r.Index]-reference(r,par) for r in rows]
    rng=np.random.default_rng(814606)
    d=AST[['err_E','err_N']].values
    out=[]
    for draw in range(256):
        shift=rng.normal(size=d.shape)*d
        data=[]
        for r,z in zip(rows,delta):
            i=r.Index
            uv=direction(r)+np.linalg.solve([[r.xx,r.xy],[r.yx,r.yy]],shift[i//4])
            data.append(fit_moon(r,z,par[i],uv)[0])
        out.append([draw,*shift.ravel(),*stat(data)])
    return pd.DataFrame(out,columns=['draw','E10','N10','E15','N15','E20','N20',*NAMES])
def sweep():
    """Stress test the unmodeled intra-visit motion at 0.23 arcsec per day."""
    par=read('centres').values
    rows=list(META.iloc[:12].itertuples())
    delta=[IM[r.Index]-reference(r,par) for r in rows]
    mid=META.groupby('visit').mjd.mean()
    out=[]
    for degree in range(0,360,15):
        angle=np.radians(degree)
        speed=.23*np.array([np.cos(angle),np.sin(angle)])
        data=[]
        for r,z in zip(rows,delta):
            i=r.Index
            disp=(-1)**(i//4)*speed*(r.mjd-mid[r.visit])
            uv=direction(r)+np.linalg.solve([[r.xx,r.xy],[r.yx,r.yy]],disp)
            data.append(fit_moon(r,z,par[i],uv)[0])
        out.append([degree,*stat(data)])
    return pd.DataFrame(out,columns=['angle_from_east',*NAMES])
def apertures():
    par=read('centres').values
    rows=list(META.iloc[:12].itertuples())
    delta=[IM[r.Index]-reference(r,par) for r in rows]
    fractions=(np.arange(12)+.5)/12-.5
    def mask(x,y,radius):
        return np.mean((X[:,:,None,None]-x+fractions)**2+
                       (Y[:,:,None,None]-y+fractions[:,None])**2<radius**2,axis=(2,3))
    out=[]
    for radius in (1.25,1.6,2.,2.4):
        data=[]
        for r,z in zip(rows,delta):
            i=r.Index
            a,b=par[i,:2]
            x,y=direction(r)+[a,b]
            rr=np.hypot(X-x,Y-y)
            moon=np.sum(mask(x,y,radius)*(z-np.median(z[(rr>2.8)&(rr<4.5)])))
            primary=np.sum(mask(a,b,radius)*(IM[i]-np.median(IM[i])))
            data.append(moon/primary)
        out.append([radius,*stat(data),*data])
    return pd.DataFrame(out,columns=['radius',*NAMES,*[r.id for r in rows]])
if __name__=='__main__':
    for key,fn in [('apertures',apertures),('offsets',offsets),('sweep',sweep)]:
        z=fn()
        z.to_csv(ROOT/(key+'.csv'),index=False,float_format='%.9g')
        print(key,np.percentile(z.color,[16,50,84]),z[NAMES].head().round(4))
