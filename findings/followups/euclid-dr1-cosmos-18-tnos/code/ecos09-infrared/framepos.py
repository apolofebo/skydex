from eph import *
idx=arc.d[arc.d.site=='273']
dt=np.arange(0,1100,50)
tt=idx.utc.values[:,None]+dt/86400
s=CubicSpline(idx.utc,idx[['x','y','z']].values)
u=tt.ravel();v=solve(Time(u,format='mjd',scale='utc').tdb.mjd,s(u))[0].reshape(*tt.shape,2)
df=pd.DataFrame(dict(id=idx.id,vis=idx.utc,ra=v[:,0,0],dec=v[:,0,1],vra=(v[:,-1,0]-v[:,0,0])*3600/dt[-1],vdec=(v[:,-1,1]-v[:,0,1])*3600/dt[-1]))
print(df.head())
print( np.max(np.hypot((df.ra-idx.ra)*3600,(df.dec-idx.dec)*3600)))
df.to_csv('nisp-ephemeris.csv',index=False)
