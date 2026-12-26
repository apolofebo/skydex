"""Finite-time phase diagnostics for reproducible orbit ensembles."""
import numpy as np,pandas as pd,sys
import test_orbits as dyn
from pathlib import Path
def ensemble(mode):
 import json
 z=json.load(open('states.json'))
 rng=np.random.default_rng(4221631)
 noise=rng.standard_normal((64,6))
 if mode=='catalog':
  return np.array(z['seed'])+noise@np.loadtxt('state_derivatives.csv',delimiter=',')
 x=pd.read_csv(mode+'.csv').to_numpy()
 return x[0]+noise@x[1:]
def test(mode,dt,years):
 st=ensemble(mode)
 times,a,phi=dyn.integrate(dyn.ecliptic(st),np.full(len(st),16),dt,years,200)
 rows=[]
 for j,c in enumerate(phi.T):
  span=np.maximum.accumulate(c)-np.minimum.accumulate(c)
  ix=np.flatnonzero(span>=360)
  rows.append([j,a[0,j],np.ptp(a[:,j]),np.ptp(c),times[ix[0]] if len(ix) else 0,np.max(abs(np.diff(c))),np.ptp(c[:5001])])
 out=pd.DataFrame(rows,columns='draw a0 range_a span first360 maxjump span1M'.split())
 print(mode,dt,years,len(out),sum(out.span<360),out.a0.std(),out.maxjump.max())
 out.to_csv(f'{mode}_{dt}_{years}.csv',index=False,float_format='%.8f')
if __name__=='__main__':test(sys.argv[1],float(sys.argv[2]),int(sys.argv[3]))
