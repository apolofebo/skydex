# TESS: drift of the galaxy against stars of similar brightness; shift coefficients per pixel from the fast jitter only.
# usage: ugc3660_tess_photometry.py SECTOR CUT.fits STARS.csv OUTPREFIX
import sys,numpy as np,pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import median_filter
from scipy.optimize import least_squares
from scipy.special import erf
sec=int(sys.argv[1]); h=fits.open(sys.argv[2]); out=sys.argv[4]
t=h[1].data['TIME'].astype(float); F=h[1].data['FLUX'].astype(np.float32); q=h[1].data['QUALITY']; w=WCS(h[2].header)
ny,nx=F.shape[1:]; ed=np.isfinite(F).mean(0)>.9
ok=np.isfinite(t)&(t>0)&(np.isfinite(F[:,ed]).mean(1)>.99)&((q&(1|2|4|8|16|32|128|2048|8192|16384))==0); ok&=np.nanmedian(F[:,ed],1)>5; print('usable frames',ok.sum(),'of',len(ok)); t,F=t[ok],F[ok].astype(float)
dt=np.median(np.diff(np.sort(t)))*1440
if dt<25: k=np.floor(t*48).astype(int); u=np.unique(k); F=np.array([np.nanmean(F[k==i],0) for i in u]); t=np.array([t[k==i].mean() for i in u])
yy,xx=np.mgrid[:ny,:nx]; g=pd.read_csv(sys.argv[3]); g=g[g.objType=='STAR'].copy(); g['x'],g['y']=w.all_world2pix(g.ra,g.dec,0)
ra0,de0=106.645066,63.848915; X0,Y0=[float(v) for v in w.all_world2pix(ra0,de0,0)]
g=g[np.hypot(g.x-X0,g.y-Y0)>3]
F=np.where(np.isfinite(F),F,np.nanmedian(F,(1,2))[:,None,None])
med0=np.median(F-np.percentile(F,20,axis=(1,2))[:,None,None],0); faint=(med0<np.percentile(med0[ed],35))&ed
u=(xx-nx/2)/nx; v=(yy-ny/2)/ny; B=np.stack([np.ones_like(u),u,v,u*u,u*v,v*v],-1); S=np.zeros_like(F); bg=np.zeros(len(t))
for i in range(len(t)):
    f=F[i]; m=faint.copy()
    for _ in range(3): c=np.linalg.lstsq(B[m],f[m],rcond=None)[0]; r=f-B@c; m=faint&(abs(r)<4*1.4826*np.median(abs(r[faint])))
    S[i]=f-B@c; bg[i]=(B@c)[int(Y0),int(X0)]
quiet=bg<np.median(bg)+max(8,3*1.4826*np.median(abs(bg-np.median(bg)))); print(f'sector {sec}: {len(t)} frames of 30 min, {quiet.sum()} with a dark sky (median {np.median(bg):.0f} e/s), BTJD {t[quiet].min():.2f}-{t[quiet].max():.2f}')
t,S,bg=t[quiet],S[quiet],bg[quiet]; R=np.median(S,0)
Ry,Rx=np.gradient(R); rr=np.hypot(xx-X0,yy-Y0); fit=ed&(rr>5)&(xx>1)&(xx<nx-2)&(yy>1)&(yy<ny-2)&(R<np.percentile(R,99.7)); M=np.stack([Rx,Ry,np.ones_like(R)],-1); C=[]
for i in range(len(t)):
    d=S[i]-R; m=fit
    for _ in range(3): c=np.linalg.lstsq(M[m],d[m],rcond=None)[0]; r=d-M@c; m=fit&(abs(r)<4*1.4826*np.median(abs(r[fit])))
    C.append(c)
C=np.array(C); dx,dy=-C[:,0],-C[:,1]
L=97
hp=lambda a: a-median_filter(a,size=(L,)+(1,)*(a.ndim-1),mode='nearest')
J=np.stack([hp(dx),hp(dy),hp(bg)],-1); cl=(abs(J)<6*1.4826*np.median(abs(J),0)+1e-9).all(1)
def psf(x0,y0,s=.8):
    a=lambda z,z0:.5*(erf((z-z0+.5)/(2**.5*s))-erf((z-z0-.5)/(2**.5*s))); return a(xx,x0)*a(yy,y0)
def cen(img,x,y,r=2.6,ms=(.55,1.5)):
    m=np.hypot(xx-x,yy-y)<r; f=lambda p:(p[2]*psf(p[0],p[1],p[4])[m]+p[3]-img[m]); s=least_squares(f,[x,y,img[m].max()*4,0,.5*(ms[0]+ms[1])],bounds=([x-2.5,y-2.5,-np.inf,-np.inf,ms[0]],[x+2.5,y+2.5,np.inf,np.inf,ms[1]])); return s.x
def curve(x,y):
    a,b=int(round(x)),int(round(y)); s=np.s_[:,b-3:b+4,a-3:a+4]; P=S[s]; T=hp(P).reshape(len(t),-1); co=np.linalg.lstsq(J[cl][:,:2],T[cl],rcond=None)[0]
    raw=P-R[s[1:]]; cor=raw-(np.stack([dx-np.median(dx),dy-np.median(dy)],-1)@co).reshape(raw.shape)
    ring=np.ones((7,7),bool); ring[1:6,1:6]=False
    ap=lambda z:z[:,1:6,1:6].sum((1,2))-25*np.median(z[:,ring],1)
    return ap(raw),ap(cor),cor,(a,b)
