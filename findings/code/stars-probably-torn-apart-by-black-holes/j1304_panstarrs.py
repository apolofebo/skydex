"""2MASX J13042654-2027357: Pan-STARRS single images (MAST catalogue API), galaxy centre and neighbours measured the same way."""
# J1304 in PS1: neighbours measured the same way (stars and galaxies within 4 arcmin), nucleus centroid per epoch
import io, urllib.parse, urllib.request
import numpy as np,pandas as pd
def cone(ra,dec,r,ps=50000):
    b=urllib.request.urlopen('https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?'+urllib.parse.urlencode({'ra':ra,'dec':dec,'radius':r,'pagesize':ps}),timeout=200).read().decode(errors='replace')
    return pd.read_csv(io.StringIO(b))
ra,dec=196.110753,-20.459988; d=cone(ra,dec,0.06); d.to_csv('ps1_J1304_field.csv',index=False); print(len(d))
d=d[(d.psfQfPerfect>.9)&(d.psfFlux>0)&(d.apFlux>0)&(d.kronFlux>0)]; d['yr']=2000+(d.obsTime-51544)/365.25
d['m']=-2.5*np.log10(d.psfFlux)+8.9; d['k']=-2.5*np.log10(d.apFlux)+8.9; d['kr']=-2.5*np.log10(d.kronFlux)+8.9; d['sep']=np.hypot((d.ra-ra)*np.cos(np.radians(dec)),d.dec-dec)*3600
hi={2:(2012.0,2013.6),3:(2012.0,2013.0),4:(2012.0,2013.6),5:(2012.0,2013.6)}; lo=lambda y:((y<2011.6)|(y>2014.0))
for f in (2,3,4,5):
    x=d[d.filterID==f]; H=x[(x.yr>hi[f][0])&(x.yr<hi[f][1])]; L=x[lo(x.yr)]
    a=H.groupby('objID').agg(m=('m','median'),k=('k','median'),kr=('kr','median'),n=('m','size'),sep=('sep','median')); b=L.groupby('objID').agg(m=('m','median'),k=('k','median'),kr=('kr','median'),n=('m','size'))
    j=a.join(b,rsuffix='L',how='inner'); j=j[(j.n>=2)&(j.nL>=2)&(j.m<19)]; j['dp']=j.m-j.mL; j['da']=j.k-j.kL; j['dk']=j.kr-j.krL
    ot=j[j.sep>5]; print('filter',f,'neighbours',len(ot),'dPSF med %.3f sd %.3f | dAp med %.3f sd %.3f | dKron med %.3f sd %.3f'%(ot.dp.median(),ot.dp.std(),ot.da.median(),ot.da.std(),ot.dk.median(),ot.dk.std()),' TARGET',j[j.sep<3][['m','mL','dp','da','dk','n','nL']].round(3).to_string(header=False,index=False))
t=d[d.sep<3]; t=t.assign(e=np.round(t.yr,1)); print(t.groupby(['filterID','e']).agg(ra=('ra','median'),dec=('dec','median'),kr=('kr','median'),fw=('psfMajorFWHM','median'),n=('m','size')).round(5).to_string())
