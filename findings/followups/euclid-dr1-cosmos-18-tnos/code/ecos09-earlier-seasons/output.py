"""Serialize detector responses, background checks and sky-subtracted comparisons."""
from background import *
from paired import compute,loadscene
from diagnostics import allchecks
def extract():
 d=collect()
 d=d[d.bad<=.08].sort_values('key').reset_index(drop=True)
 d.to_csv('frames.csv',index=False)
 q=[np.load('pix/'+k+'.npz')['q']for k in d.key]
 for i,k in enumerate(['nom','alt']):
  a=sample(d,q,i)
  assert np.isfinite(a).all()
  for j,u in enumerate(np.array_split(a,2)):
   pd.DataFrame(np.rint(1000*u).astype(int)).to_csv(k+str(j)+'.csv',index=False)
 x,y=offsets();pd.DataFrame(dict(east=x,north=y)).to_csv('offsets.csv',index=False)
 ss=[ambient(d[d.season.isin(['winter','archive'])],tag) for tag in ['hsc-dr3','ls-dr10']]
 v=pd.concat([z for z,r in ss],ignore_index=True)
 v.to_csv('background.csv',index=False)
 mask=(abs(np.vstack([r for z,r in ss]))<2).astype(int)
 vv=pd.DataFrame(mask,columns=['m'+str(i)for i in range(mask.shape[1])])
 pd.concat([v[['key','path','survey']],vv],axis=1).to_csv('masks.csv',index=False)
def whole():
 extract();compute(loadscene());allchecks()
if __name__=='__main__':whole()
