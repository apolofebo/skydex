"""free waves of a narrow ring: (w - (m+k) n(x) - (-k) pw... ) ; w = m n(x) + k kappa(x) - k L, L_ij = -G lam_j/(kappa d_ij^2)"""
import numpy as np, functools
from data import ND,KP
from geom import meanmotion,GM,J2,J4,RE
from scipy.special import k1 as BK1, kn
A0=47626.17; DAY=86400.; G=6.674e-20 # km^3/kg/s^2
def kap(a): x=RE/a; return np.sqrt(GM/a**3*(1-1.5*J2*x**2+45/8.*J4*x**4))
h=1.; DN=np.degrees((meanmotion(A0+h)-meanmotion(A0-h))/2/h)*DAY; DKn=np.degrees((kap(A0+h)-kap(A0-h))/2/h)*DAY; KAP=kap(A0)
@functools.lru_cache(None)
def Lunit(N,prof,azi_m=0,smooth=0.):
    """operator for width 1 km and mean Sigma 1 g/cm2 = 1e7 kg... returns deg/day; scales as Sigma/W ; x in units of W"""
    x=(np.arange(N)+.5)/N-.5; dx=1./N
    s={'uni':np.ones(N),'par':1.5*(1-4*x**2),'ell':np.sqrt(np.maximum(1-4*x**2,0))*4/np.pi,'U':.25+9*x**2}[prof]; s=s/s.mean()
    d=x[:,None]-x[None]; np.fill_diagonal(d,1.); q=1/d**2
    if azi_m: # line-mass kernel along azimuth: K-Bessel correction (d in units W=3.38)
        y=np.abs(d)*3.38*azi_m/A0; q=q*y**2*(kn(0,y)+kn(1,y)/y)  # K1' magnitude
    np.fill_diagonal(q,0.); q=q*s[None]*dx; Sig=1e7 # kg/km2 per g/cm2 -> 1 g/cm2 =10 kg/m2=1e7 kg/km2
    L=np.diag(q.sum(1))-q; return x,s,np.degrees(G*Sig*L/KAP)*DAY
def modes(m,k,Sig,W,N=60,prof='uni',extra=None,azi=False):
    """offset (deg/day) of eigenfrequencies from w0 at A0; returns sorted so fundamental first, and eigenvectors"""
    x,s,L=Lunit(N,prof,m if azi else 0); d=(m*DN+k*DKn)*W*x; H=np.diag(d)-k*L*Sig/W
    if extra is not None: H=H+np.diag(extra(x))
    r=np.sqrt(s/N); S=H*r[:,None]/r[None]; e,v=np.linalg.eigh((S+S.T)/2); 
    if k>0: e=e[::-1];v=v[:,::-1]
    return x*W,e,v,r
def f0(m,k,Sig,W,**kw): return modes(m,k,Sig,W,**kw)[1][0]
if __name__=='__main__':
    print('dn/da %.5f dk/da %.5f deg/day/km'%(DN,DKn),'-1.5n/a',-1.5*ND[6]/A0)
    for N in (20,40,80,160,320): print(N,[round(f0(m,k,80,3.38,N=N),4) for m,k in ((5,-1),(10,-1),(20,-1),(50,-1),(5,1),(20,1),(50,1))])
    print('azi',[round(f0(m,k,80,3.38,N=80,azi=True),4) for m,k in ((5,-1),(10,-1),(20,-1),(50,-1),(5,1),(20,1),(50,1))])
    # continuum check: infinite sheet
    N=400; x,s,L=Lunit(N,'uni'); 
    for c in (8,16): z=np.cos(2*np.pi*c*x); print('kr check',(L@z)[N//2+0]/z[N//2], np.degrees(np.pi*G*1e7*2*np.pi*c/KAP)*DAY)
    for S in (20,45,80,160): print(S,'k-1',[round(f0(m,-1,S,3.38),3) for m in (2,3,5,10,20,30,50)],'k+1',[round(f0(m,1,S,3.38),3) for m in (0,1,2,5,10,20,30,50)])
