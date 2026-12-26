"""Main-eclipse times for 2027-2028 from all three-body fits that match; curve of the deviations for the plot; what a fixed period would say."""
import numpy as np,json,tri
from astropy.time import Time
F=[x for k in('free','dur') for x in json.load(open(f'tri_{k}.json'))['real'] if x['chi2']<6];u=[]
for f in F:
    if not any(abs(f['chi2']-g['chi2'])<.02 and f['flip']==g['flip'] for g in u):u.append(f)
print(len(u),'different fits',[ (round(f['chi2'],1),round(f['mutual'])) for f in u]);P,T=22.19369,1602.2163;n=np.arange(130,152)
R=np.array([tri.model(np.array(f['x']),T+P*n,f['flip'])[:,0] for f in u]);L=T+P*n;O=[]
from astropy.coordinates import SkyCoord,EarthLocation;import astropy.units as U
sc=SkyCoord(227.736945*U.deg,-29.972293*U.deg)
for i,k in enumerate(n):
    m=np.median(R[:,i]);O.append([int(k),float(m),float(R[:,i].min()),float(R[:,i].max())]);print(k,'%.3f'%(m+2457000),Time(m+2457000,format='jd').iso[:16],'range %.0f to %.0f min'%((R[:,i].min()-m)*1440,(R[:,i].max()-m)*1440),'against fixed period %.0f min'%((m-L[i])*1440))
b=min([f for f in u if f['mutual']<5] or u,key=lambda f:f['chi2']);print('plot model',b['chi2'],b['mutual']);k=np.arange(-74,72,2);c=tri.model(np.array(b['x']),T+P*k,b['flip'])[:,0]-(T+P*k);s=tri.model(np.array(b['x']),1614.1019+22.19369*k,b['flip'])[:,0]-(1614.1019+22.19369*k)
json.dump(dict(future=O,k=k.tolist(),main=(c*1440).tolist(),second=(s*1440).tolist(),mutual=b['mutual'],chi2=b['chi2']),open('predict.json','w'))
