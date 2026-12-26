"""AT 2022czy: brightness of the galaxy in public ATLAS and Catalina images (NASA PDS Small Bodies Node, CATCH), measured against Gaia stars. gaia.tsv: Gaia DR3 stars around the galaxy (VizieR I/355). images/: the image cutouts, named telescope_filter_mjd.fits."""
import glob,os,io,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits;from astropy.wcs import WCS
RA,DE=185.50471,16.99556
L=[l for l in open('gaia.tsv') if not l.startswith('#') and l.strip()]
g=pd.read_csv(io.StringIO(''.join([L[0]]+L[3:])),sep='\t').apply(pd.to_numeric,errors='coerce'); g=g[(g.Gmag>13.5)&(g.Gmag<18.6)&(g['BP-RP']>.3)&(g['BP-RP']<2.6)].dropna(subset=['Gmag'])
al=np.radians(g.RA_ICRS);sepn=[np.sort(np.hypot((g.RA_ICRS-a)*np.cos(np.radians(d)),g.DE_ICRS-d)*3600)[1] for a,d in zip(g.RA_ICRS,g.DE_ICRS)]
g=g[(np.array(sepn)>15)]; print('ref stars',len(g))
NB=(185.50170,16.99656) # neighbour galaxy SDSS J122200.41+165947.6
def ap(D,x,y,r,yy,xx):
    H=int(r*3.5+8); i0=max(int(y)-H,0); j0=max(int(x)-H,0); d=D[i0:int(y)+H+1,j0:int(x)+H+1]; yy,xx=np.ogrid[i0:i0+d.shape[0],j0:j0+d.shape[1]]
    R=np.hypot(xx-x,yy-y); s=(R>r*3.5)&(R<r*3.5+5); b=d[s]; b=b[np.isfinite(b)]
    if len(b)<20: return np.nan,np.nan
    m=np.median(b); sd=1.4826*np.median(abs(b-m)); 
    w=np.clip(r+.5-R,0,1); return np.nansum((d-m)*w), sd*np.sqrt(w.sum())
rows=[]
for f in sorted(glob.glob('images/*.fits')):
    n=os.path.basename(f)[:-5]; src,fl,mj=n.rsplit('_',2)
    try:
        h=fits.open(f); k=[i for i in range(len(h)) if h[i].data is not None][0]; d=h[k].data.astype(float); w=WCS(h[k].header)
        ny,nx=d.shape; yy=xx=None; sc=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600
        r=max(4.5/sc,1.6)
        p=w.all_world2pix(np.c_[g.RA_ICRS,g.DE_ICRS],0); F=[];G=[]
        for (x,y),m in zip(p,g.Gmag):
            if 6<x<nx-6 and 6<y<ny-6 and (m<18 or 'cata' in src):
                a,e=ap(d,x,y,r,yy,xx)
                if a>10*e: F.append(a);G.append(m)
        if len(F)<(2 if 'cata' in src else 5): rows.append((n,src,fl,float(mj))+(np.nan,)*6);continue
        z=np.array(G)+2.5*np.log10(F); Z=np.median(z); zs=1.4826*np.median(abs(z-Z))/np.sqrt(len(z))
        x,y=w.all_world2pix([[RA,DE]],0)[0]; a,e=ap(d,x,y,r,yy,xx); x2,y2=w.all_world2pix([NB],0)[0]; b,eb=ap(d,x2,y2,r,yy,xx)
        k=10**(-.4*(23.9-Z)); u=10**(-.4*(Z-23.9)) # uJy-like, G system
        rows.append((n,src,fl,float(mj),len(F),zs,a*u,np.hypot(e,0.0)*u,b*u,sc))
    except Exception as ex: rows.append((n,src,fl,float(mj))+(np.nan,)*6)
q=pd.DataFrame(rows,columns='f src filt mjd nref zerr F e Fnb sc'.split()); q.to_csv('visible.csv',index=False)
q=q.dropna(); q['cam']=q.src.str.split('_').str[0]+q.filt; print(q.groupby(['src','filt']).agg(n=('F','size'),F=('F','median'),e=('e','median'),Fnb=('Fnb','median'),sc=('sc','median')).round(1).to_string())
q['b']=(q.mjd//10*10)
print(q.groupby(['cam','b']).agg(n=('F','size'),F=('F','median'),s=('F',lambda x:1.25*x.std()/np.sqrt(len(x))),nb=('Fnb','median'),snb=('Fnb',lambda x:1.25*x.std()/np.sqrt(len(x)))).round(1).to_string())
