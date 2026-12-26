from pathlib import Path
import os,sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here/'extend'))
from check import o,np,pd,q
os.chdir(here)
from geom import ang,sky,au,eph,sec,axes,norm
from scipy.interpolate import CubicSpline
from astropy.time import Time
joint=o.solve(q.site.eq('T09').to_numpy(),np.where(q.label.eq('DY92'),.1,.2))
step=5.
lo=-3400;hi=150
grid=61200+2400000.5+np.arange(lo*2,hi*2+1)*step/2
pp=np.stack([eph[0,k].compute(grid).T/au for k in [10,1,2,3,4,5,6,7,8]],axis=1).reshape(len(grid),27).copy()
def calculate(t,ob,state=joint):
 z=np.zeros_like(ob)
 o.eng(state,step,lo,hi,pp,o.z['gm'],len(t),np.ascontiguousarray(t-61200),np.ascontiguousarray(ob),z)
 return z
def geocenter(t,state=joint):
 d=t+2400000.5+.00080
 ob=(eph[0,3].compute(d)+eph[3,399].compute(d)).T/au
 return calculate(t+.00080,ob,state)
def obs(t,code,state=joint):
 t=np.asarray(t)
 v,ob,_,ok=sky(t,[code]*len(t))
 assert ok.all()
 return calculate(v,ob,state)
def cheb(state=joint):
 t=np.arange(44500.,61800.,.5)
 return CubicSpline(t,geocenter(t,state))
