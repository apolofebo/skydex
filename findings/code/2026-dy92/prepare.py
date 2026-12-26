from geom import *
import full
full.catalog()
df=pd.read_csv('initial.csv')
df=df[df.epoch==61200].reset_index(drop=True)
x,v=full.start(df)
df.to_csv('bodies.csv',index=False)
np.c_[x,v].tofile('initial.bin')
t=np.arange(61200-23000,61200+500+1,4.)
P=np.stack([eph[0,p].compute(t+2400000.5).T/au for p in [10,1,2,3,4,5,6,7,8]],axis=1)
P.tofile('planets.bin')
s=pd.read_csv('slow.csv',dtype={'tag':str,'site':str},keep_default_na=False)
s['mode']='raw'
t,ob,vel,ok=sky(s.t.values,s.site)
p,e,n=axes(s.ra.values,s.dec.values)
s['obsok']=ok
s.to_csv('tracks.csv',index=False)
np.c_[t,ob,vel,p,e,n].tofile('obs.bin')
print(len(t),len(x),P.shape,t.min(),t.max(),flush=True)
