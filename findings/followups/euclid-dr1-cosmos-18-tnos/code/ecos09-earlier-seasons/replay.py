"""Offline numerical check of the submitted measurements and controls."""
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
from diagnostics import *
from paired_rank import ranked
from screens import screening
from aperture import grade
import nights
def run():
 d,x,y,s=load_d()
 nights.verify()
 m=pd.read_csv('manifest.csv')
 t=pd.read_csv('tracks.csv').set_index('key')
 prev=pd.read_csv('overlap.csv')
 o=pd.read_csv('offsets.csv')
 assert len(o)==309 and o.iloc[0].abs().sum()==0 and o.duplicated().sum()==0
 assert (o.iloc[1:].pow(2).sum(axis=1).between(9,104)).all()
 assert not set(prev.key)&set(m[m.status.isin(['tested','reference'])].key)
 assert m.key.is_unique
 assert set(d.key)==set(m[m.status=='tested'].key)
 assert d.key.is_unique and len(d)==len(x)==len(y) and x.shape[1]==y.shape[1]==len(o)
 assert set(t.loc[t.date<'2024-10'].index)==set(m[(m.date<'2024-10')&(m.status!='reference')].key)
 q=t.loc[d.key]
 assert np.allclose(np.hypot(q.east,q.north),d.distance,atol=1e-6)
 assert np.max(np.abs((q.alt_ra-q.pta)*np.cos(np.deg2rad(q.alt_dec))*3600-q.east))<2e-5
 assert np.max(np.abs((q.alt_dec-q.ptd)*3600-q.north))<1e-5
 assert np.allclose(d.raw.to_numpy(),y[:,0],atol=.00051)
 assert (d.bad<=.08).all() and (d.scatter<=.18).all()
 b=pd.read_csv('bands.csv').set_index('band').loc[d.band]
 assert np.allclose(10**(.4*(d.gaiazero+b.zpshift.values-b.mag.values))/d.rms,d.w)
 assert set(s.key)<=set(d.key)
 h=pd.read_csv('patches.csv')
 assert set(h.integration)<=set(m.key)
 assert set(h[h.day==h.night].integration)==set(d[d.season=='winter'].key)
 paired=pd.read_csv('paired.csv')
 for r in paired.iloc[:,0:7].itertuples():
  ids=h[(h.band==r.band)&(h.night==r.date)]
  assert len(ids)==r.on+r.off and sum(ids.day==r.date)==r.on
 pd.testing.assert_frame_equal(grade(),pd.read_csv('years.csv'),check_dtype=False,atol=1e-5)
 flags=screening(d,x,y)
 pd.testing.assert_frame_equal(flags,pd.read_csv('screens.csv'),check_dtype=False,atol=1e-5)
 z=ranked(d,x,y);pd.testing.assert_frame_equal(z,pd.read_csv('preference.csv'),check_dtype=False,atol=1e-5)
 maps=pd.read_csv('maps.csv')/500
 assert len(maps)==97**2 and np.isfinite(maps.values).all()
 allchecks(True)
 a=pd.read_csv('checks.csv');a=a[(a.path=='candidate')&(a['mode']=='base')].set_index('group')
 for col,key in [('past','archive'),('winter','winter'),('combined','early')]:
  assert abs(maps[col].iloc[len(maps)//2]-a.loc[key,'score'])<.02
 print('Offline checks complete')
if __name__=='__main__':run()
