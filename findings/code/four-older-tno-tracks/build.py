from geom import *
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
print(len(t),P.shape,t.min(),t.max(),flush=True)
