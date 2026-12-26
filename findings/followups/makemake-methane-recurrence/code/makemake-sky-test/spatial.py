"""June image diagnostics in the individual IFU cube frame."""
from download import ROOT,cube
from spectrum import Q,filt,LINES
from scipy.ndimage import gaussian_filter,map_coordinates
import numpy as np,pandas as pd,warnings
warnings.filterwarnings('ignore',message='All-NaN slice encountered')
def centroid(im):
    q=np.nan_to_num(np.nanmedian(im,axis=0),nan=0.)
    y,x=np.indices(q.shape)
    py,px=np.unravel_index(gaussian_filter(q,.8).argmax(),q.shape)
    for _ in range(8):
        w=np.exp(-((y-py)**2+(x-px)**2)/(2*1.2**2))*np.maximum(q,0.)
        px,py=(w*x).sum()/w.sum(),(w*y).sum()/w.sum()
    return px,py
def rotated(s,b,theta):
    y,x=np.indices(s.shape[1:])
    y=y-(s.shape[1]-1)/2
    x=x-(s.shape[2]-1)/2
    c=np.cos(np.deg2rad(theta))
    v=np.sin(np.deg2rad(theta))
    p=(y*c+x*v+(b.shape[1]-1)/2,x*c-y*v+(b.shape[2]-1)/2)
    return np.stack([map_coordinates(np.nan_to_num(a),p,order=1) for a in b])
def measure(im,x,y,w):
    d=np.hypot(x,y)
    flux=(im-np.nanmedian(im[:,(d>=6)&(d<10)],axis=1)[:,None,None])*1e12*np.deg2rad(.1/3600)**2
    q=filt(w,Q)[0]
    return np.einsum('i,ijk->jk',q,np.nan_to_num(flux))
def diagnostics():
    t=pd.read_csv(ROOT/'input.csv')
    b,w0,bpa=cube(t[t.visit==16].file.item())
    rows=[]
    for r in t[t.visit==13].itertuples():
        im,w,pa=cube(r.file)
        assert np.allclose(w0,w,atol=1e-6,rtol=0)
        px,py=centroid(im)
        yy,xx=np.indices(im.shape[1:])
        x=xx-px
        y=yy-py
        dp=np.hypot(x,y)
        # The common sky has a different roll angle. Remap to the exposure grid.
        back=rotated(im,b,bpa-pa)
        wrong=rotated(im,b,pa-bpa)
        region=(dp>5)&(dp<12)
        def corr(other):
            s1=im[:,region].ravel()
            s2=other[:,region].ravel()
            m=np.isfinite(s1*s2)&(abs(s1)<1.49)&(abs(s2)<1.49)
            return np.corrcoef(s1[m],s2[m])[0,1]
        line=measure(im,x,y,w)
        added=measure(im+back,x,y,w)
        sel=(abs(xx-22)<=8)&(abs(yy-17)<=8)
        rows.append(pd.DataFrame(dict(dith=r.dith,x=xx[sel],y=yy[sel],cx=px,cy=py,
                    mx=px-r.me/100,my=py+r.mn/100,Q=line[sel],addback=added[sel],
                    corr=corr(back),reversed=corr(wrong))))
    pd.concat(rows).to_csv(ROOT/'maps.csv',index=False,float_format='%.8g')
if __name__=='__main__':diagnostics()
