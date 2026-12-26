"""Clock from the TESS eclipse times alone, and the entry's clock against them."""
import re,numpy as np
T=np.array([(1.5,1770.1250,.0064),(2,1779.5747,.0035),(3,1798.9254,.0047),(3.5,1808.8453,.0070),(11.5,1963.6137,.0064),(12,1973.0614,.0049),(59.5,2892.3744,.0053),(60,2901.8158,.0029),(97,3617.7225,.0029)])
n,t,e=T.T;s=n%1>0;c=np.floor(n);A=np.stack([c,~s*1.,s*1.],1)
x,_,_,_=np.linalg.lstsq(A/e[:,None],t/e,rcond=None);C=np.linalg.inv((A/e[:,None]).T@(A/e[:,None]));r=t-A@x;print('P %.5f+-%.5f Tpri %.4f+-%.4f phase %.5f+-%.5f'%(x[0],C[0,0]**.5,x[1],C[1,1]**.5,(x[2]-x[1])/x[0],(C[2,2]+C[1,1]-2*C[1,2])**.5/x[0]),'chi2',((r/e)**2).sum().round(1),'resid min',(r*1440).round(1))
print('entry clock minus TESS, hours',((1740.92+c[~s]*19.34847-t[~s])*24).round(2))
