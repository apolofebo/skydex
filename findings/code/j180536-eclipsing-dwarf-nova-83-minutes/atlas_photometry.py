"""Brightness of the star in small public ATLAS cutouts (needs numpy, scipy, astropy).
usage: python3 atlas_photometry.py FOLDER_OUTBURST FOLDER_CYAN_2023 gaia.tsv
Cutouts (0.16 deg): NASA PDS Small Bodies Node, catch-api.astro.umd.edu, /fixed?ra=271.40189&dec=62.08626&sources=atlas_haleakela,
2024-01-20 to 2024-04-20 (33 images) and 16 deep cyan images of May to August 2023. The point-source shape comes from field stars
in each image; a stack of quiet images in the same filter is subtracted; zero points from the image headers."""
import sys
import numpy as np,glob,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,gaussian_filter
RA,DE=271.40189,62.08626
g=[]
for l in open(sys.argv[3]):
    p=l.rstrip('\n').split('\t')
    try: g.append((float(p[2]),float(p[3]),float(p[4]),float(p[5]),float(p[6])))
    except: pass
g=np.array(g)   # ra dec G RP BP
br=g[:,4]-g[:,3]
HW=20
import logging; logging.disable(50)
def load(f):
    h=fits.getheader(f); d=fits.getdata(f).astype(float); hh=h.copy(); [hh.remove(k) for k in list(hh) if k.startswith(('A_','B_','AP_','BP_'))]; w=WCS(hh); return h,d,w
def stamp(d,x,y,n=HW,step=1.0):
    yy,xx=np.mgrid[-n:n+1,-n:n+1]*step; return map_coordinates(d,[y+yy,x+xx],order=3,mode='nearest')
def bg(s): 
    n=s.shape[0]//2; yy,xx=np.mgrid[-n:n+1,-n:n+1]; r=np.hypot(xx,yy); m=(r>11)&(r<19); v=s[m]; md=np.median(v); v=v[np.abs(v-md)<3*1.48*np.median(np.abs(v-md))]; return np.mean(v),np.std(v)
def psf(d,w):
    L=[];F=[]
    for r in g[(g[:,2]>14.2)&(g[:,2]<16.8)]:
        x,y=w.all_world2pix(r[0],r[1],0); 
        if not(HW+3<x<d.shape[1]-HW-3 and HW+3<y<d.shape[0]-HW-3): continue
        sep=np.hypot((g[:,0]-r[0])*np.cos(np.radians(62.09)),g[:,1]-r[1])*3600
        if ((sep>1)&(sep<14)&(g[:,2]<r[2]+2.5)).any(): continue
        s=stamp(d,x,y); b,_=bg(s); s=s-b; f=s[HW-5:HW+6,HW-5:HW+6].sum(); L.append(s/f); F.append((f,r[2],r[3],r[4]))
    P=np.median(np.array(L),0); n=np.mgrid[-HW:HW+1,-HW:HW+1]; P[np.hypot(*n)>9]=0; P=np.clip(P,0,None); return P/P.sum(),np.array(F),len(L)
def fitflux(s,P,sg,cx=0,cy=0):
    M=np.array([P.ravel(),np.ones(P.size)]).T; n=np.mgrid[-HW:HW+1,-HW:HW+1]; k=(np.hypot(*n)<8).ravel(); M=M[k]; y=s.ravel()[k]; c=np.linalg.lstsq(M,y,rcond=None)[0]; C=np.linalg.inv(M.T@M)[0,0]**.5*sg; return c[0],C
def run(files):
    out=[]
    for f in files:
        h,d,w=load(f); P,F,n=psf(d,w); x,y=w.all_world2pix(RA,DE,0)
        if not(HW<x<d.shape[1]-HW and HW<y<d.shape[0]-HW): print('edge',f); continue
        s=stamp(d,x,y); b,sg=bg(s); out.append(dict(f=f,h=h,d=d,w=w,P=P,s=s-b,sg=sg,x=float(x),y=float(y),zp=h['MAGZPT']+2.5*np.log10(h['EXPTIME']),F=F,n=n,filt=h['FILTER'],mjd=h['MJD-OBS']+15/86400))
    return out
