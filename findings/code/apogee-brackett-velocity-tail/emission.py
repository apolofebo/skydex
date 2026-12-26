from lines import *
def summary(P):
 select=(abs(X)<=1200)&np.isfinite(P)
 k=np.where(select,P,-100).argmax(axis=-1)
 high=np.take_along_axis(P,k[...,None],axis=-1)[...,0]-1
 vel=X[k].astype(float);vel[~((high>=.025)&select.any(axis=-1))]=np.nan
 v=np.full(len(P),np.nan); ok=np.any(np.isfinite(vel),axis=1)
 v[ok]=np.nanmedian(vel[ok],axis=1)
 return vel,v,(abs(vel-v[:,None])<=120).sum(axis=1),high
