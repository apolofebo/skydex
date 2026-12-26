import numpy as np,os,json
from jplephem.spk import SPK
H=os.path.expanduser('work/data/'); C=299792.458; AU=1.495978707e8; ARC=206264.80624709636
GM=5.793951322e6; J2=3.509291e-3; J4=-3.5522e-5; RE=25559.
PRA,PDE=np.radians(77.311327),np.radians(15.172795)
N=np.array([np.cos(PDE)*np.cos(PRA),np.cos(PDE)*np.sin(PRA),np.sin(PDE)]); E1=np.cross([0,0,1.],N); E1/=np.linalg.norm(E1); E2=np.cross(N,E1)
_K={}
def kern():
    q=os.getpid()
    if q not in _K: _K[q]=SPK.open(H+'spk/ura115x.bsp')
    return _K[q]
IDS=dict(Cordelia=706,Ophelia=707,Bianca=708,Cressida=709,Desdemona=710,Juliet=711,Portia=712,Rosalind=713,Belinda=714,Puck=715,Perdita=725,Mab=726,Cupid=727)
SEMI=dict(Cordelia=49752,Ophelia=53763,U28=57844-1600,Bianca=59166,Cressida=61767,Desdemona=62658,Juliet=64358,Portia=66097,Rosalind=69927,Cupid=74392,Belinda=75256,Perdita=76417,Puck=86004,Mab=97736,Miranda=129858,Ariel=190930,Umbriel=265982,Titania=436282,Oberon=583449)
def tdb(mjd_utc): return np.asarray(mjd_utc)+2400000.5+69.184/86400
def seg(a,b,jd): return np.asarray(kern()[a,b].compute(jd))[:3]
def uranus(jd): return seg(0,7,jd)+seg(7,799,jd)
def meanmotion(a):
    """rad/s, mean motion of a near-circular equatorial orbit of geometric radius a (km)"""
    x=RE/a; return np.sqrt(GM/a**3*(1+1.5*J2*x**2-15/8.*J4*x**4))
class Obs:
    """geometry of one exposure as function of UTC MJD"""
    def __init__(s,meta):
        s.m=meta; s.t0=meta['MJD-AVG']; s.p=np.array([meta['JWST_X'],meta['JWST_Y'],meta['JWST_Z']]); s.v=np.array([meta['JWST_DX'],meta['JWST_DY'],meta['JWST_DZ']])
        j=uranus(tdb(s.t0)); lt=0
        for _ in range(4): r=uranus(tdb(s.t0)-lt/86400)-s.p; lt=np.linalg.norm(r)/C
        s.lt=lt; s.d=np.linalg.norm(r); s.rho=r/s.d; s.P=np.cross([0,0,1.],s.rho); s.P/=np.linalg.norm(s.P); s.Q=np.cross(s.rho,s.P)
        s.B=np.degrees(np.arcsin(-s.rho@N))
    def radec(s): return np.degrees(np.arctan2(s.rho[1],s.rho[0]))%360,np.degrees(np.arcsin(s.rho[2]))
    def proj(s,r):
        """r (3,...) km Uranus-centred ICRF -> xi,eta arcsec"""
        z=1+np.tensordot(s.rho,r,1)/s.d; return np.tensordot(s.P,r,1)/s.d/z*ARC,np.tensordot(s.Q,r,1)/s.d/z*ARC
    def emit(s,mjd): return tdb(mjd)-s.lt/86400
    def moon(s,name,mjd):
        jd=s.emit(np.atleast_1d(mjd)); return seg(7,IDS[name],jd)-seg(7,799,jd)
def circ(a,lam): return a*(np.multiply.outer(E1,np.cos(lam))+np.multiply.outer(E2,np.sin(lam)))
def lon(r): return np.degrees(np.arctan2(E2@r,E1@r))%360
def terms(u,v,n=5): return [u**i*v**j for i in range(n+1) for j in range(n+1-i)]
class Cam:
    """sky offset (arcsec) <-> 0-based pixel; ideal frame of the FULL aperture, y axis at position angle pa"""
    def __init__(s,ch,pa,scale=1.0):
        z=np.load(H+'dist_%s.npz'%ch); s.cx,s.cy,s.fx,s.fy,s.norm=z['cx'],z['cy'],z['fx'],z['fy'],float(z['norm']); s.pa=np.radians(pa); s.k=scale
    def pix2idl(s,x,y):
        T=terms((x-1023.5)/1024,(y-1023.5)/1024); return sum(c*t for c,t in zip(s.fx,T)),sum(c*t for c,t in zip(s.fy,T))
    def idl2pix(s,u,v):
        T=terms(u/s.norm,v/s.norm); return sum(c*t for c,t in zip(s.cx,T)),sum(c*t for c,t in zip(s.cy,T))
    def sky2pix(s,xi,eta,x0,y0):
        u0,v0=s.pix2idl(x0,y0); c,q=np.cos(s.pa),np.sin(s.pa); return s.idl2pix(u0+s.k*(-xi*c+eta*q),v0+s.k*(xi*q+eta*c))
    def pix2sky(s,x,y,x0,y0):
        u0,v0=s.pix2idl(x0,y0); u,v=s.pix2idl(x,y); u,v=(u-u0)/s.k,(v-v0)/s.k; c,q=np.cos(s.pa),np.sin(s.pa); return -u*c+v*q,u*q+v*c
def meta(ch,j): return json.load(open(H+'diff/%s_%02d.json'%(ch,j)))
TF=10.73677
def dtimes(m,y=1023.5):
    """UTC MJD of the mid-time of each group difference (ni,9) for a pixel in sci row y"""
    k=np.arange(9); return np.array(m['int_start'])[:,None]+((2*k+1)*TF+(2047-y)/2048*TF)[None]/86400
if __name__=='__main__':
    for j in (1,10,11,16):
        m=meta('sw',j); o=Obs(m); print(j,m['DATE-BEG'],'lt %.1f d %.4f AU'%(o.lt,o.d/AU),'B %.3f'%o.B,'radec',o.radec(),'targ',m['TARG_RA'],m['TARG_DEC'],'PA',m['PA_APER'],'mt',m['mt_med'],'km/px %.1f'%(0.0307/ARC*o.d))
    for n in IDS:
        r=o.moon(n,o.t0)[:,0]; print(n,'a %.0f'%np.linalg.norm(r),'lon %.2f'%lon(r),'z %.0f'%(N@r))
