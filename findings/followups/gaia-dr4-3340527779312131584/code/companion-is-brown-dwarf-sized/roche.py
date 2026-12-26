"""Light curve of a star swollen by a dark companion's pull (Roche surface, gravity darkening, limb darkening): harmonics at the orbital period."""
import numpy as np
from scipy.optimize import brentq
def lc(q,fill,inc,beta=.25,u=.25,T=30000.,lam=6300e-8,n=60,ph=np.linspace(0,1,64,endpoint=False)):
    """q = M(dark)/M(star); fill = radius along the line to the companion / distance of L1; returns flux and mean radius/separation"""
    Phi=lambda x,y,z:1/np.sqrt(x*x+y*y+z*z)+q*(1/np.sqrt((1-x)**2+y*y+z*z)-x)+.5*(1+q)*(x*x+y*y)
    dx=lambda x:-1/x**2+q*(1/(1-x)**2-1)+(1+q)*x
    xl=brentq(dx,.01,.99);P0=Phi(fill*xl,0,0)
    mu=np.polynomial.legendre.leggauss(n)[0];w=np.polynomial.legendre.leggauss(n)[1];p=(np.arange(2*n)+.5)*np.pi/n;M,F=np.meshgrid(mu,p,indexing='ij');Wt=np.broadcast_to(w[:,None],M.shape)*np.pi/n;s=np.sqrt(1-M*M);l,m,v=s*np.cos(F),s*np.sin(F),M
    lo=np.full(M.shape,1e-3);hi=np.full(M.shape,fill*xl*1.0000001)
    for _ in range(50):r=(lo+hi)/2;a=Phi(r*l,r*m,r*v)>P0;lo=np.where(a,r,lo);hi=np.where(a,hi,r)
    r=(lo+hi)/2;x,y,z=r*l,r*m,r*v;d=np.sqrt((1-x)**2+y*y+z*z);gx=x/r**3+q*(-(1-x)/d**3+1)-(1+q)*x;gy=y/r**3+q*y/d**3-(1+q)*y;gz=z/r**3+q*z/d**3
    g=np.sqrt(gx**2+gy**2+gz**2);nx,ny,nz=gx/g,gy/g,gz/g;dA=r*r*Wt/(nx*l+ny*m+nz*v);tt=T*(g/((g*dA).sum()/dA.sum()))**beta;B=1/(np.exp(1.43878/lam/tt)-1);i=np.radians(inc);f=[]
    for a in 2*np.pi*ph:   # phase 0: dark companion in front of the star (nearest to us)
        c=nx*np.sin(i)*np.cos(a)+ny*np.sin(i)*np.sin(a)+nz*np.cos(i);k=c>0;f.append((B*dA*c*(1-u+u*c))[k].sum())
    f=np.array(f);return f/f.mean(),float((np.sum(r**3*Wt)/(4*np.pi))**(1/3))
def harm(f):
    c=np.fft.rfft(f)/len(f);return [-1085.7*2*c[k].real for k in(1,2,3,4)]   # mmag, cosine terms (positive = fainter at phase 0)
if __name__=='__main__':
    print('q fill inc | R/a | cos1 cos2 cos3 cos4 (mmag)')
    for q in(1.2,1.6,2.1,.8):
        for inc in(90,75,60,45):
            for T in(30000,):
                try:x=brentq(lambda fl:abs(harm(lc(q,fl,inc,T=T,n=30)[0])[1])-41.7,.3,.995)
                except ValueError:print(q,inc,'max cos2 %.1f'%harm(lc(q,.995,inc)[0])[1]);continue
                f,R=lc(q,x,inc,T=T);print(q,'%.2f'%x,inc,'| %.3f |'%R,np.round(harm(f),2))
