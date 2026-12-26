from orbit import *
def rms(x):return np.sqrt(np.mean(np.sum(x*x,axis=1)))
def sigma_a(s,m,err):
 dp=np.array([1e-6]*3+[2.e-10]*3)
 J=np.stack([(res(s+h)-res(s-h))/(2*b) for h,b in zip(np.diag(dp),dp)],axis=-1)[m]/err[m,None,None]
 J=J.reshape(-1,6);dx=np.array([(elements(s+h)['a']-elements(s-h)['a'])/(2*b) for h,b in zip(np.diag(dp),dp)])
 return np.linalg.norm(dx@np.linalg.pinv(J))
def reduce():
 summary=[];tasks=[];fits=[]
 for a0 in pd.read_csv('initial.csv').itertuples():
  name=a0.fmg_name
  S=np.array([a0.x,a0.y,a0.z,a0.vx,a0.vy,a0.vz])
  f=(q.name==name).values;primary=f&(q.source=='HSC').values;itf=f&~primary
  for errcase,err in [('base',q.sigma.values),('equal',np.full(len(q),.2)),('floor',np.hypot(q.sigma.values,.20)*np.sqrt(q.groupby(['name',np.floor(q.mjd)]).name.transform('size').values))]:
   u=solve(S,primary,err);w=solve(S,f,err)
   R=res(w)
   e0=elements(u);e1=elements(w)
   su=sigma_a(u,primary,err);sw=sigma_a(w,f,err)
   summary.append([name,errcase,primary.sum(),itf.sum(),np.ptp(q.mjd.values[primary])/365.25,np.ptp(q.mjd.values[f])/365.25,rms(res(S)[itf]),rms(res(u)[itf]),rms(res(u)[primary]),rms(R[primary]),rms(R[itf]),rms(R[f]),e0['a'],e1['a'],e1['q'],su,sw,su/sw])
   if errcase=='base':
    fits.append([name,*w,*e1.values()])
    for day in np.unique(np.floor(q.mjd.values[f])):
     hold=f&(np.floor(q.mjd.values)==day)
     p=solve(S,f&~hold,err);P=res(p)
     tasks.append([name,day,q.source.values[hold][0],hold.sum(),rms(P[hold]),*P[hold].mean(0),rms(R[hold])])
 return pd.DataFrame(summary,columns='name errors n_hsc n_itf years0 years1 original refit hsc0 hsc1 itf joint a0 a1 q1 sigma_a0 sigma_a1 gain'.split()),pd.DataFrame(tasks,columns='name day source count withheld east north fitted'.split()),pd.DataFrame(fits,columns=['name','x','y','z','vx','vy','vz',*e1.keys()])
if __name__=='__main__':
 x,y,z0=reduce()
 for data,file in zip((x,y,z0),('fit','withheld','catalog')):data.to_csv(file+'.csv',index=False,float_format='%.13g')
 print(x[x.errors=='base'].round(4).to_string(index=False));print(y[y.source=='ITF'].round(3).to_string(index=False))
