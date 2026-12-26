"""Future eclipses and the plot curve (minutes the second eclipse comes later, relative to the start)."""
import numpy as np,json
from joint import tmid,P,T0
from astropy.time import Time
x=np.array(json.load(open('joint_ap2.3.json'))['x']);x[11]=.0297;g=json.load(open('gaps.json'));Ps=P+x[10]
for n in(108,163,275):
    a,b=tmid(x,n,0)[0],tmid(x,n,1)[0];print(n,Time(a+2457000,format='jd').iso[:16],'gap %.4f'%(b-a))
