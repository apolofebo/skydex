"""ATLAS brightness by subtracting a reference image (the sharpest images of November 2025 to February 2026).
Usage: python3 sectors106_107_atlas_photometry.py NAME [RA DEC of the host]
Input: atlas_NAME/*.fits (sectors106_107_atlas_images.py); ref2_NAME.tsv = ATLAS-REFCAT2 stars around the place (RA, Dec, .., g, r, i in columns 5 to 7)
Output: atlas_NAME.csv (single images) and atlas_NAME_nights.csv; flux with zero point 25 (AB)"""
import glob,sys,os,numpy as np,warnings; warnings.filterwarnings('ignore')
from multiprocessing import Pool; from astropy.io import fits; from astropy.wcs import WCS; from astropy import log; log.setLevel('ERROR')
from scipy.ndimage import map_coordinates; from scipy.signal import fftconvolve; from scipy.optimize import minimize_scalar
P={'vfv':(29.28774,-35.31490),'ymf':(29.72199,-36.13724)}; nm=sys.argv[1]; ra,de=P[nm]
r2=np.array([[float(v or 'nan') if v.strip() else np.nan for v in l.rstrip('\n').split('\t')] for l in open(f'ref2_{nm}.tsv')]); c_=.47*r2[:,4]+.53*r2[:,5]; o_=.55*r2[:,5]+.45*r2[:,6]
sep=lambda a,b:3600*np.hypot((r2[:,0]-a)*np.cos(np.radians(de)),r2[:,1]-b)
iso=np.array([not((sep(q[0],q[1])<15)&(sep(q[0],q[1])>.1)&(r2[:,5]<q[5]+3)).any() for q in r2])&(sep(ra,de)>25)&(r2[:,5]>13)&(r2[:,5]<18.2)
def rd(f):
    h=fits.open(f)[0]; im=h.data.astype(float); H=h.header; w=WCS(H); return im,H,w
def g2(xx,yy,x,y,s): return np.exp(-.5*((xx-x)**2+(yy-y)**2)/s**2)/(2*np.pi*s*s)
def fit(im,x,y,s,rad,extra=()):
    ny,nx=im.shape; x0,x1,y0,y1=int(max(0,x-rad-1)),int(min(nx,x+rad+2)),int(max(0,y-rad-1)),int(min(ny,y+rad+2)); yy,xx=np.mgrid[y0:y1,x0:x1]; m=np.hypot(xx-x,yy-y)<rad; X,Y=xx[m],yy[m]
    A=np.stack([g2(X,Y,x,y,s)]+[g2(X,Y,a,b,s) for a,b in extra]+[np.ones(m.sum()),X-x,Y-y],1); d=im[y0:y1,x0:x1][m]; p,*_=np.linalg.lstsq(A,d,rcond=None); r=d-A@p; return p,r.std(),np.linalg.pinv(A.T@A)
def meas(f):
    try:
        im,H,w=rd(f); med=np.median(im); rms=1.4826*np.median(abs(im-med)); b=H['FILTER'].strip()[0]; x,y=w.all_world2pix(r2[:,0],r2[:,1],0); ny,nx=im.shape; cat=c_ if b=='c' else o_
        k=[i for i in np.nonzero(iso&np.isfinite(cat))[0] if 12<x[i]<nx-13 and 12<y[i]<ny-13 and im[int(round(y[i])),int(round(x[i]))]<40000]
        br=sorted(k,key=lambda i:cat[i])[:8]; s=minimize_scalar(lambda s:np.median([fit(im,x[i],y[i],s,8)[1]/fit(im,x[i],y[i],2.,8)[1] for i in br]),bounds=(.7,4),method='bounded',options=dict(xatol=.02)).x
        z=[]
        for i in k:
            p,r,C=fit(im,x[i],y[i],s,7)
            if p[0]>15*r*C[0,0]**.5: z.append(cat[i]+2.5*np.log10(p[0]))
        z=np.array(z); Z=np.median(z); return dict(f=f,b=b,s=s,rms=rms,zp=Z,nz=len(z),zs=1.4826*np.median(abs(z-Z)),mjd=H['MJD-OBS']+H['EXPTIME']/172800,lim=Z-2.5*np.log10(5*rms*2*np.pi**.5*s))
    except Exception as e: return dict(f=f,err=repr(e)[:100])
