from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
import orbit as o
from orbit import np,pd
q=o.q
base=o.z['seed']
cat=q.label=='DY92'
a=np.arctan2(o.c0[:,1],o.c0[:,0]);o.e[:]=np.c_[-np.sin(a),np.cos(a),0*a]
o.n[:]=np.cross(o.c0,o.e)
A='H359706';B='H360027';C='H359532'
def fit(names,angle=.1,sub=.2,current=True,ids=None):
 w=q.label.isin(names)
 if current:w|=cat
 if ids is not None:w=w & ids
 return o.solve(w.to_numpy(),np.where(cat,angle,sub))
def rms(v):return np.sqrt(np.mean(np.sum(v*v,axis=-1)))
def fieldtest(write, equal=False, return_pairs=False):
 ids=None
 groups=q[~cat].groupby('label').groups
 keys=list(groups)
 which=np.array([int(q.mjd.iloc[groups[k][0]]) for k in keys])
 idx=np.zeros((len(keys),len(q)))
 for j,k in enumerate(keys):idx[j,groups[k]]=1/len(groups[k])
 rows=[]
 scores={}
 for j,k in enumerate(keys):
  p=fit([k],angle=.2 if equal else .1); rr=o.res(p)
  val=np.sqrt(idx@np.sum(rr*rr,axis=1))
  for h in np.flatnonzero(which!=which[j]):
   scores[k,keys[h]]=val[h]
  ranking=np.argsort(np.where(which==which[j],np.inf,val))
  for rank,h in enumerate(ranking[:2]):
   rows.append([k,which[j],len(groups[k]),val[j],rms(rr[cat]),rank+1,keys[h],val[h]])
 control=pd.DataFrame(rows,columns='input day count in_rms dy92_rms rank other out_rms'.split())
 print(control[control.input.isin([A,B,C])].round(3))
 print(control[control['rank']==1].nsmallest(7,'out_rms').round(3))
 if write:control.to_csv('equal.csv' if equal else 'controls.csv',index=False,float_format='%.10g')
 pairs=pd.DataFrame([[k,h,x,scores[h,k]] for (k,h),x in scores.items() if k in q.loc[q.mjd.lt(58000),"label"].values],columns="tag2016 tag2019 predict2019 predict2016".split())
 if write and not equal:pairs.to_csv("crossnight.csv",index=False,float_format="%.8g")
 return pairs if return_pairs else control
def outcomes(write):
 rows=[]
 for m,keys in [('2016',[A]),('2019',[B]),('both',[A,B]),('alternative',[C]),('wrong-pair',[C,B])]:
  for sigma in [.03,.1,.25,.5]:
   s=fit(keys,sigma)
   r=o.res(s)
   rows.append([m,sigma,*[rms(r[q.label==k]) for k in [A,B,C,'DY92']],*o.elements(s).values()])
 s=fit([A,B],current=False)
 print('Historical data alone, reciprocal a',2/np.linalg.norm(s[:3])-s[3:]@s[3:]/sum(o.z['gm']))
 x=pd.DataFrame(rows,columns=['fit','weight','night2016','night2019','alternative','dy92']+list(o.elements(base)))
 print(x[x.weight==.1].iloc[:,:11].round(5).to_string(index=False))
 if write:x.to_csv('sensitivity.csv',index=False,float_format='%.10g')
 return x
if __name__=='__main__':outcomes(True);fieldtest(True);fieldtest(True,True)
