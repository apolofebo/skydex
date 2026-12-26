"""ZTF light curves (public release, IRSA) at the position."""
import requests,pandas as pd,io
o=[]
for f in('g','r','i'):
    t=requests.get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',params=dict(POS='CIRCLE 295.68695 31.77757 0.0004',BANDNAME=f,FORMAT='CSV',BAD_CATFLAGS_MASK=32768),timeout=300).text
    d=pd.read_csv(io.StringIO(t));print(f,len(d),d.groupby('oid').agg(n=('mag','count'),m=('mag','median'),field=('field','first'),t0=('hjd','min'),t1=('hjd','max')) if len(d) else t[:200]);o.append(d)
pd.concat(o)[['oid','hjd','mag','magerr','filtercode','field','catflags','exptime']].to_csv('ztf.csv',index=False)
