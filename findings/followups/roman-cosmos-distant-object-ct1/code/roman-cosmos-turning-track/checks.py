from orbit import *
from scipy.spatial import cKDTree
z,r=fit(d,0)
aff=[];cos=[];cov=[];comp=[];summary=[]
for k in (1,2,3):
 b=pd.read_parquet('visit%d.parquet'%k)
 d0=d[d.visit==k]
 if k==1:
  e=b.drop_duplicates('epoch').sort_values('mjd');tt,obs=states(e)
 else:
  e=b.drop_duplicates('epoch').sort_values('mjd');tt=Time(e.mjd.values,format='mjd',scale='utc').tdb.mjd
  tau=tt-T[T.size-1 if k==3 else 0];tt0=O[T.size-1 if k==3 else 0]
  vz=pd.read_csv('states.csv').drop_duplicates('file').set_index('file').loc[d0.file.iloc[-1 if k==3 else 0]][['ux','uy','uz']].values*86400/au
  obs=tt0+tau[:,None]*vz
 pq=angle(predict(z,A,O[0],tt,obs,T[0]))
 for epoch,(ra,dec) in zip(e.epoch,pq):
  a=b[b.epoch==epoch]
  dv=a.copy()
  dv['r']=np.hypot((a.ra_psf-ra)*3597.3,(a.dec_psf-dec)*3600)
  near=dv.loc[dv.r.idxmin()]
  cov.append([k,epoch,near.file,near.mjd,ra,dec,near.r,near.label])
 if k==1: continue
 # local affine transformation and stable compact-source controls from each date
 mf=[]
 for o in d0.itertuples():
  c=b[b.file==o.file].copy()
  dxy=c[['x_psf','y_psf']].values-[o.x_psf,o.y_psf]
  dr=np.linalg.norm(dxy,axis=1)
  ids=np.argsort(dr)[1:46]
  tr=np.linalg.lstsq(dxy[ids],c[['px','py']].values[ids]-[o.px,o.py],rcond=None)[0].T
  aff.append([o.file,*tr.ravel()])
  mf.append(c[~c.is_extended & (c.psf_flags==0)&(c.det_significance>6)])
 for band in ['f062','f158','both']:
  rows=range(len(mf)) if band=='both' else [i for i,q in enumerate(mf) if q.band.iloc[0]==band]
  first,*others=[mf[i] for i in rows]
  arrays=[first[['px','py']].values]
  dists=[]
  for q in others:
   ds,ii=cKDTree(q[['px','py']]).query(arrays[0])
   arrays.append(q[['px','py']].values[ii]);dists.append(ds)
  ok=np.max(dists,axis=0)<.075
  dt=24*(d0.mjd.values[list(rows)]-d0.mjd.values[list(rows)].mean())
  motion=np.tensordot(dt,np.array(arrays)[:,ok,:],axes=1)/(dt@dt)
  v=dt@d0[['px','py']].values[list(rows)]/(dt@dt)
  comp.append([k,band,len(motion),*np.median(motion,axis=0),*np.quantile(abs(motion),.95,axis=0),*v])
  for a1,a2 in motion:cos.append((k,band,a1,a2))
pd.DataFrame(aff,columns='file A B C D'.split()).to_csv('affine.csv',index=False)
pd.DataFrame(cov,columns='visit epoch nearest_file mjd ra dec nearest_arcsec label'.split()).to_csv('coverage.csv',index=False)
pd.DataFrame(comp,columns='visit band N medvx medvy abs95vx abs95vy vx vy'.split()).to_csv('control.csv',index=False)
pd.DataFrame(cos,columns='visit band vx vy'.split()).to_csv('checks.csv',index=False)
print(pd.read_csv('control.csv').round(3).to_string(index=False))
for k,a in pd.read_csv('coverage.csv').groupby('visit'):
 print(k,a.nearest_arcsec.values.round(3))
