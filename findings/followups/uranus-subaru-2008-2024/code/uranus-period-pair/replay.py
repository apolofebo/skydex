"""Recompute periods, check the full control tables and integrate the first 274 yr anew."""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from ensemble import block,sim,elements,np,pd
for step in [.5,-.5,1,-1,2,-2]:
 d=pd.read_csv(f'run_{step:g}.csv')
 P=20000*365.25*360/abs(d.degrees)
 assert np.allclose(P,d.P_eff,atol=2e-8,rtol=0)
 if abs(step)==2:
  p=P.to_numpy().reshape(3,13)
  sig=np.linalg.norm((p[:,1:7]-p[:,7:])*.5,axis=1)
  c=np.hypot(sig[:2],sig[2])
  print('linear period-difference sensitivity in days, 10 and 12 positions',c)
  assert np.allclose(c,[.0347,.0117],atol=.0001)
  continue
 assert .106<P[0]-P[1]<.108
 print('step, effective periods, gap (hours), drift (deg)',step,*P,24*(P[0]-P[1]),d.degrees[0]-d.degrees[1])
 if abs(step)==.5:
  cov=pd.read_csv(f'run_{step:g}_series.csv')
  init=np.vstack([block(k)[0] for k in ['core','U1']])
  a,e,i,l,p=elements(sim(init,dt=step,duration=100000))
  assert np.allclose(p[0],d.P0,atol=1e-7,rtol=0)
  ph=l[::100,0]-l[::100,1]
  assert np.allclose(ph-ph[0],cov.core.values[:11]-cov.core.iloc[0],atol=1e-6,rtol=0)
  dr=cov.core-cov.core.iloc[0]
  lap=abs(cov.yr[abs(dr)>=360].iloc[0])
  assert 11800<lap<12000 and 600<abs(dr.iloc[-1])<610
  print('first full turn at saved cadence, years',lap,'mean semimajor axis gap (km)',1e6*(d.mean_a[0]-d.mean_a[1]))
h=pd.read_csv('heavy.csv')
m=pd.read_csv('mass.csv')
assert (abs(m.loc[m.hypothetical_kg_each<=1e16,'net_deg'])>500).all()
assert np.allclose(h.net_deg,[383.84,-52.16],atol=.1)
assert pd.read_csv('extra.csv').gap_d.between(.104,.106).all()
assert pd.read_csv('quad.csv').gap_d.between(.106,.107).all()
print('Verified orbital rates and controls for a proposed linkage only.')
