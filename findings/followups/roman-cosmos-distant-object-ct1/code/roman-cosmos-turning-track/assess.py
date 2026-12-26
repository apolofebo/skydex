from orbit import *
import csv
from scipy.optimize import least_squares
def assess():
 rows=[];allfits=[];sensitivity=[]
 for key,frame in [('all',d),('f062',d[d.band=='f062']),('f158',d[d.band=='f158']),('centroid',d.assign(ra_psf=d.ra,dec_psf=d.dec))]:
  for vr in np.arange(-4.5,4.50001,.5):
   z,r=fit(frame,vr)
   xx,v=make(z,A,O[0]); el=elements(z)
   sky=predict(z,A,O[0],T,O,T[0])
   residual=((sky-xyz(d.ra_psf.values,d.dec_psf.values))@A[:2].T*sec)
   hold=(d.band!=key).to_numpy()
   rows.append([key,*z,*el,(r*r).mean()**.5,(r*r).sum()/.015**2,np.max(np.linalg.norm(residual[hold],axis=1))])
   if key=='all' and vr==0:
    for i,e in enumerate(residual):allfits.append([d.file[i],d.label[i],*e])
   if key!='all':continue
   vec=xyz(d.ra_psf.values,d.dec_psf.values)
   def err(state):
    model=predict(state,A,O[0],T,O,T[0]);return ((model-vec)@A[:2].T*sec).ravel()
   h=np.array([.0001,.0001,.00001,.00001,.00001,0])
   j=np.column_stack([(err(z+w)-err(z-w))/(2*y) for w,y in zip(np.diag(h)[:5],h[:5])])
   for uncertainty in [.010,.015,.025]:
    cov=np.linalg.inv(j.T@j)*uncertainty**2
    sensitivity.append([vr,uncertainty,z[2],cov[2,2]**.5])
 pd.DataFrame(rows,columns='fit east north distance vE vN vR a e perihelion inclination rms chi_square held_max'.split()).to_csv('grid.csv',index=False)
 pd.DataFrame(sensitivity,columns='vR sigma distance formal_error'.split()).to_csv('sensitivity.csv',index=False)
 pd.DataFrame(allfits,columns='file label east north'.split()).to_csv('residuals.csv',index=False)
def report():
 g=pd.read_csv('grid.csv')
 print(g[g.vR==0].round(4).to_string(index=False));print(pd.read_csv('sensitivity.csv').query('vR==0'))
 print('closest approach 0 speed for scan')
 z,r=fit(d,0)
 for diff in [-10,-3,-1,0,1,3,10]:
  xx=z.copy();xx[2]+=diff
  def err(z1):
   mod=predict(np.insert(z1,2,xx[2]),A,O[0],T,O,T[0]);return ((mod-xyz(d.ra_psf.values,d.dec_psf.values))@A[:2].T*sec).ravel()
  q=least_squares(err,np.delete(xx,2),max_nfev=50,x_scale='jac')
  print(diff,np.sqrt((q.fun*q.fun).mean()),q.x[-1])
if __name__=='__main__':assess();report()
