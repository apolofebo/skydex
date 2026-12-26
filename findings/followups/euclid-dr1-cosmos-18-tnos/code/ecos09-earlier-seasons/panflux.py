from panscan import *
from inspect_flux import offsets,scale,score,bands
from types import SimpleNamespace as NS
from scipy.signal import fftconvolve
def measure_one(r):
 z=np.load(Path('panpix',r.file+'.npz'))
 im=z['p'];lo=int(z['lo'])
 h,w,b,_,_,_=head(r.file)
 assert hashlib.sha256(b).hexdigest()==r.header_sha
 w.wcs.crpix[1]-=lo
 p=w.all_world2pix([[r.ra1,r.dec1],[r.ra0,r.dec0]],0)
 corr,tpl,nref,sc,zp=prof(im,w,NS(nm=r.key,mjd=r.mjd),p.mean(0),r.seeing)
 if sc>.2:raise ValueError('poor Gaia registration')
 filt=tpl-tpl.mean();a,b=offsets()
 outputs=[];background=[]
 for (x,y),sky in zip(p+corr[:2],[[r.ra1,r.dec1],[r.ra0,r.dec0]]):
  m,j=np.rint([x,y]).astype(int)
  q=im[j-72:j+73,m-72:m+73].astype(float)
  if q.shape!=(145,145)or not np.isfinite(q).all():raise ValueError('masked sky')
  mat=w.all_world2pix(np.array(sky)+np.diag([1/3600/np.cos(np.radians(sky[1])),1/3600]),0)-[x-corr[0],y-corr[1]]
  uv=(np.c_[a,b]@mat+[x-m+72,y-j+72]).T[::-1]
  s=fftconvolve(q,filt[::-1,::-1],mode='same')/(filt**2).sum()
  raw=map_coordinates(s,uv,order=1)
  scatter=mad(raw[1:]);u=scale(raw)
  if not (scatter>0 and np.mean(abs(u)>5)<.08):raise ValueError('crowded field')
  outputs.append(u);background.append(scatter)
 sig=np.mean(background)
 wt=10**(.4*(zp+bands.loc[r.band,'zpshift']-bands.loc[r.band,'mag']))/sig
 if not (.0001<wt<2):raise ValueError('implausible flux scale')
 return dict(xshift=corr[0],yshift=corr[1],nref=nref,scatter=sc,zpgaia=zp,noise=sig,w=wt),np.stack(outputs)
def allflux():
 rows=[];vals=[]
 for r in pd.read_csv('panlist.csv').itertuples(index=False):
  row=dict(r._asdict(),url=base+r.file)
  f=Path('panpix',r.file+'.npz')
  if not f.exists():row['status']='no strip'
  else:
   z=np.load(f)
   row.update(start=int(z['start']),stop=int(z['stop']),data_sha=str(z['sha']))
   try:
    meta,z=measure_one(r)
    row.update(**meta,status='used',alternate=z[0,0],nominal=z[1,0]);vals.append(z)
   except Exception as e:row['status']=str(e)[:90]
  rows.append(row)
 d=pd.DataFrame(rows);print(d.status.value_counts(),flush=True)
 d.to_csv('pansurvey.csv',index=False)
 if not vals:return
 v=np.stack(vals);m=d[d.status=='used']
 a=np.rint(np.vstack((v[:,0],v[:,1]))*1000).astype(int)
 pd.DataFrame(a).to_csv('panvalues.csv',index=False)
 w=m.w.to_numpy()
 print(len(v),m.date.nunique(),np.linalg.norm(w))
 for tag,z in zip(['alt','nom'],[v[:,0],v[:,1]]):
  y=score(z,w);print(tag,y[0],sum(y[1:]>=y[0]))
if __name__=='__main__':allflux()
