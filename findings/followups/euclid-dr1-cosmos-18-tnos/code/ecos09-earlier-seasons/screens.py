"""Repeat the stationary-sky veto independently at every translated position."""
from diagnostics import *
def screening(d,x,y):
 rows=[]
 for tag,v in [('alt',x),('nom',y)]:
  for interval,index in [('all',d.date<'2024-10'),('winter',d.season=='winter'),('archive',d.season=='archive')]:
   t=d[index].reset_index(drop=True)
   for cut in ['clip_all','unclipped','hsc-dr3','ls-dr10']:
    a,b=contributions(v[index],t.w.values,1e99,1e99 if cut=='unclipped' else 2)
    if cut in ['hsc-dr3','ls-dr10']:
     mask=pd.read_csv('masks.csv');ok=mask[(mask.path==tag)&(mask.survey==cut)].set_index('key').reindex(t.key).filter(regex='^m[0-9]').fillna(0).to_numpy()
     a*=ok;b*=ok
    z=scale(a.sum(axis=0)/np.sqrt(b.sum(axis=0)))
    rows.append(dict(path=tag,interval=interval,rule=cut,images=(b[:,0]>0).sum(),score=z[0],exceed=(z[1:]>=z[0]).sum()))
 return pd.DataFrame(rows)
if __name__=='__main__':
 d,x,y,_=load_d();s=screening(d,x,y);print(s.round(3).to_string(index=False));s.to_csv('screens.csv',index=False)
