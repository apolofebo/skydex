"""Geometry and aperture integrals for single NIRSpec cubes."""
import numpy as np
from scipy.ndimage import gaussian_filter,map_coordinates
from scipy.signal import fftconvolve
from scipy.special import j0
from functools import cache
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
def area(x,y,rs,ns=12):
    xs=np.arange(ns)/ns-.5+.5/ns
    xx=x[:,:,None,None]+xs[None,None,:,None]
    yy=y[:,:,None,None]+xs[None,None,None,:]
    frac=np.sort(np.hypot(xx,yy).reshape(*x.shape,-1),axis=-1)
    return np.stack([np.mean(frac<r,axis=-1) for r in rs])


R=np.array([1.,1.25,1.5,1.75,2.,2.2,2.5,3.,3.5,4.,4.5,5.,5.5,6.,8.,10.])
IC,IO=2,9

def apertures(x,y):
    # Fraction of each pixel inside the radius, then mean-attenuation correction.
    areas=area(x,y,R,ns=20)
    sky=areas[-1]-areas[-3]
    sky=sky/sky.sum()
    masks=areas-areas.sum((1,2))[:,None,None]*sky
    return masks,sky

def kernel(x,y,rmax=np.inf,ns=24):
    """Pixel mean of projected steady 1/r^2 isotropic shell with a finite outer radius."""
    offsets=(np.arange(ns)+.5)/ns-.5
    r=np.hypot(x[:,:,None,None]+offsets[:,None],y[:,:,None,None]+offsets[None,:])
    return np.mean(np.arccos(np.minimum(1,r/rmax))/np.maximum(r,1e-6),axis=(2,3))

@cache
def airy_grid():
    """Radial 1/rho brightness convolved with an ideal circular aperture."""
    # For f(R)=1/R, the radial Fourier transform in cycles/pixel is 1/f.
    # After multiplying by the incoherent circular transfer function, the
    # factor of f in the inverse Hankel transform cancels.
    u,a=np.polynomial.legendre.leggauss(192)
    u=(1+u)/2
    fc=6.5/3.31283e-6*np.deg2rad(.1/3600.)
    transfer=2/np.pi*(np.arccos(u)-u*np.sqrt(1-u*u))
    r=np.linspace(0,50.,10001)
    b=2*np.pi*fc*j0(2*np.pi*fc*r[:,None]*u)@(a/2*transfer)
    return r,b

def airy(x,y,ns=12):
    offsets=(np.arange(ns)+.5)/ns-.5
    r=np.hypot(x[:,:,None,None]+offsets[:,None],y[:,:,None,None]+offsets[None,:])
    return np.mean(np.interp(r,*airy_grid()),axis=(2,3))

def models(x,y,continuum):
    # A finite, oversampled numerical integral for the ideal projected wind.
    # Evaluate convolution on an odd kernel to avoid a half-pixel shift.
    dp=np.hypot(x,y)
    proxy=np.where(dp<5.5,np.maximum(continuum,0),0.)
    yk,xk=np.mgrid[-18:19,-18:19]
    results={'continuum':continuum,'unblurred':kernel(x,y),'airy':airy(x,y)}
    for rmax,key in [(np.inf,'wind'),(10.,'r10'),(6.,'r06'),(4.,'r04'),(2.,'r02')]:
        wind=kernel(xk,yk,rmax)
        results[key]=fftconvolve(proxy,wind,mode='same')
    return results

def growth(images,masks):
    return np.asarray(images).reshape(-1,masks.shape[1]*masks.shape[2])@masks.reshape(len(masks),-1).T
