"""Locate the light of each event on the Kepler pixels.

For each event: remove the quiet star (cubic in time plus image motion, fitted before and after the event),
fit the pixel response function to the extra light with real noise weights, and compare with where the star sits.
"""
import numpy as np, sys, os, glob
from numba import njit
from astropy.io import fits

NS = 76; PRE = 34
HD = np.dtype([('id','<i4'),('kic','<i4'),('quarter','<i4'),('channel','<i4'),('nx','<i4'),('ny','<i4'),('col0','<i4'),('row0','<i4'),('cad0','<i4'),
  ('ra','<f8'),('dec','<f8'),('crpix1','<f8'),('crpix2','<f8'),('crval1','<f8'),('crval2','<f8'),('cdelt1','<f8'),('cdelt2','<f8'),
  ('pc11','<f8'),('pc12','<f8'),('pc21','<f8'),('pc22','<f8'),('kepmag','<f8'),('time','<f8',(NS,)),('q','<i4',(NS,)),('p1','<f4',(NS,)),('p2','<f4',(NS,))])

def records(fn):
    buf = np.memmap(fn, dtype=np.uint8, mode='r'); o = 0; n = len(buf)
    while o + HD.itemsize <= n:
        h = np.frombuffer(buf[o:o+HD.itemsize].tobytes(), dtype=HD)[0]; o += HD.itemsize
        npx = int(h['nx'])*int(h['ny'])
        m = np.frombuffer(buf[o:o+4*npx].tobytes(), dtype='<i4').reshape(h['ny'], h['nx']); o += 4*npx
        f = np.frombuffer(buf[o:o+12*NS*npx].tobytes(), dtype='<f4').reshape(3, NS, h['ny'], h['nx']); o += 12*NS*npx
        yield h, m, f[0], f[1], f[2]

