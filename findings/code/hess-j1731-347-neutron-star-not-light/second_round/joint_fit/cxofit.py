# cxofit.py : Chandra ACIS-I radial tables and halo fit. wing profile: Gaetz memo (Her X-1, ObsID 3662) Table D.1 psi=a (t/10")^-g exp(c t) per arcsec^2 per source count
import numpy as np, glob, sys, time
from astropy.io import fits
from model import *
from cxotab import load
H='work/halo/'
CB=[(1000,1300),(1300,1500),(1500,1700),(1700,1900),(1900,2200),(2200,2600),(2600,3000),(3000,4000),(4000,5000)]
CR=np.array([0,4,5,6.5,8.5,11,14,18,23,29,36,45,56,70,85,100,120,150,180,210,240,300.])
MAPS=['1.0-1.6','1.6-2.2','2.2-3.0','3.0-5.0']
WG=[(1.5,1.967,.744e-5,-.564e-3),(2.5,1.841,1.013e-5,-1.075e-3),(3.5,1.764,1.884e-5,-1.836e-3),(4.5,1.757,2.591e-5,-1.823e-3)]
def wing(E,R1,R2):
    E0=[w[0] for w in WG]; g=np.interp(E,E0,[w[1] for w in WG]); a=np.exp(np.interp(E,E0,[np.log(w[2]) for w in WG])); c=np.interp(E,E0,[w[3] for w in WG])
    if E<1.5: a=WG[0][2]*(E/1.5)**0.6   # weak fall below the first band centre
    t=np.linspace(R1,R2,400); y=a*(t/10)**(-g)*np.exp(c*t)*2*np.pi*t; return np.trapezoid(y,t)
def centre(d):
    hd=d['hd']; i={hd[k]:k[5:] for k in hd if k.startswith('TTYPE')}
    X,Y=dict([('9139',(4153.56,3781.88)),('22423',(4152.96,3784.75))])[str(int(hd['OBS_ID']))]
    s0=(d['energy']>700)&(d['energy']<5000)
    for it in range(6):
        s=(np.hypot(d['x']-X,d['y']-Y)<5)&s0; X,Y=d['x'][s].mean(),d['y'][s].mean()
    return X,Y
def srcs(obs):
    # pixel test on the two exposures stacked on the star, 2" cells at two phases
    out=[]
    dx=[];dy=[]
    for ob in obs:
        d=load(ob); X,Y=centre(d); s=(d['energy']>500)&(d['energy']<7000); dx.append(-(d['x'][s]-X)*.492); dy.append((d['y'][s]-Y)*.492)
    dx=np.concatenate(dx);dy=np.concatenate(dy); r=np.hypot(dx,dy); from scipy.stats import poisson
    for ph in (0,1.25):
        ed=np.arange(-300,300.1,2.5)+ph; h,_,_=np.histogram2d(dx,dy,bins=[ed,ed]); c=0.5*(ed[1:]+ed[:-1]); gx,gy=np.meshgrid(c,c,indexing='ij'); rr=np.hypot(gx,gy)
        for a,b in zip([6,9,12,16,22,30,45,70,110,160,220],[9,12,16,22,30,45,70,110,160,220,300]):
            m=(rr>=a)&(rr<b); mu=np.mean(np.sort(h[m])[:int(.97*m.sum())])*1.02; p=poisson.sf(h-1,mu); t=m&(p<2e-6)
            for i,j in zip(*np.where(t)): out.append((c[i],c[j],h[i,j],mu))
    keep=[]
    for q in sorted(out,key=lambda q:-q[2]):
        if not any(np.hypot(q[0]-k[0],q[1]-k[1])<4 for k in keep): keep.append(q)
    return keep
def tab(ob,src,bands=CB,R=CR,sector=None):
    d=load(ob); X,Y=centre(d); C=[];
    n=1220; g=(np.arange(n)-n/2+.5)*0.5; gx,gy=np.meshgrid(g,g); rr=np.hypot(gx,gy)   # 0.5" subpixels; gx = west-positive (x increasing)
    M=np.ones((n,n),bool); 
    for sx,sy,cnt,mu in src: M&=np.hypot(gx+sx,gy-sy)>(3.0 if np.hypot(sx,sy)<120 else 3.5 if np.hypot(sx,sy)<180 else 5.)
    if sector: ang=np.degrees(np.arctan2(gy,gx))%360; M&=((ang-sector[0])%360)<(sector[1]-sector[0])
    ex=[]
    for b in MAPS:
        f=glob.glob(H+f'cxo/f{ob}_{b}_thresh.expmap')[0]
        with fits.open(f) as h:
            im=h[0].data.astype(float); hd=h[0].header; cx,cy=hd['CRPIX1P'],hd['CRPIX2P']; vx,vy=hd['CRVAL1P'],hd['CRVAL2P']; dl=hd['CDELT1P']
        px=((X+g/.492-vx)/dl+cx-1); py=((Y+g/.492-vy)/dl+cy-1); ix=np.round(px).astype(int); iy=np.round(py).astype(int)
        a=np.zeros((n,n)); ox=(ix>=0)&(ix<im.shape[1]); oy=(iy>=0)&(iy<im.shape[0]); a[np.ix_(oy,ox)]=im[np.ix_(iy[oy],ix[ox])]; ex.append(a)
    ref=[np.median(a[rr<4]) for a in ex]; good=M&(ex[0]>0.3*ref[0]); j=np.digitize(rr,R)-1; nb=len(R)-1; 
    W=np.array([np.bincount(j[good&(j<nb)],weights=(a/q)[good&(j<nb)],minlength=nb)*.25 for a,q in zip(ex,ref)])
    ddx=(d['x']-X)*.492; ddy=(d['y']-Y)*.492; r=np.hypot(ddx,ddy); u=((ddx-g[0])/.5+.5).astype(int); v=((ddy-g[0])/.5+.5).astype(int); ok=(u>=0)&(v>=0)&(u<n)&(v<n)&(d['ccd_id']<4); ok[ok]&=good[v[ok],u[ok]]
    C=np.array([np.histogram(r[ok&(d['energy']>=a)&(d['energy']<b)],bins=R)[0] for a,b in bands]); Em=np.array([d['energy'][(r<4)&(d['energy']>=a)&(d['energy']<b)].mean() for a,b in bands])/1000
    Wk=np.array([W[0 if e<1.6 else 1 if e<2.2 else 2 if e<3 else 3] for e in Em])
    return dict(C=C,W=Wk,Em=Em,R=R,geo=np.pi*np.diff(R**2),ob=ob)
if __name__=='__main__':
    src=srcs(['9139','22423']); print('sources',[(round(float(a),1),round(float(b),1),int(c),round(float(m),2)) for a,b,c,m in src]); np.save(H+'cxo/src.npy',np.array(src))
    for ob in ('9139','22423'):
        try: t=tab(ob,src)
        except IndexError: print('no map',ob); continue
        np.savez(H+f'cxo/tab_{ob}.npz',**t); np.set_printoptions(linewidth=200,suppress=True); print(ob,'R',t['R']); print('cov',np.round(t['W'][0]/t['geo'],2)); 
        for k in range(len(CB)): print(CB[k],'E%.2f'%t['Em'][k],t['C'][k])