def grid():
    w=WCS(naxis=2); w.wcs.ctype=['RA---TAN','DEC--TAN']; w.wcs.crval=[ra,de]; w.wcs.crpix=[125.5,125.5]; w.wcs.cd=np.array([[-1.86,0],[0,1.86]])/3600; return w
def toref(a):
    f,zp=a; im,H,w=rd(f); yy,xx=np.mgrid[:250,:250]; r,d=grid().all_pix2world(xx,yy,0); x,y=w.all_world2pix(r,d,0); im=im-np.median(im); return map_coordinates(im,[y,x],order=3,cval=np.nan)*10**(-.4*(zp-25))
def basis(H=9):
    yy,xx=np.mgrid[-H:H+1,-H:H+1]; L=[]
    for s,dg in ((.7,2),(1.4,4),(2.8,2)):
        for a in range(dg+1):
            for b in range(dg+1-a): q=np.exp(-.5*(xx**2+yy**2)/s**2)*(xx/s)**a*(yy/s)**b; L.append(q/abs(q).sum())
    return L
def diff(m):
    try:
        im,H,w=rd(m['f']); im=(im-np.median(im)); sc=10**(-.4*(m['zp']-25)); im=im*sc; rms=m['rms']*sc; ny,nx=im.shape; yy,xx=np.mgrid[:ny,:nx]; r,d=w.all_pix2world(xx,yy,0); gx,gy=grid().all_world2pix(r,d,0)
        R=map_coordinates(np.nan_to_num(REF[m['b']]),[gy,gx],order=3,cval=0.); tx,ty=[float(v) for v in w.all_world2pix(ra,de,0)]
        B=[fftconvolve(R,k,mode='same') for k in basis()]+[np.ones_like(R),(xx-tx)/100,(yy-ty)/100]; A=np.stack([q.ravel() for q in B],1)
        gain=1.9/sc; var=rms**2+np.maximum(im,0)/gain+(.02*np.maximum(im,0))**2; good=(np.hypot(xx-tx,yy-ty)>6)&(xx>11)&(xx<nx-12)&(yy>11)&(yy<ny-12)&(im<30000*sc)&(R<30000*sc); W=1/np.sqrt(var)
        for it in range(3):
            g=good.ravel(); Aw=A[g]*W.ravel()[g][:,None]; p,*_=np.linalg.lstsq(Aw,(im*W).ravel()[g],rcond=None); D=im-(A@p).reshape(im.shape); q=D*W; good&=abs(q)<5
        chi=q[good].std(); hx,hy=[float(v) for v in w.all_world2pix(*HOST,0)]
        def ph(x,y): p,r,C=fit(D,x,y,m['s'],6.5); return p[0],C[0,0]**.5
        a,e1=ph(tx,ty); e0=rms*e1*chi; cs=[]
        for t in np.arange(20)*2*np.pi/20: cs.append(ph(tx+14*np.cos(t)*(1+.4*(int(t*9)%2)),ty+14*np.sin(t)*(1+.4*(int(t*9)%2)))[0])
        mx,my=2*hx-tx,2*hy-ty; pm=fit(D,mx,my,m['s'],6.5,extra=[(tx,ty)])[0][0]
        # centroid of the difference light
        sub=D[int(round(ty))-20:int(round(ty))+21,int(round(tx))-20:int(round(tx))+21]
        return [os.path.basename(m['f'])[:-5],m['mjd'],m['b'],a,e0,1.4826*np.median(abs(np.array(cs)-np.median(cs))),np.median(cs),pm,m['zp'],m['s'],chi,m['nz'],m['zs'],m['lim']],sub,(tx-int(round(tx))+20,ty-int(round(ty))+20)
    except Exception as e: return None,repr(e)[:150],None
