"""Are the TESS dip in Sector 80 and the Gaia dips seen in neighbours too? Same method, five bright stars nearby."""
import numpy as np,csv,io,requests,zipfile
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from gq import q
r=list(csv.DictReader(io.StringIO(q("select source_id,ra,dec,phot_g_mean_mag as gm from gaiadr3.gaia_source where ra>268.3 and ra<272.3 and dec>19.1 and dec<22.8 and phot_g_mean_mag>7.2 and phot_g_mean_mag<9.2",'near.csv'))))
r=sorted(r,key=lambda d:np.hypot((float(d['ra'])-270.303314)*.934,float(d['dec'])-20.937325))[:6]
def one(d):
    try:
        x=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',params=dict(ra=d['ra'],dec=d['dec'],y=21,x=21,units='px',sector=80),timeout=400);z=zipfile.ZipFile(io.BytesIO(x.content));h=fits.open(io.BytesIO(z.read(z.namelist()[0])))[1].data
        t,F,ql=h['TIME'],h['FLUX'],h['QUALITY'];g=np.isfinite(t)&(ql==0)&(np.nansum(F,(1,2))>0);t,F=t[g],F[g];m=np.nanmedian(F,0);y,xx=np.indices(m.shape);rr=np.hypot(xx-10,y-10);fa=(m<np.percentile(m,25))&(rr>5);b=np.median(F[:,fa],1);f=F[:,rr<3].sum(1)-b*(rr<3).sum()
        return d,t,f
    except Exception as e:return d,None,repr(e)[:80]
if __name__=='__main__':
    with ThreadPoolExecutor(5) as p:
        for d,t,f in p.map(one,r):
            if t is None:print(d,f);continue
            a=lambda u,v:np.median(f[(t>u)&(t<v)]);s=(a(3480.3,3481.1)+a(3483.5,3484.0))/2
            print(d['source_id'],d['gm'][:5],'in dip against sides %.3f%%'%(100*(a(3481.8,3482.8)/s-1)),'side to side %.3f%%'%(100*(a(3483.5,3484.)/a(3480.3,3481.1)-1)))
