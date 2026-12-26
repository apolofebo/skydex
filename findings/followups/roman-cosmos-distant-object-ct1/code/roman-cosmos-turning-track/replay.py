"""Offline replay of the linked candidate and strongest competing pair."""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from orbit import *
from pairs import pairs
from pixassess import check
from astropy.coordinates import SkyCoord
p=pairs().reset_index(drop=True)
np.testing.assert_allclose(p,pd.read_csv('pairs.csv'),rtol=1e-5)
print('Pairs',len(p),p.head(3))
assert len(p)==781 and (p.loc[1,['n2','n3']].values==[5,28]).all()
print('Separation (arcsec)',SkyCoord(d.ra_psf.values,d.dec_psf.values,unit='deg')[0].separation(SkyCoord(d.ra_psf.iloc[4],d.dec_psf.iloc[4],unit='deg')).arcsec)
print('First to last, days',np.ptp(d.mjd.values))
for k,g in d.groupby('visit'):
 dt=(g.mjd-g.mjd.mean()).values*24
 v=dt@g[['px','py']].values/(dt@dt)
 print(k,'velocity arcsec/hour',v,'median AB',g.groupby('band').ab.median().to_dict())
pix=check()
assert np.max(np.hypot(pix.east,pix.north))<.012
a=d.join(pix.set_index('row')[['east','north']]).dropna(subset=['east','north'])
a.ra_psf+=a.east/3597.3
a.dec_psf+=a.north/3600
alt=pd.concat([d.iloc[:4],pd.read_csv('alt.csv')])
for tag,q in [('all',d),('f062',d[d.band=='f062']),('f158',d[d.band=='f158']),('pixels',a),('alternative',alt),('free',d)]:
 z,r=fit(q,None if tag=='free' else 0)
 rms=np.sqrt((r*r).mean())
 print(tag,'state',z.round(6),'RMS per axis (mas)',round(rms*1000,3))
 if tag in ['f062','f158']:
  hold=(d.band!=tag).to_numpy()
  err=(predict(z,A,O[0],T,O,T[0])-xyz(d.ra_psf.values,d.dec_psf.values))@A[:2].T*sec
  mx=np.max(np.linalg.norm(err[hold],axis=1))
  print('Other band worst residual (mas)',mx*1000)
  assert mx<.025
 if tag=='all':
  assert abs(z[2]-36.671)<.002 and abs(rms-.007056)<1e-5
  print('Conditional barycentric a, e, q, i',elements(z))
 if tag=='pixels':assert 36<z[2]<36.2 and rms<.01
 if tag=='alternative': assert rms>.030
for key in ['nearBase','nearOther','closest']:
 print(key,pd.read_csv('identity/'+key+'.csv').head(1).to_string(index=False))
print('Replay passed.')

from check_window import check as check_window
check_window()

q=pd.read_csv('december.csv')
published=pd.read_csv('program1091.csv')
assert len(published)==41 and published.source.nunique()==5
for model,rows in q.groupby('model'):
    assert len(rows)==53 and rows.nearest.notna().sum()==41
    np.testing.assert_allclose(rows.mjd_utc.values[12:],published.mjd_utc.values,atol=0.000001,rtol=0)
    print('Dec 15',model,'nearest published (arcsec)',rows.nearest.min())
    assert rows.nearest.min()>1124 and rows.max_radius.max()<68
