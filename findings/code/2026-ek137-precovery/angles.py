"""Exploratory screening near Neptune's 8:3 resonance. No long-term classification."""
import os,sys
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
import rebound
from dynamics import *
q=pd.read_csv('rubin.csv'); u=pd.read_csv('complete.csv');u=u[u.used]
x,r,j=fit(pd.concat([q,u]),seeds()['2026EK137'],sig=.1)
_,v,w=np.linalg.svd(j,full_matrices=False);dev=w/v[:,None]
longrun=int(sys.argv[2])>2000000
a0=elements(x)['a']
grad=np.array([(elements(x+z)['a']-elements(x-z)['a'])/2 for z in dev])
delta=3*grad@dev/norm(grad)
def shifted(da):
 # Preserve state direction and radius, deliberately change energy
 ratio=np.sqrt(1+sum(gmarr)*(1/a0-1/(a0+da))/(x[3:]@x[3:]))
 return np.r_[x[:3],x[3:]*ratio]
pairs=[x,x+delta,x-delta,shifted(.45),shifted(-.45)]
if longrun:pairs=pairs[:3]
def sample(dt,years):
 sim=rebound.Simulation();sim.integrator='whfast';sim.G=1;sim.dt=dt*365.25
 def add(m,z):
  x,y,z,vx,vy,vz=z
  sim.add(m=m,x=x,y=y,z=z,vx=vx,vy=vy,vz=vz)
 add(sum(gmarr[:5]),np.average(seed.PLANETS[:5],weights=gmarr[:5],axis=0))
 for m,z in zip(gmarr[5:],seed.PLANETS[5:]):add(m,z)
 for v0 in pairs:add(0,v0)
 sim.N_active=5
 sim.move_to_com()
 table=[];T=500 if longrun else 200
 for y in np.arange(0,years+T,T):
  sim.integrate(np.sign(dt)*y*365.25,exact_finish_time=0)
  a=[]
  for k in range(4,5+len(pairs)):
   p=sim.particles[k]
   a.append(elements(np.r_[p.x,p.y,p.z,p.vx,p.vy,p.vz]))
  lon=lambda q:q['node']+q['peri']+q['M0']
  for i,h in enumerate(a[1:]):
   phi=8*lon(h)-3*lon(a[0])-5*(h['node']+h['peri'])
   table.append([np.sign(dt)*y,i,h['a'],h['q'],phi%360,(phi+2*h['peri'])%360,(phi+4*h['peri'])%360])
 d=pd.DataFrame(table,columns='year clone a q phi phi2 phi4'.split())
 out=[]
 for i,w in d.groupby('clone'):
  z=dict(version=rebound.__version__,step=dt,years=years,clone=i,a0=w.a.iloc[0],amin=w.a.min(),amax=w.a.max(),qmin=w.q.min(),qmax=w.q.max())
  for c in ['phi','phi2','phi4']:
   ang=np.rad2deg(np.unwrap(np.deg2rad(w[c].values)))
   z[c+'_min']=ang.min();z[c+'_max']=ang.max();z[c+'_span']=np.ptp(ang)
  out.append(z)
 f=pd.DataFrame(out)
 print(f.round(3).to_string(index=False))
 f.to_csv('ranges_'+('long_' if longrun else '')+str(dt)+'.csv',index=False)
 d[d['clone']==0].iloc[::5].to_csv('angles_'+('long_' if longrun else '')+str(dt)+'.csv',index=False,float_format='%.5f')
if __name__=='__main__':sample(float(sys.argv[1]),int(sys.argv[2]))
