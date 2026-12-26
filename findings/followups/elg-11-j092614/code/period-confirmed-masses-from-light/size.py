"""Size of the stars from their light: total colours and brightness + Gaia parallax, against the size that the eclipses give."""
import numpy as np,json
import stars_lib as L
from dust_extinction.parameter_averages import F99
from scipy.interpolate import interp1d
M=dict(zip(L.FL,[15.702,14.735,14.443,15.642,14.803,14.495,14.361,14.257,13.244,12.675,12.587,14.850,15.447,14.117]));m=np.array([M[f] for f in L.FL]);ab=np.array([L.AB[f] for f in L.FL]);PLX,EP=1.6614+.030,.022;EBV=.023;tr=F99(Rv=3.1).extinguish(L.x,Ebv=EBV);O={}
for me in('m05','p00','p02'):
    TT=np.array([4000,4250,4500,4750,5000,5250]);G=np.array([[-2.5*np.log10(np.sum(L.sp(T,me,'g45')*tr*L.Q[f]*L.W)/np.sum(L.Q[f]/L.W)/2.998e18) for f in L.FL] for T in TT])-48.6-ab;g=interp1d(TT,G,axis=0)
    t=np.arange(4000,5250,5.);r=m-g(t);off=r.mean(1);x=((r-off[:,None])**2).sum(1)/.04**2;i=x.argmin();w=np.exp(-.5*(x-x[i])/max(1,x[i]/12));T=(t*w).sum()/w.sum();sT=np.sqrt(((t-T)**2*w).sum()/w.sum());th=10**(-off/5);Rtot=th*1e3/PLX*4.4353e7;Re=Rtot/2**.5;R=(Re*w).sum()/w.sum();O[me]=dict(T=T,sT=sT,misfit=x[i],R_mean=R,err=np.hypot(R*EP/PLX,np.sqrt(((Re-R)**2*w).sum()/w.sum())),resid=dict(zip(L.FL,(r[i]-off[i]).round(3))));print(me,{k:v for k,v in O[me].items()})
json.dump(O,open('size.json','w'),indent=1,default=float)
