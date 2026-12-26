# place of the new light (free PSF fit in difference images), tied to Gaia stars in the quiet image; star against pixels of one column; both orbits; S13 and S68 too
import sys
from dn_j023100_tess_tools import *
import csv
from scipy.optimize import minimize
G=[r for r in csv.DictReader(open(W+'/gaia_ref.csv'))]; fl=lambda v: float(v) if v else 0.
def gaia(ep): 
    ra=np.array([float(g['ra'])+fl(g['pmra'])*ep/3.6e6/np.cos(np.radians(float(g['dec']))) for g in G]); de=np.array([float(g['dec'])+fl(g['pmdec'])*ep/3.6e6 for g in G]); return ra,de,np.array([fl(g['phot_rp_mean_mag']) or fl(g['phot_g_mean_mag'])-.5 for g in G])
def tie(s,ref,ep,h):
    ra,de,m=gaia(ep); x,y=s.w.all_world2pix(ra,de,0); k=(x>-1)&(x<s.nx)&(y>-1)&(y<s.ny)&(m<18.3); x,y,m=x[k],y[k],m[k]; yy,xx=np.mgrid[:s.ny,:s.nx]
    X0,Y0=s.x,s.y; b=(abs(xx-X0)<h)&(abs(yy-Y0)<h); w=1/np.sqrt(np.maximum(ref[b],0)*.3+4+(.03*np.maximum(ref[b],0))**2)
    br=m<16.6
    def mod(d,full=False):
        A=[s.psf(a+d[0],c+d[1])[b] for a,c in zip(x[br],y[br])]; z=sum(10**(-.4*(mm-20.44))*s.psf(a+d[0],c+d[1])[b] for a,c,mm in zip(x[~br],y[~br],m[~br])) if (~br).any() else 0*ref[b]
        A=np.array(A+[z,np.ones(b.sum()),(xx-X0)[b],(yy-Y0)[b]]).T; c=np.linalg.lstsq(A*w[:,None],ref[b]*w,rcond=None)[0]; r=(ref[b]-A @ c)*w; return r @ r
    o=minimize(mod,[0,0],method='Nelder-Mead',options=dict(xatol=1e-3,fatol=1e-3)); return o.x,o.fun/(b.sum()-br.sum()-6),br.sum()
def fitstar(s,D,x,y,h=4,sig=None):
    yy,xx=np.mgrid[:s.ny,:s.nx]; b=(abs(xx-x)<h)&(abs(yy-y)<h); d=D[b]; L=np.array([np.ones(b.sum()),(xx-x)[b],(yy-y)[b]]).T
    def f(p): A=np.column_stack([s.psf(p[0],p[1])[b],L]); c=np.linalg.lstsq(A,d,rcond=None)[0]; r=d-A @ c; return r @ r,c[0]
    o=minimize(lambda p:f(p)[0],[x,y],method='Nelder-Mead',options=dict(xatol=2e-3,fatol=1e-6,initial_simplex=[[x,y],[x+.4,y],[x,y+.4]])); c2,F=f(o.x)
    # rival: free pixels of one column (3 rows) and one pixel
    cx,cy=int(round(o.x[0])),int(round(o.x[1])); P=[]
    for c0 in (cx-1,cx,cx+1):
        for r0 in (cy-1,cy,cy+1): P.append(np.linalg.lstsq(np.column_stack([L]+[((xx==c0)&(yy==r0+k))[b].astype(float) for k in (-1,0,1)]),d,rcond=None))
    col=min((r[1][0] if len(r[1]) else 1e9) for r in P); non=((d-L @ np.linalg.lstsq(L,d,rcond=None)[0])**2).sum()
    return o.x,F,c2,col,non
sp={94:[('rise',3859.4,3859.85),('top1',3859.9,3861.9),('top2',3861.9,3864.),('top3',3864.,3866.),('top4',3866.,3867.8),('orbit2',3870.2,3871.6),('after',3873.5,3880)],13:[('burst',1675.35,1677.6)],68:[('burst',3162.1,3164.2)]}
qt={94:((3857.4,3859.2),(3873.5,3880.3)),13:((1672.5,1674.8),(1679.2,1681.)),68:((3157,3161.7),(3165.0,3165.3))}
R=[]
for sec in (94,13,68):
    s=Sec(sec); F=s.F-s.sky[:,None,None]; t=s.t; g=np.zeros(len(t),bool)
    for a,b in qt[sec]: g|=(t>a)&(t<b)
    ref=np.median(F[g],0); ep=(np.median(t)+2457000-2457389.0)/365.25; dt,c2,n=tie(s,ref,ep,11 if sec==94 else 7); print('S%d tie to Gaia (star minus header, pixel) %.3f %.3f  chi2 %.1f, %d stars'%(sec,*dt,c2,n))
    # noise images: quiet blocks as long as the spans, for the error of the place (same star put in)
    for nm,a,b in sp[sec]:
        k=(t>a)&(t<b); D=np.median(F[k],0)-ref; p,fx,c,col,non=fitstar(s,D,s.x+dt[0],s.y+dt[1]); q=p-dt; ra,de=s.w.all_pix2world(q[0],q[1],0)
        T=[] ; L=b-a; qq=t[g]; Fg=F[g]
        for u in np.arange(qq[0],qq[-1],min(L,.7)):
            m=(qq>u)&(qq<u+L)
            if m.sum()<.5*k.sum(): continue
            E=np.median(Fg[m],0)-ref+fx*s.psf(*p); p2=fitstar(s,E,*p)[0]; T.append(p2-p)
        T=np.array(T); er=np.sqrt((T**2).mean(0))*21 if len(T)>2 else (np.nan,np.nan)
        print('S%d %-7s flux %.2f  RA %.5f Dec %.5f  (offset from 37.7490 -79.2225: %+.2f %+.2f arcsec), wander of a put-in star x %.2f y %.2f arcsec (%d)  chi2 star %.1f column %.1f nothing %.1f'%(sec,nm,fx,ra,de,(ra-RA)*3600*np.cos(np.radians(DE)),(de-DE)*3600,*er,len(T),c,col,non))
        if sec==94 and nm in('top1','top3','orbit2','after'):
            X,Y=int(round(s.x)),int(round(s.y)); print(np.array2string(D[Y-3:Y+4,X-3:X+4],precision=1,suppress_small=True,floatmode='fixed'))
