"""Straight clock through the five dated eclipses and the next dates."""
import numpy as np
from astropy.time import Time
N=np.array([-144,-8,0,20,28]);T=np.array([-8545.70,1610.522,2207.9257,3701.6406,4299.0823]);s=np.array([.06,.024,.02,.02,.02]);c,cv=np.polyfit(N,T,1,w=1/s,cov='unscaled');print('clock %.4f+-%.4f, zero %.4f'%(c[0],cv[0,0]**.5,c[1]),'off (h)',((T-np.polyval(c,N))*24).round(2))
for n in range(29,36):
    a=[np.polyval(c,n),4299.0823+74.6803*(n-28),4299.0823+74.6858*(n-28)];print(n,np.round(a,2),Time(2457000+np.mean(a),format='jd').iso[:16])
print('chance of cycle numbers all multiples of 4: 1 in',4**4)
