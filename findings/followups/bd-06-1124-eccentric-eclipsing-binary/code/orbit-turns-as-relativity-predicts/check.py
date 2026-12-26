"""Check of the timing formula: find each eclipse directly as the smallest sky distance on a slowly turning orbit."""
import numpy as np,json
from scipy.optimize import minimize_scalar
from eb import *
from joint import tmid,P,T0,TR
x=np.array(json.load(open('joint_ap2.3.json'))['x']);e=np.hypot(x[3],x[4]);w0=np.arctan2(x[4],x[3]);i=np.arccos(x[2]);wd=x[11]*np.pi/180/365.25;Ps=P+x[10];Pa=Ps/(1-wd*Ps/2/np.pi)
w=lambda t:w0+wd*(t-TR);tp=T0+x[9]-Pa*Mof(conj(e,w(T0),i,0),e)/2/np.pi
for n in(-397,-284,0,52):
    for k in(0,1):
        t=tmid(x,n,k)[0];f=lambda s:sky(np.array([2*np.pi*(s-tp)/Pa]),e,w(s),i)[0]**2;r=minimize_scalar(f,bounds=(t-.05,t+.05),method='bounded',options=dict(xatol=1e-7));print(n,k,'%.5f'%t,'direct minus formula %.2f s'%((r.x-t)*86400))
