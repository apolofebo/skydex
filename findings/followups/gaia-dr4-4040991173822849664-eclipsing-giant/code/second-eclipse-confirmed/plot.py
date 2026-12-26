"""Plot data."""
import json
from joint import *
C=np.load('ch.npy');x=C[np.argmax([lp(c) for c in C[::20]])*20];P=x[0];to=tocc(*x[:4]);o={}
ph=lambda t:((t-to)/P+.3)%1-.3
def sel(t,m,th=1):
    p=ph(t);k=(abs(p)<.022)|(abs(p-.43)<.022)|(np.arange(len(t))%th==0);return [[round(float(a),4),round(float(b),3)] for a,b in zip(p[k],m[k])]
o['v']=sel(tn[bn=='V'],mn[bn=='V'],4);o['g']=sel(tn[bn=='g'],mn[bn=='g'],12);o['gaia']=sel(tg,mg,3)
A=pd.read_csv('asas_clean.csv');p=ph(A.mjd.values);k=(abs(p)<.012)|(abs(p-.43)<.012);o['asas3']=[[round(float(a),4),round(float(b),3)] for a,b in zip(p[k],A.dm.values[k])]
z=np.r_[-.3,np.arange(-.015,.015,.0008),np.arange(.413,.447,.0008),.7];o['m']=[[round(float(a),4),round(float(b),3)] for a,b in zip(z,mag(to+z*P,x,x[7]))]
json.dump(o,open('plot.json','w'));print({k:len(v) for k,v in o.items()})
