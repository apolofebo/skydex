import numpy as np, pandas as pd, ctypes as C,subprocess,tempfile
from pathlib import Path
def initialize():
 from start import t,gmu,eph,au
 z=pd.read_csv('GM.csv')
 g=z.GM.to_numpy()
 p=np.array([np.array(eph[0,k].compute_and_differentiate(t+2400000.5)).flatten()/au for k in [10,1,2,3,4,5,6,7,8]])
 p[4]=np.average(p[:5],axis=0,weights=g[:5]);g[4]=g[:5].sum();g[7]=gmu
 np.savetxt('planets.csv',np.c_[g[4:],p[4:]],delimiter=',',fmt='%.17g')
if not Path('planets.csv').exists():initialize()
pl=np.loadtxt('planets.csv',delimiter=',')
gm=np.ascontiguousarray(pl[:,0])
with tempfile.TemporaryDirectory() as tmp:
 f=Path(tmp)/'e.so'
 subprocess.run(['c++','-std=c++17','-shared','-fPIC','-O3','dyn.cpp','-o',str(f)],check=True)
 engine=C.CDLL(str(f)).sim
ptr=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
engine.argtypes=[C.c_int,ptr,ptr,C.c_double,C.c_int,C.c_int,ptr,C.c_double,C.c_double];engine.restype=None
def sim(init,duration=3652500,dt=2,cad=100,mass=0,qkm=0):
 assert mass==0 or len(init)==2
 n=len(init)
 x=np.vstack([pl[:,1:],init]); assert x.shape[1]==6 and cad%abs(dt)==0
 out=np.empty((int(duration//cad)+1,n,6))
 engine(n+5,x,gm,dt,int(duration/abs(dt)),int(cad/abs(dt)),out,gm[3]*mass/8.681e25,qkm/(149597870.7**2))
 return out
def norm(x):return np.linalg.norm(x,axis=-1)
def dot(x,y):return np.sum(x*y,axis=-1)
def unit(x):return x/norm(x)[...,None]
X,Y=pl[3,1:].reshape(2,3);pole=unit(np.cross(X,Y));ex=unit(np.cross([0,0,1],pole));rot=np.array([ex,np.cross(pole,ex),pole])
def elements(x):
 r=x[...,:3]@rot.T;v=x[...,3:]@rot.T
 h=unit(np.cross(r,v));node=unit(np.cross([0,0,1],h))
 a=1/(2/norm(r)-norm(v)**2/gm[3])
 ev=np.cross(v,np.cross(r,v))/gm[3]-unit(r);e=norm(ev)
 inc=np.arccos(h[...,2])
 E=np.arctan2(dot(r,v)/np.sqrt(a*gm[3]),1-norm(r)/a)
 M=E-e*np.sin(E)
 O=np.arctan2(node[...,1],node[...,0])
 w=np.arctan2(dot(np.cross(node,ev),h),dot(node,ev))
 return a*149.5978707,e,np.degrees(inc),np.degrees(np.unwrap(O-w-M,axis=0)),2*np.pi*np.sqrt(a**3/gm[3])
