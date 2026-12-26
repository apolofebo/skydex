"""Folded TESS light (all 200 and 600 s sectors, scaled) and the best model, for the figure."""
import json,numpy as np
from phys import *
b=np.array(json.load(open('phys_main.json'))['best']);l,O=lp(b,True,u=.25,alpha=1.3);sc={o[0]:o[3] for o in O};inc=np.degrees(np.arccos(b[2]));c=curve(b[0],b[1],inc,b[7],b[3],.25,1.3);W=0;Y=0;n=30;F=np.zeros(n);H=np.zeros(n)
for d in D[3:]:
    s=int(d['n'][1:]);m=at(d['ph']-b[10+S.index(s)],c,d['w']);e=d['e']/sc[d['n']];x,_=lin(m-m.mean(),d['f'],d['e']);y=(d['f']-x[0])/x[1]+m.mean();ph=(d['ph']-b[10+S.index(s)])%1;k=(ph*n).astype(int)%n;np.add.at(F,k,y/e**2);np.add.at(H,k,1/e**2)
nm=np.interp(.25,G,c);o=[[round((i+.5)/n,3),round(float(F[i]/H[i]/nm),4)] for i in range(n)];p=np.linspace(0,1,81);l=[[round(float(a),4),round(float(v/nm),4)] for a,v in zip(p,at(p,c,.06))];print(o,np.sqrt(1/H).mean()/nm);json.dump(dict(points=o,line=l,err=float(np.sqrt(1/H).mean()/nm)),open('plot.json','w'))
