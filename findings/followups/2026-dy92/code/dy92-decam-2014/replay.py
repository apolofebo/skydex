"""Quick, offline test of predictions, image statistics and orbit fits."""
from pathlib import Path
import sys,os
root=Path(__file__).resolve().parent
os.chdir(root)
import robustness as r
from robustness import pd,np
d=pd.read_csv('images.csv')
assert len(d)==22 and d.date.nunique()==9 and d.key.is_unique
obs=pd.read_csv('measured.csv')
vr=obs[obs.band=='VR'].sort_values('mjd')
u=vr[(vr.z>5)&(vr.offset<.8)&(vr.snr_proxy>5)&vr.width.between(.7,1.3)]
assert len(u)==4 and len(vr)==5
usable=u[~u.key.eq('c4d_170323_052704')]
assert len(usable)==3
print('Retained centroid offsets, arcsec',usable.offset.to_numpy())
for year,n in [('2017',3),('2024',2)]:
 a=pd.read_csv(f'diags_{year}.csv')
 score=a[[f'f{i}_p{i}' for i in range(1,n+1)]]
 x=pd.read_csv(f'static_{year}.csv')
 np.testing.assert_allclose(a.iloc[0].values,x.z,atol=.0001)
 assert list((a.iloc[1:]>=a.iloc[0]).sum())==list(x['ge'])
 print(year,'target responses',score.iloc[0].values,'number of displaced minima at least this high',sum(score.iloc[1:].min(axis=1)>=score.iloc[0].min()))
 if year=='2024':
  assert all(score.iloc[0]>6)
  assert all(score.iloc[1:].max()<score.iloc[0])
  stamps=pd.read_csv('stamps_2024.csv')
  for i in (1,2):
   assert abs(stamps[f'diff_f{i}_p{i}'].iloc[len(stamps)//2]-score.iloc[0,i-1])<.001
t=r.tests()
pd.testing.assert_frame_equal(t,pd.read_csv('robust.csv'),check_exact=False,atol=.0001)
assert t.loc[(t.metric=='clip')&t['sample'].isin(['all','odd exposures','even exposures']),'ge'].sum()==0
for name,n,k in [('controls_2014',1894,39),('offsets',1913,35),('rates',2047,8)]:
 a=pd.read_csv(name+'.csv').to_numpy()
 good=np.isfinite(a).all(1)
 assert good.sum()==n+1 and min(a[0])>0
 print(name,'complete controls',n)
 for method in ['median','clip','positive','raw']:
  y=r.stat(a[good],method)
  ge=sum(y[1:]>=y[0])
  print(method,round(y[0],3),ge)
  assert ge==(k if method=='raw' else 0)
# Import the solver after reading the pixel diagnostics. It uses the extend directory.
sys.path.insert(0,str(root/'extend'))
import check
x,y=check.run(False)
for table,key in [(x,'fits.csv'),(y,'residuals.csv')]:
 pd.testing.assert_frame_equal(table,pd.read_csv(key),check_exact=False,rtol=.0002,atol=.0001)
ind=x[x.model.eq('2017 2024 2026')&x.per_axis.eq(.2)].iloc[0]
assert .43<ind['2016']<.45 and .18<ind['2019']<.20
assert x.loc[x.model.eq('2016 2019 2026'),'2014'].max()<.0001
print('Verified archival checks, including the orbit fit without either earlier Subaru night.')
