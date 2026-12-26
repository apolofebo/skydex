"""Forced GALEX photometry of the star and of similar Gaia stars in the same images. python3 uvphot.py"""
import numpy as np,json,os,requests,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits;from astropy.wcs import WCS;from astropy.table import Table
ra0,de0=183.426297,-47.460401
def gaia(ra,de,r,tag,lim=13.5):
    o=f'cache/gaia_{tag}.csv'
    if not os.path.exists(o):
        t=requests.get(f'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/355/gaiadr3&-c={ra}{de:+}&-c.rm={r*60}&-out.max=60000&Gmag=<{lim}&-out=Source,RA_ICRS,DE_ICRS,pmRA,pmDE,Gmag,BP-RP,Plx,Teff,logg',timeout=300).text
        L=[l.split('\t') for l in t.splitlines() if l and l[0]!='#'];h=L[0];K=[r_ for r_ in L[3:] if len(r_)==len(h)];f=lambda k:[float(r_[h.index(k)]) if r_[h.index(k)].strip() else np.nan for r_ in K]
        Table([[r_[0] for r_ in K]]+[f(k) for k in('RA_ICRS','DE_ICRS','pmRA','pmDE','Gmag','BP-RP','Plx','Teff','logg')],names='source_id ra dec pmra pmdec g bp_rp plx teff logg'.split()).write(o)
    return Table.read(o)
ZP=dict(fd=18.82,nd=20.08)
def phot(img,w,ra,de,r=9.,a=(20,35)):
    x,y=w.all_world2pix(ra,de,0);X,Y=int(round(float(x))),int(round(float(y)));c=img[max(0,Y-26):Y+27,max(0,X-26):X+27];yy,xx=np.mgrid[max(0,Y-26):max(0,Y-26)+c.shape[0],max(0,X-26):max(0,X-26)+c.shape[1]];d=np.hypot(xx-x,yy-y)*1.5
    if c.size<2000 or (c<-1).any():return None
    an=(d>a[0])&(d<a[1]);b=np.mean(np.sort(c[an])[:int(.98*an.sum())]);m=d<r;f=(c[m]-b).sum();q=c-b;k=d<7.5;W_=q[k].sum();return f,b,m.sum(),(float(((xx-x)[k]*q[k]).sum()/W_*1.5),float(((yy-y)[k]*q[k]).sum()/W_*1.5))
if __name__=='__main__':
    O={'target':{},'controls':[]}
    G=gaia(ra0,de0,1.2,'field');i=np.argmin(np.hypot((G['ra']-ra0)*.676,G['dec']-de0));print('target',G[i]);col=G['bp_rp'][i]
    for tl in('sg44','sg50','sg51'):
        for b in('fd','nd'):
            f=f'uv/AIS_434_0001_{tl}-{b}-int.fits.gz';h=fits.open(f)[0];w=WCS(h.header);img=h.data.astype(float);ex=fits.open(f.replace('int','rrhr'))[0];we=WCS(ex.header);E=lambda r,d:(lambda p:float(ex.data[int(p[1]),int(p[0])]))(we.all_world2pix(r,d,0))
            q=phot(img,w,ra0,de0);t=E(ra0,de0);n=q[0]*t;err=np.sqrt(max(n,0)+q[1]*q[2]*t*(1+.05))/t
            O['target'][tl+b]=dict(cps=q[0],err=err,exp=t,counts=n,mag=ZP[b]-2.5*np.log10(q[0]),bkg_per_px=q[1],centroid_arcsec=q[3],date=h.header.get('OBS-DATE') or h.header.get('DATE-OBS'),time=h.header.get('TIME-OBS'));print(tl,b,{k:(np.round(v,3) if not isinstance(v,(str,type(None))) else v) for k,v in O['target'][tl+b].items()})
            for g in G:
                if abs(g['bp_rp']-col)<.08 and 10.5<g['g']<12.6 and g['source_id']!=G['source_id'][i]:
                    p=w.all_world2pix(g['ra'],g['dec'],0);rr=np.hypot(p[0]-img.shape[1]/2,p[1]-img.shape[0]/2)*1.5/3600
                    if rr<.6:
                        q=phot(img,w,g['ra'],g['dec'])
                        if q:t=E(g['ra'],g['dec']);O['controls'].append((tl,b,int(g['source_id']),float(g['g']),float(g['bp_rp']),float(rr),q[0],np.sqrt(max(q[0]*t,0)+q[1]*q[2]*t)/t if t>0 else np.nan,t))
    C=O['controls'];d={}
    for c in C:d.setdefault((c[0],c[2]),{})[c[1]]=c
    r=[]
    for k,v in d.items():
        if len(v)==2 and v['nd'][6]>0:r.append((v['fd'][3],v['fd'][4],v['fd'][5],v['fd'][6],v['fd'][7],v['nd'][6],v['fd'][6]/v['nd'][6]))
    r=np.array(r);print('controls',len(r),'FUV/NUV rate ratio percentiles',np.percentile(r[:,6],[5,50,95,100]),'target',O['target']['sg50fd']['cps']/O['target']['sg50nd']['cps']);print('FUV rate scaled to G of target: max',np.sort(r[:,3]*10**(.4*(r[:,0]-11.846)))[-6:]);print(np.round(r[np.argsort(-r[:,6])][:8],4))
    O['controls_table']=r.tolist();json.dump(O,open('uv.json','w'),indent=1,default=float)