a=t<t.min()+4; b=t>t.max()-4
def line(l): return l[b].mean()-l[a].mean()
raw,cor,cube,(ax,ay)=curve(X0,Y0); fl=R[ay-2:ay+3,ax-2:ax+3].sum()
print(f'galaxy: 5x5 px flux {fl:.0f} e/s; last 4 d minus first 4 d: raw {line(raw):.1f}, jitter-corrected {line(cor):.1f} e/s = {100*line(cor)/fl:.2f}%')
pd.DataFrame(dict(btjd=t,raw=raw,cor=cor,sky=bg,dx=dx,dy=dy)).to_csv(out+'_lc2.csv',index=False)
r=[];cs={}
for _,s in g[(g['T']>9.5)&(g['T']<14.2)].iterrows():
    if 5<s.x<nx-6 and 5<s.y<ny-6 and ed[int(s.y)-4:int(s.y)+5,int(s.x)-4:int(s.x)+5].all():
        ra_,co_,cu,(i,j)=curve(s.x,s.y); f=R[j-2:j+3,i-2:i+3].sum(); r.append((s.ID,s['T'],s.x,s.y,f,line(ra_),line(co_),100*line(co_)/f,np.std(co_-median_filter(co_,97,mode='nearest')))); cs[s.ID]=co_
r=pd.DataFrame(r,columns='ID T x y flux raw cor pct jit'.split()); r.to_csv(out+'_stars2.csv',index=False); 
m=(r.flux>.33*fl)&(r.flux<3*fl); rs=lambda v:1.4826*np.median(abs(v-np.median(v)))
print(f'stars T 9.5-14.2: {len(r)}; within a factor 3 of the galaxy: {m.sum()}: drift median {r.cor[m].median():.1f}, robust sd {rs(r.cor[m]):.1f}, max|.| {r.cor[m].abs().max():.1f} e/s; in %: median {r.pct[m].median():.2f}, sd {rs(r.pct[m]):.2f}, largest {r.pct[m].abs().max():.2f}')
print('largest drifts among them (e/s):',r[m].reindex(r[m].cor.abs().sort_values(ascending=False).index).head(6)[['ID','T','flux','cor','pct']].round(2).to_string(index=False))
# position of the brightening
im=cube[b].mean(0)-cube[a].mean(0); full=np.zeros_like(R); full[ay-3:ay+4,ax-3:ax+4]=im
np.set_printoptions(precision=1,suppress=True,linewidth=160); print('late minus early, 7x7 px (rows upward):\n',im)
of=[]
for _,s in g[(g['T']>9.5)&(g['T']<14.5)].iterrows():
    if 5<s.x<nx-6 and 5<s.y<ny-6 and not ((np.hypot(g.x-s.x,g.y-s.y)<4)&(g.ID!=s.ID)&(g['T']<s['T']+2.5)).any():
        c=cen(R,s.x,s.y); of.append((c[0]-s.x,c[1]-s.y,c[4]))
of=np.array(of); o=np.median(of[:,:2],0); print(f'WCS from {len(of)} stars: offset {o.round(3)}, scatter {[round(rs(of[:,i]),3) for i in (0,1)]} px; PSF sigma {np.median(of[:,2]):.2f}')
sky=lambda p:[(float(z)-n)*k for z,n,k in zip(w.all_pix2world(p[0]-o[0],p[1]-o[1],0),(ra0,de0),(3600*np.cos(np.radians(de0)),3600))]
c=cen(full,X0,Y0,2.6,(np.median(of[:,2])*.9,np.median(of[:,2])*1.15)); e=sky(c); print(f'brightening (PSF width held near that of stars): {c[2]:.1f} e/s at E {e[0]:.1f}" N {e[1]:.1f}" from the Gaia nucleus')
# the same flux injected at comparison stars: how far does the residual push it?
z=[]
for ID in r[m].ID:
    s=g[g.ID==ID].iloc[0]; _,_,cu,(i,j)=curve(s.x,s.y); D=np.zeros_like(R); D[j-3:j+4,i-3:i+4]=cu[b].mean(0)-cu[a].mean(0); D+=max(20,line(cor))*psf(s.x+o[0],s.y+o[1],np.median(of[:,2]))*(np.hypot(xx-i,yy-j)<5); 
    try: c1=cen(D,s.x,s.y,2.6,(np.median(of[:,2])*.9,np.median(of[:,2])*1.15)); z.append(np.hypot(c1[0]-s.x-o[0],c1[1]-s.y-o[1])*21)
    except Exception: pass
z=np.array(z); print('same flux put on the comparison stars: found off by (arcsec) 50%% %.1f, 68%% %.1f, 90%% %.1f (n=%d)'%(*np.percentile(z,[50,68,90]),len(z)))
bi=np.arange(np.floor(t.min()),t.max()+1,2); print('2-day means:',' '.join(f'{x:.0f}:{cor[(t>=x)&(t<x+2)].mean():.1f}' for x in bi if ((t>=x)&(t<x+2)).sum()>8))
# sky test: is the rise driven by the sky level or the shift? partial fits
A=np.stack([(t-t.mean())/np.ptp(t),bg-bg.mean(),dx-dx.mean(),dy-dy.mean(),np.ones_like(t)],-1); co,_,_,_=np.linalg.lstsq(A,raw,rcond=None); print('raw curve = %.1f e/s per sector + %.3f*sky + %.0f*dx + %.0f*dy ; ranges sky %.1f, dx %.3f, dy %.3f'%(*co[:4],np.ptp(np.percentile(bg,[2,98])),np.ptp(np.percentile(dx,[2,98])),np.ptp(np.percentile(dy,[2,98]))))
hb=S[:,1:-1,1:-1][:, (R[1:-1,1:-1]<np.percentile(R[ed],20))].mean(1); print('empty sky drift last-first (e/s per px): %.2f'%line(hb))
