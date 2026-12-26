from reduce import *
from scipy.interpolate import RectBivariateSpline
def raw():
 df,a=load()
 df.to_csv('used.csv',index=False)
 a=a/df.seconds.to_numpy()[:,None,None]
 np.save('cube.npy',a)
def select(data,df,mode='template',prt=True):
 y,x=np.mgrid[-38:39,-38:39];radius=np.hypot(x,y)
 vals=[]
 for name,g in df.groupby('visit'):
  i=g.index.to_numpy()
  L=np.median(data[i],axis=0)
  ref=np.median(data[(df.visit!=name)&(df.visit!='ifoo02')],axis=0)
  if mode=='rotate':ref=L[::-1,::-1]
  if mode=='global':ref=np.median(data[df.visit!='ifoo02'],axis=0)
  ref=ref*np.sum(L[radius<1.8])/np.sum(ref[radius<1.8])
  res=L-ref
  q=gaussian_filter(res,.64)
  ok=(radius>=2.45)&(radius<=6.5)
  yy,xx=np.unravel_index(np.argmax(q*ok),q.shape)
  a,b=xx-38,yy-38
  k=(radius>2.)&(np.hypot(x-a,y-b)<2.99)
  tm=RectBivariateSpline(np.arange(-38,39),np.arange(-38,39),np.median(data[df.visit!='ifoo02'],axis=0))
  def fn(z):
   l,u,F,c=z
   return ((tm.ev(y[k]-u,x[k]-l)*F+c)-res[k])
  f=least_squares(fn,[a,b,.06,0],loss='soft_l1',f_scale=.028,bounds=([a-1.6,b-1.6,0,-.04],[a+1.6,b+1.6,.2,.04]))
  l,u,F,c=f.x
  mat=g[['xx','xy','yx','yy']].values.mean(0).reshape(2,2)
  e,n=1000*mat@np.r_[l,u]
  vals.append([name,len(g),g.mjd.mean(),l,u,F,np.std(f.fun),e,n,np.hypot(e,n),np.rad2deg(np.arctan2(e,n))%360])
 t=pd.DataFrame(vals,columns='visit count mjd x y ratio rms east north sep pa'.split())
 if prt:print(t.round(3).to_string(index=False),flush=True)
 return t
if __name__=='__main__':
 select(np.load('cube.npy'),pd.read_csv('used.csv')).to_csv('masked.csv',index=False)
