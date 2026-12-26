"""After inspection: relative velocities vs the chord across the two dates."""
import numpy as np,pandas as pd
def pairs():
 a,b=[pd.read_csv(f'step{k}.csv') for k in [2,3]]
 p=a.merge(b,how='cross',suffixes=('2','3'))
 t=pd.read_csv('times.csv').set_index('visit').mjd
 dt=(t[3]-t[2])*24
 dx=p.x3-p.x2-(p.vx2+p.vx3)*dt/2
 dy=p.y3-p.y2-(p.vy2+p.vy3)*dt/2
 h=np.hypot(dx,dy)/dt
 p['chord']=h
 p['diff1']=abs(p.m12-p.m13);p['diff2']=abs(p.m22-p.m23)
 p['sig']=np.hypot(p.rms2/p.duration2,p.rms3/p.duration3)
 return p['n2 n3 N2 N3 chord diff1 diff2 sig'.split()].sort_values('chord')
if __name__=='__main__':
 t=pairs();t.to_csv('pairs.csv',index=False);print(t.head(8))
