from full import *
def old(d):
 x,v=start(d)
 rem=d.epoch.values.copy().astype(float)
 for sign in [1,-1]:
  t=61200.-sign*np.arange(0,abs(min(rem)-61200)+32,8.)[::-1] if sign==1 else np.arange(61504.,61199.,-8.)
  pos=np.stack([eph[0,p].compute(t+2400000.5).T/au for p in [10,1,2,3,4,5,6,7,8]],axis=1)
  for j in range(len(t)-1):
   I=(rem-t[j+1])*sign<0
   if not I.any():continue
   h=(t[j+1]-rem[I])[:,None];r=x[I];u=v[I]
   a=accel(r,pos[j])
   b=accel(r+u*h/2+a*h*h/8,(pos[j]+pos[j+1])*.5)
   c=accel(r+u*h+b*h*h/2,pos[j+1])
   x[I]=r+u*h+h*h*(a+2*b)/6
   v[I]=u+h*(a+4*b+c)/6
   rem[I]=t[j+1]
 assert np.all(rem==61200)
 return x,v
if __name__=='__main__':
 import full
 d=pd.read_csv('initial.csv')
 ob=pd.read_csv('two.csv').merge(pd.read_csv('states.csv'),on='file').drop_duplicates('visit')
 d=d[d.epoch!=61200].copy()
 x,v=old(d)
 full.start=lambda f:(x,v)
 d['orig_epoch']=d.epoch;d['epoch']=61200
 full.screen(d,ob)
 Path('near.csv').rename('nearOther.csv')
