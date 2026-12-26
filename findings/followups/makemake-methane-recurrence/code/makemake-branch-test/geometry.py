"""Measure the source centre away from edge defects, then integrate circular apertures."""
import numpy as np
from scipy.ndimage import gaussian_filter
def centroid(im):
    q=np.nan_to_num(np.nanmedian(im,axis=0),nan=0.)
    y,x=np.indices(q.shape)
    py,px=np.unravel_index(gaussian_filter(q,.8).argmax(),q.shape)
    for _ in range(8):
        w=np.exp(-((y-py)**2+(x-px)**2)/(2*1.2**2))*np.maximum(q,0.)
        px,py=(w*x).sum()/w.sum(),(w*y).sum()/w.sum()
    return px,py
def area(x,y,rs,ns=12):
    xs=np.arange(ns)/ns-.5+.5/ns
    xx=x[:,:,None,None]+xs[None,None,:,None]
    yy=y[:,:,None,None]+xs[None,None,None,:]
    frac=np.sort(np.hypot(xx,yy).reshape(*x.shape,-1),axis=-1)
    return np.stack([np.mean(frac<r,axis=-1) for r in rs])


