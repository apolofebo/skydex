"""Night-level predictive tests and fits with a common zero point uncertainty per night."""
from assess import *

w=q.label.isin([A,B,'DY92'])
day=q.mjd.astype(int)
dates=sorted(set(day[w]))
def withheld(write):
 rows=[]
 for d in dates:
  take=(day!=d)
  v=o.res(fit([A,B],ids=take))
  mask=w & ~take
  rows.append([d,mask.sum(),rms(v[mask]),*v[mask].mean(0)])
 x=pd.DataFrame(rows,columns='day count held_out_rms mean_east mean_north'.split())
 if write:x.to_csv('withheld.csv',index=False,float_format='%.10g')
 return x

def refit(mask,floor):
 # Shared east and north offsets for each night, independent of one another.
 t=day[mask].to_numpy()
 err=np.where(cat[mask],.1,.2)
 L=np.linalg.cholesky(np.diag(err**2)+floor**2*(t[:,None]==t))
 T=np.linalg.inv(L)
 def residual(s): return (T@o.res(s)[mask]).ravel()
 s=base.copy()
 eps=np.array([1e-6]*3+[2e-10]*3)
 for j in range(15):
  J=np.stack([(residual(s+h)-residual(s-h))/2 for h in np.diag(eps)],axis=1)
  delta=np.linalg.lstsq(J,-residual(s),rcond=1e-12)[0]*eps
  s+=delta
  if np.linalg.norm(delta[:3])<1e-7:break
 # Linearized conditional errors in barycentric semimajor axis.
 def a(z):return o.elements(z)['a']
 grad=np.array([(a(s+h)-a(s-h))/2 for h in np.diag(eps)])
 return s,np.linalg.norm(grad@np.linalg.pinv(J))

def stress(write):
 rows=[]
 for floor in [0.,.05,.1,.2]:
  for n,mask in [('2016',cat|(q.label==A)),('2019',cat|(q.label==B)),('both',w)]:
   s,u=refit(mask,floor)
   v=o.res(s)
   rows.append([n,floor,o.elements(s)['a'],u,*[rms(v[q.label==k]) for k in [A,B,'DY92']]])
 x=pd.DataFrame(rows,columns='historical nightly_floor a_au sigma_a_au night2016 night2019 dy92'.split())
 if write:x.to_csv('stress.csv',index=False,float_format='%.10g')
 return x
if __name__=='__main__':
 print(withheld(True))
 print(stress(True).round(5))
 v=o.res(fit([A,B]))
 print('Joint',rms(v[w]),'old',rms(v[w&~cat]),'span',(q.mjd[w].max()-q.mjd[w].min())/365.25)
