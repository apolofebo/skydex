# ATLAS stamps: Moffat-like star shape from the stamp's own stars, zero point from Gaia, forced flux at the place with its neighbours; 6 empty places
import numpy as np,glob,csv,json,warnings,sys; warnings.filterwarnings("ignore")
from astropy.io import fits; from astropy import log; log.setLevel("ERROR")
from astropy.wcs import WCS; from astropy.time import Time; from scipy.optimize import minimize
W=sys.argv[1]; TR,TD=float(sys.argv[2]),float(sys.argv[3]); out=sys.argv[4]
F=lambda s: float(s) if s else np.nan
G=list(csv.DictReader(open(W+'/gaia_ref.csv'))); ra,de,g,rp,col,pr,pd=[np.array([F(r[k]) for r in G]) for k in('ra','dec','phot_g_mean_mag','phot_rp_mean_mag','bp_rp','pmra','pmdec')]
ep=8.; de=de+np.nan_to_num(pd)*ep/3.6e6; ra=ra+np.nan_to_num(pr)*ep/3.6e6/np.cos(np.radians(de)); cd=np.cos(np.radians(TD))
sep=lambda r,d:3600*np.hypot((ra-r)*cd,de-d); iso=np.array([not((sep(ra[i],de[i])<12)&(sep(ra[i],de[i])>.1)&(g<g[i]+2.5)).any() for i in range(len(ra))])
NB=[(37.75530,-79.224669),(37.756076,-79.223870)] # G 19.9 star, r 20.9 galaxy
CT=[(TR+a/3600/cd,TD+b/3600) for a,b in((-16,16),(18,14),(-14,-16),(2,24),(-26,2),(22,-14))]
def psf(xx,yy,x,y,s,q,th):
    c,n=np.cos(th),np.sin(th); u=(xx-x)*c+(yy-y)*n; v=-(xx-x)*n+(yy-y)*c; r2=(u/s)**2+(v/(s*q))**2; return (1+r2/2/2.5)**-3.5*2.5/(2*np.pi*2.5*s*s*q)
def fit(im,xx,yy,P,sh,rad,no,dx=(0,0)):
    x0,y0=P[0]; b=np.hypot(xx-x0,yy-y0)<rad; A=np.array([psf(xx[b],yy[b],x+dx[0],y+dx[1],*sh) for x,y in P]+[np.ones(b.sum())]).T; d=im[b]; w=1/np.sqrt(no**2+np.maximum(d-np.median(d),0)/2.); M=A*w[:,None]; C=np.linalg.pinv(M.T @ M); X=C @ (M.T @ (d*w)); r=(d-A @ X)*w; return X[0],C[0,0]**.5,(r @ r)/max(b.sum()-len(X),1)
rows=[];bad=0;last='';M0,M1,I,N=float(sys.argv[5]),float(sys.argv[6]),int(sys.argv[7]),int(sys.argv[8]); MJ={v['product_id'].split(':')[-1].replace('.fits',''):v['mjd_start'] for v in json.load(open(W+'/atlas_fixed.json'))['data']}
for f in [f for f in sorted(glob.glob(W+'/atlas/*.fits')) if M0<=MJ[f.split('/')[-1][:-5]]<M1][I::N]:
    n=f.split('/')[-1][:-5]
    try:
        with fits.open(f) as hd: im,h=hd[0].data,hd[0].header; 
        if im is None: raise ValueError('no image')
        im=im.astype(float); im[~np.isfinite(im)]=np.nanmedian(im); w=WCS(h); ny,nx=im.shape; yy,xx=np.mgrid[:ny,:nx]; x,y=w.all_world2pix(ra,de,0); med=np.median(im); no=1.4826*np.median(abs(im-med))
        R=[i for i in np.where(iso&(g>12)&(g<17.5)&np.isfinite(col))[0] if 7<x[i]<nx-8 and 7<y[i]<ny-8]
        if len(R)<4: raise ValueError('few stars')
        br=sorted(R,key=lambda i:g[i])[:5]
        def c(p):
            if not(.5<p[0]<4 and .5<p[1]<2.): return 1e9
            return np.median([fit(im,xx,yy,[(x[i],y[i])],(p[0],p[1],p[2]),6.5,no,(p[3],p[4]))[2] for i in br])
        o=min((minimize(c,[1.1,1.,th,0,0],method='Nelder-Mead',options=dict(maxiter=90,xatol=.02,fatol=.02)) for th in(.4,)),key=lambda o:o.fun); sh=tuple(o.x[:3]); dx=tuple(o.x[3:])
        b=h['FILTER']; pred=(g-.32*col+.05) if b=='o' else (g+.13*col); z=[]
        for i in R:
            a,e,_=fit(im,xx,yy,[(x[i],y[i])],sh,6.5,no,dx)
            if a>12*e: z.append(pred[i]+2.5*np.log10(a))
        ZP=np.median(z); zs=1.4826*np.median(abs(np.array(z)-ZP)); near=[tuple(float(v) for v in w.all_world2pix(r,d,0)) for r,d in NB]
        P=lambda r,d:[tuple(float(v) for v in w.all_world2pix(r,d,0))]
        a,e,c2=fit(im,xx,yy,P(TR,TD)+near,sh,6.5,no,dx); ct=[fit(im,xx,yy,P(r,d)+near,sh,6.5,no,dx)[:2] for r,d in CT]
        t=Time(h['MJD-OBS']+h['EXPTIME']/172800.,format='mjd',scale='utc').tdb.mjd; k=10**(-.4*(ZP-23.9)) # microjansky
        rows.append([n,'%.6f'%t,b,'%.2f'%(a*k),'%.2f'%(e*k*max(1,c2**.5)),'%.2f'%ZP,'%.3f'%zs,len(z),'%.2f'%sh[0],'%.2f'%c2,'%.2f'%dx[0],'%.2f'%dx[1]]+['%.2f'%(v*k) for q in ct for v in q])
    except Exception as ex: bad+=1; last=n+' '+repr(ex)[:200]
with open(W+'/'+out,'w') as q:
    print('name,mjd_tdb,filter,uJy,err,zp,zp_scatter,nref,sig,chi2,dx,dy,'+','.join('c%d,ce%d'%(i,i) for i in range(6)),file=q); [print(*r,sep=',',file=q) for r in rows]
print(len(rows),'measured',bad,'bad',last)
