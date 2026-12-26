from diagnostics import *
def ranked(d,x,y):
 out=[]
 for k,b in [('all',d.date<'2024-10'),('archive',d.season=='archive'),('winter',d.season=='winter')]:
  vals=[];w=d[b].w.to_numpy()
  for v in (x,y):
   num,den=contributions(v[b],w)
   vals.append(num.sum(axis=0)/np.sqrt(den.sum(axis=0)))
  delta=vals[0]-vals[1];z=scale(delta)
  out.append(dict(period=k,observed=delta[0],scatter=mad(delta[1:]),score=z[0],exceed=sum(z[1:]>=z[0])))
 return pd.DataFrame(out)
if __name__=='__main__':
 d,x,y,_=load_d()
 q=ranked(d,x,y)
 q.to_csv('preference.csv',index=False)
 print(q)
