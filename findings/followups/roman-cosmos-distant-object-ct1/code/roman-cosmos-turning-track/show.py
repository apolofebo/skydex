from shape import *
import sys
def read(v):
 a=pd.read_csv('step'+v+'.csv')
 d=np.geomspace(.7,600.,1200)
 ii=int(v[0])-1
 g=np.array([np.linalg.norm(x[ii]+[0,0,r]) for r in d])
 u=a[['vx','vy']].values[:,None,:]*24/206265*d[None,:,None]+w[None,ii:ii+1,:2]
 err=np.linalg.norm(u,axis=2)/(.0243276/g**.5)
 a['emin']=err.min(axis=1)
 a['r']=d[err.argmin(axis=1)]
 a['far']=np.max(np.where(err<=1,d[None,:],0.),axis=1)
 a['ra']=150+a.x/3597.3;a['dec']=2.2+a.y/3600
 return a
if __name__=='__main__':
 for v in sys.argv[1:]:
  a=read(v)
  print(v,len(a))
  print(a.query('speed*duration>.12 or rms<.012 or (N>=5 and speed>.4)').drop(columns=['x','y','ids','sta','sh','nmin']).round(4).head(18).to_string(index=False))
