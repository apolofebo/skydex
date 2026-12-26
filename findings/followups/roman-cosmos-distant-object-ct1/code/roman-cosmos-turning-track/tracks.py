import pandas as pd,numpy as np
from scipy.spatial import cKDTree
from shape import w
import sys
def scan(v,shadow=False):
 a=pd.read_parquet('visit%d.parquet'%v)
 z=pd.read_parquet('visit%d.parquet'%(3 if v!=3 else 1),columns=['px','py'])
 p=a[['px','py']].to_numpy();t=a.hr.to_numpy();ep=a.epoch.to_numpy()
 labels=np.unique(ep)
 ids={e:np.where(ep==e)[0] for e in labels}
 clock={e:float(np.median(t[ids[e]])) for e in labels}
 trees={e:cKDTree(p[ids[e]]) for e in labels}
 nr=cKDTree(z[['px','py']]).query(p,distance_upper_bound=.11)[0]
 a['stationary']=np.isfinite(nr)
 a['sharp']=(~a.is_extended)&(a.psf_flags==0)&(a.fwhm<.50)
 good=(~a.stationary)&a.sharp
 print(v,len(a),good.sum(),a.stationary.sum(),flush=True)
 h=np.where(good&(a.band=='f158'))[0]
 b=np.where(good&(a.band=='f062'))[0]
 hi=cKDTree(p[b]).sparse_distance_matrix(cKDTree(p[h]),2.5,output_type='ndarray')
 ii=b[hi['i']];jj=h[hi['j']]
 d=t[jj]-t[ii];vv=(p[jj]-p[ii])/d[:,None];speed=np.linalg.norm(vv,axis=1)
 ok=(d>.028)&(speed>.13)&(speed<5.3)&(hi['v']>.052)&(abs(a.ab.values[ii]-a.ab.values[jj])<2.3)
 dist=np.geomspace(18.,520.,60)
 err=np.vstack([np.sqrt(np.sum((vv+(1 if not shadow else -1)*w[v-1,:2]*206265/24/r)**2,axis=1))-.025*206265/24/r**1.5 for r in dist])
 tol=.044/d
 ok&=(err.min(axis=0)<tol)
 ii=ii[ok];jj=jj[ok];vv=vv[ok]; d=d[ok]
 print('seeds',len(ii),flush=True)
 def fit(tt,xx):
  ix=np.maximum(inds,0);mask=inds>=0;h=mask.sum(axis=1)
  tm=(tt[ix]*mask).sum(axis=1)/h
  xm=(xx[ix]*mask[:,:,None]).sum(axis=1)/h[:,None]
  dt=(tt[ix]-tm[:,None])*mask
  vel=np.sum(dt[:,:,None]*xx[ix],axis=1)/np.sum(dt**2,axis=1)[:,None]
  off=xm-vel*tm[:,None]
  return off,vel,ix,mask,h
 def reselect(x,vv,threshold):
  inds=np.full((len(x),len(labels)),-1)
  for e in labels:
   dd,nn=trees[e].query(x+vv*clock[e],distance_upper_bound=threshold)
   ok=np.isfinite(dd);inds[ok,e]=ids[e][nn[ok]]
  return inds
 inds=reselect(p[ii]-vv*t[ii,None],vv,.072)
 inds=inds[(inds>=0).sum(axis=1)>=4]
 inds=np.unique(inds,axis=0)
 for trig in [.045,.052]:
  x,vel,ix,mask,h=fit(t,p)
  inds=reselect(x,vel,trig)
  inds=np.unique(inds[(inds>=0).sum(axis=1)>=4],axis=0)
 x,vel,ix,mask,h=fit(t,p)
 residual=np.sqrt(np.sum(np.sum((x[:,None,:]+vel[:,None,:]*t[ix,None]-p[ix])**2,axis=2)*mask,axis=1)/h)
 print('linear paths',len(inds),flush=True)
 rows=[]
 for n,y in enumerate(inds):
  m=a.iloc[y[y>=0]]
  if m.band.nunique()<2:continue
  sta=m.stationary.mean();sh=m.sharp.mean()
  if sta>.4 or sh<.5:continue
  sp=np.linalg.norm(vel[n])
  if sp<.13:continue
  f=m.groupby('band').ab.agg(['min','max','median','size'])
  dm=(f['max']-f['min']).max()
  if dm>1:continue
  rows.append([n,v,h[n],f['size'].min(),residual[n],sta,sh,sp,m.hr.max()-m.hr.min(),*x[n],*vel[n],*f['median'].values,dm,m.det_significance.median(),','.join(map(str,m.index))])
 q=pd.DataFrame(rows,columns='n v N nmin rms sta sh speed duration x y vx vy m1 m2 dm sn ids'.split())
 code=str(v)+('reverse' if shadow else '')
 q=q.sort_values(['N','rms'],ascending=[False,True]);q.to_csv('step'+code+'.csv',index=False)
 print(code,len(q),q.drop(columns='ids').round(3).head(8).to_string(index=False),flush=True)
if __name__=='__main__':scan(int(sys.argv[1]),len(sys.argv)>2)
