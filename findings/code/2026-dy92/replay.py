"""Recompute all 3,190 pairings, alternate fits and night tests offline."""
from stress import *
import json,seed
f=pd.read_csv('field.csv')
s=pd.read_csv('short.csv')
assert len(s)==359 and s.name.nunique()==256
assert len(f)==610 and set(f.station)=={'T09'}
assert list(f.groupby(f.mjd.astype(int)).tag.nunique())==[145,22]
assert list(f.tag)==list(q[~cat].label)
np.testing.assert_allclose(f[['mjd','ra','dec']],q[~cat][['mjd','ra','dec']])
for k in [A,B,C,'DY92']:
 t=q[q.label==k]
 if k=='DY92':
  rows=json.load(open('apiobs.json'))[0]['OBS80'].splitlines()
  assert len(rows)==17
 else:
  assert s[(s.name=='2026 DY92')&(s.tag==k)].line.iloc[0]==f[f.tag==k].line.iloc[0]
  rows=[l for l in open('history.txt') if l[5:12]==k]
 assert len(rows)==len(t)
 for l,r in zip(rows,t.itertuples()):
  ra=15*(int(l[32:34])+int(l[35:37])/60+float(l[38:44])/3600)
  dec=int(l[45:47])+int(l[48:50])/60+float(l[51:56])/3600
  assert l[77:80]==r.site and l[44]=='+'
  np.testing.assert_allclose([ra,dec,float('0'+l[25:32].strip())],[r.ra,r.dec,r.mjd%1],atol=1e-10,rtol=0)
elem=pd.read_csv('elements.csv')
np.testing.assert_allclose((seed.start(elem).reshape(2,2,3)@seed.ROT).reshape(2,6),np.vstack([base,base]),rtol=1e-11,atol=1e-13)
def check(filename,df,tol=.005):
 saved=pd.read_csv(filename)
 assert list(df.columns)==list(saved.columns) and df.shape==saved.shape
 for c in df:
  if df[c].dtype.kind in 'iuf':
   np.testing.assert_allclose(df[c],saved[c],atol=tol,rtol=1e-5)
  else:assert list(df[c].astype(str))==list(saved[c].astype(str))
p=fieldtest(False,return_pairs=True)
check('crossnight.csv',p)
assert len(p)==3190
for col in ['predict2019','predict2016']:
 m=p.nsmallest(2,col)
 assert list(m.tag2016)==[A,'H481953'] and list(m.tag2019)==[B,'H360026']
 print(col,m[col].round(4).tolist())
check('equal.csv',fieldtest(False,equal=True))
check('sensitivity.csv',outcomes(False))
check('stress.csv',stress(False),.0002)
check('withheld.csv',withheld(False),.0002)
v=o.res(fit([A,B]))
print('Joint',rms(v[w]),'old',rms(v[w&~cat]),'current',rms(v[cat]),'span',(q.mjd[w].max()-q.mjd[w].min())/365.25)
print('Offline replay passed.')
