"""Sensitivity to an effective quadrupole of Uranus plus equatorial satellite rings."""
from ensemble import *
def check():
 rows=[]
 for dt in [1,-1]:
  for Q in [1.5e7,3e7]:
   s=sim(np.vstack([block(k)[0] for k in ['core','U1']]),duration=20000*365.25,dt=dt,qkm=Q)
   *_,l,p=elements(s)
   delta=l[-1]-l[0]
   P=20000*365.25*360/abs(delta)
   rows.append([dt,Q,*P,P[0]-P[1],delta[0]-delta[1]])
   print(rows[-1],flush=True)
 pd.DataFrame(rows,columns=['step_day','quadrupole_km2','core','U1','gap_d','drift_deg']).to_csv('quad.csv',index=False,float_format='%.13g')
if __name__=='__main__':check()
