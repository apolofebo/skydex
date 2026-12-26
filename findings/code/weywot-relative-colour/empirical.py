"""Empirical amplitude check, using Quaoar's measured image as the moon's profile."""
import numpy as np
import pandas as pd
from scipy.ndimage import map_coordinates
from measure import ROOT,META,IM,X,Y,direction
from tests import read,reference,stat,NAMES
def run():
    p=read('centres').values
    rows=list(META.iloc[:12].itertuples())
    out=[]
    for reference_kind in ['same','opposite','local']:
        for order in [1,3]:
            for rad in [2.5,3.4,4.0]:
                ratios=[]
                for r in rows:
                    i=r.Index
                    a,b=p[i,:2]
                    dx,dy=direction(r)
                    x,y=X-a-dx,Y-b-dy
                    use=np.hypot(x,y)<rad
                    raw=IM[i]
                    z=raw[use]
                    if reference_kind=='same':
                        z=z-reference(r,p)[use]
                    if reference_kind=='opposite':
                        z=z-map_coordinates(raw,[19+2*b-Y[use],19+2*a-X[use]],order=3)
                    psf=map_coordinates(raw,[19+Y[use]-dy,19+X[use]-dx],order=order)
                    A=np.column_stack((psf,np.ones(len(z)),x[use],y[use]))
                    w=np.ones_like(z)
                    for _ in range(4):
                        b0=np.linalg.lstsq(A*w[:,None],z*w,rcond=None)[0]
                        w=1/np.sqrt(1+((z-A@b0)/4.)**2)
                    ratios.append(b0[0])
                out.append([reference_kind,order,rad,*stat(ratios),*ratios])
    return pd.DataFrame(out,columns=['subtraction','order','R',*NAMES,*[r.id for r in rows]])
if __name__=='__main__':
    z=run()
    print(z.iloc[:,:10].round(4).to_string(index=False))
    z.to_csv(ROOT/'empirical.csv',index=False,float_format='%.9g')
