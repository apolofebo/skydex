"""Run from any location with Python 3, NumPy, SciPy and pandas."""
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
from arc import *
from ingest import subaru
def replay():
 # The archive records, retrieved as recorded. No refetching or online lookups.
 a=pd.read_csv('ec09.psv',sep='|')
 np.testing.assert_allclose(a[['ra','dec']],d[d.site=='273'][['ra','dec']],atol=1e-7,rtol=0)
 np.testing.assert_allclose(subaru()[['ra','dec','utc']],d[d.site=='T09'][['ra','dec','utc']],atol=1e-9,rtol=0)
 print('Elapsed days',np.ptp(d.utc),'span ratio',np.ptp(d.utc)/np.ptp(e.utc))
 for name in ['all','omit_Mar04','omit_Mar07']:
  use=np.ones(len(d),dtype=bool)
  if name=='omit_Mar04':use[:5]=False
  if name=='omit_Mar07':use[5:9]=False
  z,r,cov,J,chi=fit(use)
  res=norm(r);q=pd.read_csv('fits.csv').set_index('fit').loc[name]
  el=elements(z)[0]
  np.testing.assert_allclose(q[['a','e','q','i','r']].values,el,atol=.001)
  np.testing.assert_allclose(pd.read_csv('resid.csv')[[name+'_E',name+'_N']],r,atol=.0002)
  print(name,'a,e,q,i,r',el.round(5),'chi-square',round(chi,3))
  if not use.all():print('Withheld RMS, worst (arcsec)',np.sqrt(np.mean(res[~use]**2)),res[~use].max())
  else:print('Formal uncertainties',formal(z,cov).round(5))
 alt=pd.read_csv('alternatives.csv')
 assert len(alt)==162 and alt.iloc[0].euclid=='ECOS09' and alt.iloc[0].march4=='H364715'
 assert (alt.scaled<2).sum()==1 and (alt.status>0).all()
 for val in [.5,1,1.5,2,99]:
  q=alt[alt.max_dmag<=val]; print('Maximum mean magnitude difference',val,'pairs',len(q),'scaled <2',sum(q.scaled<2))
 nearby=pd.read_csv('held_neighbors.csv')
 for n,x in nearby.groupby('total'):
  print('Nearest other ITF row among',n,x[x.tag!='H364715'].sep.min())
 print('Nominal minima',pd.read_csv('nearest.csv').filter(regex='^sep').min().round(2).to_dict())
 print('Replay passed.')
if __name__=='__main__':replay()