MODS = [2,3,4] + list(range(6,21)) + [22,23,24]
_prf = {}
def prf_channel(ch):
    if ch not in _prf:
        mod = MODS[(ch-1)//4]; out = (ch-1) % 4 + 1
        with fits.open(f'./prf/kplr{mod:02d}.{out}_2011265_prf.fits') as h:
            d = np.array([h[i].data for i in range(1,6)], dtype=np.float64)
            c1 = np.array([h[i].header['CRVAL1P'] for i in range(1,6)]); c2 = np.array([h[i].header['CRVAL2P'] for i in range(1,6)])
            s1 = h[1].header['CDELT1P']; s2 = h[1].header['CDELT2P']
        _prf[ch] = (d, c1, c2, s1, s2)
    return _prf[ch]

@njit(cache=True)
def combine(d, w):
    r = np.zeros(d.shape[1:]); s = 0.0
    for k in range(d.shape[0]):
        for i in range(d.shape[1]):
            for j in range(d.shape[2]): r[i,j] += d[k,i,j]*w[k]
    for i in range(r.shape[0]):
        for j in range(r.shape[1]): s += r[i,j]
    return r, s

def prf_at(ch, col, row):
    d, c1, c2, s1, s2 = prf_channel(ch)
    w = 1/np.maximum(np.hypot(col-c1, row-c2), 1e-6)
    r, s = combine(d, w)
    return r/(s*s1*s2), s1, s2

@njit(cache=True)
def evalprf(P, s1, s2, nx, ny, x, y):
    """pixel (i=row, j=col) centres sit at integer coordinates; star at column x, row y (pixels of the stamp)"""
    n1 = P.shape[1]; n2 = P.shape[0]
    out = np.zeros((ny, nx))
    for i in range(ny):
        v = (i-y)/s2 + n2/2 - 0.5
        for j in range(nx):
            u = (j-x)/s1 + n1/2 - 0.5
            iu = int(np.floor(u)); iv = int(np.floor(v))
            if iu < 0 or iv < 0 or iu >= n1-1 or iv >= n2-1: continue
            fu = u-iu; fv = v-iv
            out[i,j] = (P[iv,iu]*(1-fu)+P[iv,iu+1]*fu)*(1-fv) + (P[iv+1,iu]*(1-fu)+P[iv+1,iu+1]*fu)*fv
    return out

@njit(cache=True)
def chi2lin(M, D, W):
    """best a, b in a*M + b with weights W; returns chi2, a, b"""
    sw=smm=sm=sd=smd=sdd=0.0
    for i in range(D.shape[0]):
        for j in range(D.shape[1]):
            w=W[i,j]
            if w<=0: continue
            m=M[i,j]; d=D[i,j]
            sw+=w; sm+=w*m; smm+=w*m*m; sd+=w*d; smd+=w*m*d; sdd+=w*d*d
    det=smm*sw-sm*sm
    if det<=0: return 1e30,0.0,0.0
    a=(smd*sw-sm*sd)/det; b=(smm*sd-sm*smd)/det
    return sdd-a*smd-b*sd, a, b

@njit(cache=True)
def gridfit(P, s1, s2, D, W, x0, x1, y0, y1, step):
    ny, nx = D.shape
    best=1e30; bx=by=0.0
    x=x0
    while x<=x1:
        y=y0
        while y<=y1:
            c,a,b = chi2lin(evalprf(P,s1,s2,nx,ny,x,y),D,W)
            if a>0 and c<best: best=c; bx=x; by=y
            y+=step
        x+=step
    return best,bx,by

@njit(cache=True)
def refine(P, s1, s2, D, W, x, y):
    ny, nx = D.shape
    h=0.05
    f0=chi2lin(evalprf(P,s1,s2,nx,ny,x,y),D,W)[0]
    step=0.1
    for it in range(60):
        moved=False
        for dx,dy in ((step,0.),(-step,0.),(0.,step),(0.,-step),(step,step),(-step,-step),(step,-step),(-step,step)):
            f=chi2lin(evalprf(P,s1,s2,nx,ny,x+dx,y+dy),D,W)[0]
            if f<f0-1e-9: f0=f; x+=dx; y+=dy; moved=True
        if not moved:
            step/=2
            if step<0.002: break
    c=lambda a,b: chi2lin(evalprf(P,s1,s2,nx,ny,a,b),D,W)[0]
    cxx=(c(x+h,y)+c(x-h,y)-2*f0)/h**2/2; cyy=(c(x,y+h)+c(x,y-h)-2*f0)/h**2/2
    cxy=(c(x+h,y+h)+c(x-h,y-h)-c(x+h,y-h)-c(x-h,y+h))/(4*h*h)/2
    return f0,x,y,cxx,cyy,cxy

def quiet(t, fl, p1, p2, use, at):
    """fit cubic in time + image motion on the quiet cadences, predict at cadences 'at'; returns prediction and scatter"""
    tt=(t-np.nanmean(t[use]))/0.5
    A=np.stack([np.ones_like(tt),tt,tt**2,tt**3,p1-np.nanmean(p1[use]),p2-np.nanmean(p2[use])],1)
    ny,nx=fl.shape[1:]
    Y=fl.reshape(fl.shape[0],-1)
    good=np.isfinite(Y[use]).all(0)
    X=A[use]; sc=np.abs(X).max(0); sc[sc==0]=1
    C,_,rk,_=np.linalg.lstsq(X/sc,Y[use][:,good],rcond=1e-8)
    R=Y[use][:,good]-X/sc@C
    dof=max(use.sum()-rk,1)
    # robust scatter
    sd=np.sqrt((R**2).sum(0)/dof); mad=1.4826*np.median(np.abs(R),0)*np.sqrt(use.sum()/dof)
    S=np.full(nx*ny,np.nan); S[good]=np.where(mad>0,np.minimum(sd,1.3*mad),sd)
    Pm=np.full((len(at),nx*ny),np.nan); Pm[:,good]=A[at]/sc@C
    return Pm.reshape(len(at),ny,nx), S.reshape(ny,nx)

def world2pix(h, ra, dec):
    d2r=np.pi/180
    ra0,de0=h['crval1']*d2r,h['crval2']*d2r; r,d=np.asarray(ra)*d2r,np.asarray(dec)*d2r
    cosc=np.sin(de0)*np.sin(d)+np.cos(de0)*np.cos(d)*np.cos(r-ra0)
    xi=np.cos(d)*np.sin(r-ra0)/cosc/d2r; et=(np.cos(de0)*np.sin(d)-np.sin(de0)*np.cos(d)*np.cos(r-ra0))/cosc/d2r
    # xi = cdelt1*(pc11*dx+pc12*dy); eta = cdelt2*(pc21*dx+pc22*dy)
    M=np.array([[h['cdelt1']*h['pc11'],h['cdelt1']*h['pc12']],[h['cdelt2']*h['pc21'],h['cdelt2']*h['pc22']]])
    dx,dy=np.linalg.inv(M)@np.stack([np.atleast_1d(xi),np.atleast_1d(et)])
    return dx+h['crpix1']-1, dy+h['crpix2']-1, M*3600   # 0-based pixel, matrix pixel -> arcsec (east, north)

def locate(h, mask, fl, er, cr, pair, sign=1, star=None, neigh=None, npts=2):
    """pair: cadence of the first of the two highest points. returns dict"""
    cad=np.arange(NS)+h['cad0']-PRE
    k0=PRE; kp=int(pair-h['cad0']+PRE)
    ok=np.isfinite(h['time'])&(h['q']>=0)&((h['q']&1130799)==0)&np.isfinite(h['p1'])&np.isfinite(h['p2'])
    ok&=np.isfinite(fl).any((1,2))
    use=ok.copy(); use[k0-2:k0+max(npts,2)+4]=False
    lo=max(0,k0-29); hi=min(NS,k0+max(npts,2)+4+27)
    use[:lo]=False; use[hi:]=False
    if use.sum()<18 or use[:k0].sum()<6 or use[k0:].sum()<6: return None
    if kp+1>=NS or not (ok[kp] and ok[kp+1]): return None
    at=np.array([kp,kp+1])
    t=np.where(np.isfinite(h['time']),h['time'],0)
    p1=np.where(np.isfinite(h['p1']),h['p1'],0).astype(float); p2=np.where(np.isfinite(h['p2']),h['p2'],0).astype(float)
    pred,S=quiet(t,fl.astype(float),p1,p2,use,at)
    D2=sign*(fl[at]-pred); D=D2.sum(0)
    W=np.where(np.isfinite(D)&np.isfinite(S)&(S>0),1/(2*S**2),0)
    if (W>0).sum()<8: return None
    D=np.where(W>0,D,0)
    ny,nx=D.shape
    P,s1,s2=prf_at(int(h['channel']),h['col0']+nx/2,h['row0']+ny/2)
    # star position from the quiet image
    Q=np.nanmedian(fl[use],0); WQ=np.where(np.isfinite(Q),1/np.maximum(np.nan_to_num(Q),20.),0); Q=np.nan_to_num(Q)
    wx,wy,Mt=world2pix(h,h['ra'],h['dec'])
    sx,sy=float(wx[0]),float(wy[0])
    out=dict(id=int(h['id']),kic=int(h['kic']),quarter=int(h['quarter']),channel=int(h['channel']),nx=nx,ny=ny,wx=sx,wy=sy)
    if star is not None:
        gx,gy,_=world2pix(h,star[0],star[1]); sx,sy=float(gx[0]),float(gy[0])
    out['gx'],out['gy']=sx,sy
    cq,qx,qy,_,_,_=refine(P,s1,s2,Q,WQ,sx,sy)
    out['qx'],out['qy']=qx,qy
    # event position: grid over the stamp and refine
    c,gx,gy=gridfit(P,s1,s2,D,W,-0.5,nx-0.5,-0.5,ny-0.5,0.25)
    c,x,y,cxx,cyy,cxy=refine(P,s1,s2,D,W,gx,gy)
    ndof=(W>0).sum()-4
    ca,aa,bb=chi2lin(evalprf(P,s1,s2,nx,ny,x,y),D,W)
    c0,a0,b0=chi2lin(evalprf(P,s1,s2,nx,ny,sx,sy),D,W)
    cst,ast,bst=chi2lin(evalprf(P,s1,s2,nx,ny,qx,qy),D,W)
    cn,_,_=chi2lin(np.zeros_like(D)+1e-9*np.random.rand(ny,nx),D,W)
    out.update(chi=c,ndof=int(ndof),x=x,y=y,cxx=cxx,cyy=cyy,cxy=cxy,amp=aa,chi_g=c0,amp_g=a0,chi_q=cst,amp_q=ast,chi_null=cn,
               starflux=float(np.nansum(np.where(mask&2,Q,0))))
    # separate cadences
    for i in range(2):
        Di=np.where(W>0,D2[i],0); Wi=2*W
        ci,xi,yi,a1,a2,a3=refine(P,s1,s2,Di,Wi,x,y)
        ci0,ai0,_=chi2lin(evalprf(P,s1,s2,nx,ny,sx,sy),Di,Wi)
        out.update({f'x{i}':xi,f'y{i}':yi,f'chi{i}':ci,f'chi{i}_g':ci0,f'amp{i}_g':ai0})
    e=Mt@np.array([x-sx,y-sy]); out['dE'],out['dN']=float(e[0]),float(e[1])
    e=Mt@np.array([x-qx,y-qy]); out['dEq'],out['dNq']=float(e[0]),float(e[1])
    # largest cosmic-ray correction in the two cadences inside the aperture, relative to the event light
    crv=np.nan_to_num(cr[at]); out['cr']=float(np.abs(crv).sum()/max(abs(aa),1e-9))
    if neigh is not None and len(neigh):
        nxp,nyp,_=world2pix(h,neigh[:,0],neigh[:,1])
        res=[]
        for a,b in zip(nxp,nyp):
            cc,am,_=chi2lin(evalprf(P,s1,s2,nx,ny,float(a),float(b)),D,W); res.append(cc if am>0 else 1e30)
        out['nchi']=np.array(res)
    out['_D']=D; out['_W']=W; out['_Mt']=Mt
    return out
