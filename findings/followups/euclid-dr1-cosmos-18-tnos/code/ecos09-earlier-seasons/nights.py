"""Nightly contributions, opposition robustness and the two foreground fields."""
from diagnostics import *
def compute():
 d,alt,nom,_=load_d()
 take=d.date<'2024-10'
 x=d[take]
 opp=pd.to_datetime(x.date).dt.year+(pd.to_datetime(x.date).dt.month>7)
 clean=~x.date.isin(['2024-01-07','2024-02-06'])
 cuts=[('omit sky fields',clean),('winter omit sky fields',clean&(x.season=='winter'))]
 cuts += [('omit season '+str(k),opp!=k)for k in sorted(opp.unique())]
 for k in sorted(opp.unique()):cuts.append(('season '+str(k),opp==k))
 nights=[];groups=[]
 for tag,v in [('alt',alt),('nom',nom)]:
  a,b=contributions(v[take],x.w.to_numpy())
  for date,j in x.groupby('date').indices.items():
   den=b[j,0].sum()
   nights.append(dict(path=tag,date=date,season=opp.iloc[j[0]],images=len(j),accepted=(b[j,0]>0).sum(),weighted_signal=a[j,0].sum(),weight2=den))
  for label,j in cuts:
   scale2=b[j].sum(axis=0)
   scores=scale(np.divide(a[j].sum(axis=0),np.sqrt(scale2),out=np.full_like(scale2,np.nan),where=scale2>0))
   groups.append(dict(path=tag,subset=label,images=j.sum(),nights=x[j].date.nunique(),score=scores[0],valid=np.isfinite(scores[1:]).sum(),exceed=(scores[1:]>=scores[0]).sum()if np.isfinite(scores[0])else np.nan))
 return pd.DataFrame(nights),pd.DataFrame(groups)
def verify():
 for f,t in zip(['nights.csv','seasons.csv'],compute()):
  pd.testing.assert_frame_equal(t,pd.read_csv(f),check_dtype=False,atol=1e-7)
if __name__=='__main__':
 n,g=compute();n.to_csv('nights.csv',index=False);g.to_csv('seasons.csv',index=False)
 print(g.round(3).to_string(index=False))
