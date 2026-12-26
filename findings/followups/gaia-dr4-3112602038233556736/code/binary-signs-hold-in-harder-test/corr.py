"""ZTF photometry of the star, each image corrected with the neighbours in the same image; writes star.csv (BJD)."""
import pandas as pd,numpy as np,glob
from astropy.time import Time;from astropy.coordinates import SkyCoord,EarthLocation;import astropy.units as u
s=pd.read_csv('ztf.csv');L=[]
for f in glob.glob('nb/*.csv'):
    d=pd.read_csv(f);d['sid']=f[3:-4]
    for o,q in d.groupby('oid'):
        if len(q)>20 and q.field.iloc[0]==411:q=q.copy();q['r']=q.mag-q.mag[q.catflags==0].median();q['sc']=1.4826*np.median(abs(q.r));L.append(q)
n=pd.concat(L);n=n[(n.sc<.05)];print('neighbour curves',n.groupby('filtercode').oid.nunique().to_dict())
w=1/(n.sc**2+.003**2);n['w']=w;n['wr']=w*n.r.clip(-.15,.15)
def off(x):   # robust weighted mean of the neighbours
    r,w=x.r.values,x.w.values;m=np.median(r)
    for _ in range(5):k=abs(r-m)<4*np.sqrt(1/w)+.01;m=(r[k]*w[k]).sum()/w[k].sum() if k.any() else m
    return pd.Series(dict(off=m,eoff=w.sum()**-.5,nn=len(r)))
o=n.groupby(['filtercode','expid']).apply(off).reset_index();s=s.merge(o,on=['filtercode','expid'],how='left');print('no neighbours',s.off.isna().sum(),'offset sd',s.groupby('filtercode').off.std().to_dict())
s['off']=s.off.fillna(0)
mid=s.mjd+s.exptime/2/86400;t=Time(mid,format='mjd',scale='utc',location=EarthLocation.of_site('Palomar') if 0 else EarthLocation.from_geodetic(-116.865,33.3563,1712));s['bjd']=(t.tdb+t.light_travel_time(SkyCoord(105.938322*u.deg,-.536307*u.deg))).jd
s['cor']=s.mag-s.off;s[['filtercode','expid','bjd','mag','magerr','catflags','off','eoff','cor']].to_csv('star.csv',index=False)
n[['sid','filtercode','expid','mjd','exptime','catflags','r','sc']].to_pickle('nb.pkl')
p=pd.read_csv('par.csv');p=p[p.survey=='ZTF'].sort_values('bjd_tdb');q=s[s.catflags==0].sort_values('bjd');print('entry time minus mine (s)',np.median((np.interp(p.bjd_tdb,q.bjd,q.bjd)*0+p.bjd_tdb.values-q.bjd.values[np.abs(q.bjd.values[:,None]-p.bjd_tdb.values[None]).argmin(0)])*86400))