if __name__=='__main__':
    sci=run(sorted(glob.glob(sys.argv[1] + '/*.fits'))); refs=run(sorted(glob.glob(sys.argv[2] + '/*.fits')))
    h,d,w=load(sci[0]['f']); print('pixel scale',np.abs(np.linalg.det(w.pixel_scale_matrix))**.5*3600,'psf stars',[q['n'] for q in sci][:8])
    for q in sci[:1]+[z for z in sci if z['filt']=='o'][:1]:
        inst=-2.5*np.log10(q['F'][:,0]); print(q['filt'],'header zp',q['zp'],'inst+zp - G',np.round(np.median(inst+q['zp']-q['F'][:,1]),3),'colour med',np.median(q['F'][:,3]-q['F'][:,2]))
    # flux scale: put all on zp 25 (AB) via header; per-image stamps scaled, then reference stack of quiet images minus
    def sc(q): return 10**(0.4*(23.9-q['zp']))   # -> microJy
    R={}
    for fl,L in (('c',refs),('o',[q for q in sci if q['filt']=='o' and q['mjd']>60395])):
        S=np.array([q['s']*sc(q) for q in L]); R[fl]=np.median(S,0); print(fl,'reference images',len(L),'nights',sorted({int(q['mjd']) for q in L}))
    res=[]
    for q in sci:
        dif=q['s']*sc(q)-R[q['filt']]; sg=q['sg']*sc(q); fl,e=fitflux(dif,q['P'],sg); res.append((q['mjd'],q['filt'],fl,e,q['h']['MAG5SIG'])); q['dif']=dif; q['e']=e
        print('%.5f %s flux %.1f ± %.1f uJy  5sig-lim %.2f'%(q['mjd'],q['filt'],fl,e,q['h']['MAG5SIG']))
    chk=[fitflux(q['s']*sc(q)-R['c'],q['P'],q['sg']*sc(q)) for q in refs]; print('reference-season scatter: flux/err rms',np.std([a/b for a,b in chk]))
    N={}
    for r in res: N.setdefault((int(r[0]),r[1]),[]).append(r)
    for k,L in N.items():
        a=np.array([[x[0],x[2],x[3]] for x in L]); wt=1/a[:,2]**2; m=(a[:,1]*wt).sum()/wt.sum(); e=wt.sum()**-.5; print(k,len(L),'mjd %.4f flux %.1f ± %.1f uJy'%(a[:,0].mean(),m,e),'mag %.2f ± %.2f'%(23.9-2.5*np.log10(m),1.0857*e/m) if m>2*e else 'limit(3s) %.2f'%(23.9-2.5*np.log10(max(m,0)+3*e)))
    # centroid of the outburst night
    L=[q for q in sci if int(q['mjd'])==60355]; sm=np.mean([q['dif'] for q in L],0); P=np.mean([q['P'] for q in L],0); w=L[0]['w']; best=None
    yy,xx=np.mgrid[-HW:HW+1,-HW:HW+1]; k=np.hypot(xx,yy)<8; G=np.arange(-3,3.01,.1); ch=np.zeros((len(G),len(G)))
    sg=np.mean([q['sg']*sc(q) for q in L])/len(L)**.5
    for i,dy in enumerate(G):
        for j,dx in enumerate(G):
            m=map_coordinates(P,[yy+HW-dy,xx+HW-dx],order=1,mode='constant'); M=np.array([m[k],np.ones(k.sum())]).T; c=np.linalg.lstsq(M,sm[k],rcond=None)[0]; ch[i,j]=((sm[k]-M@c)**2).sum()/sg**2
    i,j=np.unravel_index(ch.argmin(),ch.shape); lk=np.exp(-.5*(ch-ch.min())); lk/=lk.sum(); ex=np.sqrt((lk*(G[None,:]-(lk*G[None,:]).sum())**2).sum())
    r1,d1=w.all_pix2world(L[0]['x']+G[j],L[0]['y']+G[i],0); print('centroid 2024-02-15: dRA %.2f dDec %.2f arcsec, ± %.2f'%((r1-RA)*np.cos(np.radians(62.09))*3600,(d1-DE)*3600,ex*1.86))
