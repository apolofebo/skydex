"""Average velocity of the pair by phase of the 589-day orbit: each visit minus the motion of the star it measured."""
import numpy as np,json
from vel import *
x=np.array(json.load(open('vel.json'))['away from the eclipses']['free'][1]);r1,r2=y+x[1]*S,y-x[2]*S;b=x[0]+x[3]*out(tj);l=np.where(abs(r1-b)<abs(r2-b),r1,r2)-x[0];m=abs(S)>.35;p=((tj-T3)/P3)%1;k=m&(abs(l)<45);q=np.linspace(0,1,41)
print(m.sum(),k.sum(),'left out',l[m&~k].round());json.dump(dict(points=[[round(float(a),3),round(float(c),1)] for a,c in zip(p[k],l[k])],line=[[round(float(a),3),round(float(c),2)] for a,c in zip(q,K3*out(T3+q*P3))]),open('plot.json','w'))
b_=np.array(json.load(open('ctrl.json'))['boot']);
r=np.random.default_rng(1)
for K1,K2 in((75.9,114.1),):
    a,c=r.normal(K1,4.2,9999),r.normal(K2,6.2,9999);f=1.036149e-7*P*(a+c)**2/np.sin(np.radians(82.5))**3;print('masses',np.mean(f*c),np.std(f*c),np.mean(f*a),np.std(f*a))
