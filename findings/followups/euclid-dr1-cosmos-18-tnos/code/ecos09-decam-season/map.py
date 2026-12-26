"""Rendered field response maps from the CTIO exposure pixels."""
from tests import *
def make(d,q):
 xx=np.linspace(-6.,6.,97);x,y=np.meshgrid(xx,xx)
 rows=[];imgs=[]
 for label,mask in [('search',d.date.between(*dates[0][1:])),('early',d.date.between(*dates[2][1:])),('late',d.date.between(*dates[1][1:])),('all',d.date.between(*dates[0][1:])|d.date.between(*dates[1][1:])|d.date.between(*dates[2][1:]))]:
  g=d[(d.bad<=.08)&mask]
  f=project(g,q[g.index],np.array([.4]),np.array([-1.8]),x.ravel(),y.ravel())[:,0,:]
  t=sumz(f,g.w.values).reshape(x.shape)
  r=np.hypot(x,y);b=t[(r>=3)&(r<=6)];z=(t-np.median(b))/mad(b)
  j=np.unravel_index(np.nanargmax(z),z.shape);k=np.unravel_index(np.nanargmax(np.where(r<1,z,-1e6)),z.shape)
  print(label,'center',z[48,48],'max',x[j],y[j],z[j],'near',x[k],y[k],z[k])
  imgs.append(t.ravel());rows.append(dict(group=label,n=len(g)))
 pd.DataFrame(np.c_[x.ravel(),y.ravel(),np.column_stack(imgs)],columns=['east','north','search','early','late','all']).round(4).to_csv('maps.csv',index=False)
if __name__=='__main__':make(*data())
