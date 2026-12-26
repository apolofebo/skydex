import numpy as np,pandas as pd
from astropy.coordinates import get_body_barycentric_posvel
from astropy.time import Time
times=Time(['2026-10-24T10:54:30','2026-11-12T01:10:00','2026-12-08T03:01:00'])
rad=np.deg2rad
A=rad(150.2);D=rad(2.4)
axes=np.array([[-np.sin(A),np.cos(A),0],[-np.cos(A)*np.sin(D),-np.sin(A)*np.sin(D),np.cos(D)],[np.cos(A)*np.cos(D),np.sin(A)*np.cos(D),np.sin(D)]])
p,v=get_body_barycentric_posvel('earth',times)
x=p.xyz.to_value('au').T@axes.T*1.01
w=v.xyz.to_value('au/day').T@axes.T*1.01
if __name__=="__main__":
 for d in (15,25,40,55,70,100,200,400):
  print(d,'arcsec/h',np.round(-w[:,:2]*206265/24/d,3).tolist(),'radius',np.round(.0245*206265/24/d**1.5,2),'arcsec',np.round(-(x-x[0])[:,:2]*206265/d,0).tolist())
