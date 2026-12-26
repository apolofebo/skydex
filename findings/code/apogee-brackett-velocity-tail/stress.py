from lines import *
from emission import summary
import warnings,json
def repeat(Y,method):
 # Stride 2 with linear interpolation, retaining the original masks and grid.
 if method=='half':
  return np.array([[np.interp(X,X[::2],y[::2]) for y in ys] for ys in Y])
 if method=='alternate':
  return np.array([[np.interp(X,X+shift,y,left=np.nan,right=np.nan) for y,shift in zip(ys,[-420,420,-420,420,-420,420])] for ys in Y])
 return Y
def sensitivity(Y,d):
 from scipy.ndimage import gaussian_filter1d
 records=[]
 with warnings.catch_warnings():
  warnings.simplefilter('ignore')
  for m in ['standard','alternate','half']:
   p=np.array([[profile(y) for y in ys] for ys in repeat(Y,m)])
   vel,v,n,H=summary(p)
   records.append([m,len(p),sum(n>=4),sum((n>=4)&(abs(v-d.v1.values)>300))])
  # Positive controls injected in a line-free synthetic continuum at known velocity.
  rng=np.random.default_rng(251226)
  vals=rng.uniform(-990,990,300)
  for sign in [1,-1]:
   synth=1+sign*.19*np.exp(-.5*((X[None,None,:]-vals[:,None,None])/95.)**2)+rng.normal(0,.03,(len(vals),len(N),len(X)))
   P=np.array([[profile(y) for y in ys] for ys in synth])
   _,v,n,H=summary(P if sign==1 else 2-P)
   records.append(['simulated '+['absorption','emission'][sign==1],len(P),sum(n>=4),sum((n>=4)&(abs(v-vals)<30))])
 return pd.DataFrame(records,columns=['design','n','pass','result'])
