"""Optional. Retrieve DE440s and check interpolator inputs and observer geometry."""
from pathlib import Path
import os,requests
os.chdir(Path(__file__).resolve().parent)
f=Path('de440s.bsp')
if not f.exists():
 response=requests.get('https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp',timeout=150);response.raise_for_status();f.write_bytes(response.content)
from geom import *
time=61200+2400000.5+np.arange(-920,65)*5
pp=np.hstack([eph[0,i].compute(time).T/au for i in [10,1,2,3,4,5,6,7,8]])
saved=np.vstack([np.loadtxt('knots%d.csv'%i,delimiter=',') for i in range(3)])
np.testing.assert_allclose(pp,saved,atol=1.e-10,rtol=0.)
for table in ('rubin','complete','training'):
 d=pd.read_csv(table+'.csv')
 t,o,_,ok=sky(d.mjd.values,d.site)
 assert ok.all()
 np.testing.assert_allclose(o,d[['ox','oy','oz']],atol=1.e-8,rtol=0.)
 np.testing.assert_allclose(t,d.tdb.values,atol=1.e-8,rtol=0.)
 print(table,len(d),'geometry correct')