HOST={'vfv':(29.28757,-35.31317),'ymf':(29.72199,-36.13724)}[nm]
if len(sys.argv)>2: HOST=(float(sys.argv[2]),float(sys.argv[3]))
F=sorted(glob.glob(f'atlas_{nm}/*.fits'))
with Pool(6) as p: M=p.map(meas,F,chunksize=8)
bad=[m for m in M if 'err' in m]; M=[m for m in M if 'err' not in m and np.isfinite(m['zp']) and m['nz']>=4]; print(len(F),'images',len(M),'measured',len(bad),'bad',bad[:1])
REF={}
for b in 'oc':
    q=[m for m in M if m['b']==b and m['mjd']<61090 and m['zs']<.08]; lim=np.median([m['lim'] for m in q]); q=sorted([m for m in q if m['lim']>lim-.2],key=lambda m:m['s'])[:24]; print(b,'reference',len(q),'images, sigma %.2f-%.2f px, depth %.1f, mjd %.0f-%.0f'%(q[0]['s'],q[-1]['s'],np.median([m['lim'] for m in q]),min(m['mjd'] for m in q),max(m['mjd'] for m in q)))
    with Pool(6) as p: S=np.array(p.map(toref,[(m['f'],m['zp']) for m in q],chunksize=2))
    REF[b]=np.nanmedian(S,0); used={m['f'] for m in q}
    for m in M:
        if m['f'] in used: m['ref']=1
with Pool(6) as p: O=p.map(diff,M,chunksize=6)
err=[o[1] for o in O if o[0] is None]; print('diff failed',len(err),err[:1]); rows=[(o[0]+[M[i].get('ref',0)],o[1],o[2]) for i,o in enumerate(O) if o[0] is not None and np.isfinite(o[0][3]) and o[0][4]>0]; rows.sort(key=lambda o:o[0][1])
with open(f'atlas_{nm}.csv','w') as g:
    print('name,mjd_mid_utc,filter,flux25,err,ctrl_scatter,ctrl_median,mirror,zp,sigma_px,chi,nz,zp_scatter,lim5,inref',file=g)
    for r,_,_ in rows: print(','.join(str(v) if isinstance(v,str) else '%.5f'%v for v in r),file=g)
np.savez(f'atlas_{nm}_sub.npz',mjd=[r[0][1] for r in rows],b=[r[0][2] for r in rows],sub=np.array([r[1] if r[1].shape==(41,41) else np.full((41,41),np.nan) for r in rows]),pos=np.array([r[2] for r in rows]),s=[r[0][9] for r in rows],e=[r[0][4] for r in rows],refo=REF['o'],refc=REF['c'])
# nightly
from collections import defaultdict; N={}; last={}
for r,_,_ in rows:
    if r[9]<3.5 and r[10]<3 and np.isfinite([r[3],r[4],r[5]]).all():
        key=(r[2],r[0][:2])
        if key not in last or r[1]-last[key][1]>.4: last[key]=(r[1],r[1]); cur=(r[1],)+key; N[cur]=[]; last[key]=(cur,r[1])
        N[last[key][0]].append(r); last[key]=(last[key][0],r[1])
g=open(f'atlas_{nm}_nights.csv','w'); print('mjd,btjd,filter,site,n,flux25,err,mag,mag_err,lim3,ctrl_snr,mirror_snr',file=g)
for k in sorted(N):
    v=N[k]; a=np.array([[q[1],q[3]-q[6]*0,max(q[4],q[5]),q[6],q[7]] for q in v]); w=1/a[:,2]**2; f=(a[:,1]*w).sum()/w.sum(); e=w.sum()**-.5; e=max(e,(a[:,1].std(ddof=1)/len(a)**.5 if len(a)>2 else 0)); mi=(a[:,4]*w).sum()/w.sum()/e
    line='%.4f,%.3f,%s,%s,%d,%.1f,%.1f,%s,%s,%.2f,%.1f,%.1f'%(a[:,0].mean(),a[:,0].mean()+2400000.5-2457000,k[1],k[2],len(v),f,e,'%.2f'%(25-2.5*np.log10(f)) if f>3*e else '','%.2f'%(1.086*e/f) if f>3*e else '',25-2.5*np.log10(3*e),(a[:,3]*w).sum()/w.sum()/e,mi); print(line,file=g)
    if k[0]>61215: print(line)
