from tests import *
d,q=data();m=d[d.date.between(*dates[0][1:])]
rows=[]
def evaluate(label,g,mode='base',pmax=4,clip=2):
 y,x=offsets()
 w=g.w.to_numpy()
 if mode=='uniform':w=np.ones(len(g))
 if mode=='original':w=g.weight.to_numpy()
 z=project(g,q[g.index],np.array([.4]),np.array([-1.8]),y,x)
 a=stat(sumz(z,w,pmax,clip))[0]
 response=z[:,0,0];v=(w*np.where(abs(response)<=pmax,np.clip(response,-clip,clip),0))
 nights=pd.Series(v).groupby(g.date.values).sum()
 rows.append(dict(test=label,frames=len(g),nights=len(nights),positive=int((nights>0).sum()),score=a[0],exceed=int(sum(a[1:]>=a[0]))))
for k in [.02,.04,.06,.08,.1,.15]:evaluate('field_bad_'+str(k),m[m.bad<=k])
u=m[m.bad<=.08]
for p in ['uniform','original']:evaluate(p,u,p)
for a,b in [[3,1.5],[4,3],[6,2],[10,3]]:evaluate('filter_'+str(a)+'_'+str(b),u,pmax=a,clip=b)
for j in ['proposal','band']:
 for g,w in u.groupby(j):evaluate(g,w)
for key,v in zip(['first','second','third'],np.array_split(np.unique(u.date),3)):evaluate(key,u[u.date.isin(v)])
for k in u.date.unique():evaluate('exclude_'+k,u[u.date!=k])
t=pd.DataFrame(rows);t.to_csv('robust.csv',index=False);print(t.head(20).round(2).to_string(index=False));print(t.tail(24).score.agg(['min','max']))
