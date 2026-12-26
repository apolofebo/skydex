"""Plot data: velocities of the giant folded on 74.66 days, the best orbit, and the same for 149.3 days as numbers."""
import json,numpy as np
from orb import rv,t,v1
a=json.load(open('final.json'))['orbit'];c=2207.926;ph=((t-c)/74.68+.5)%1-.5
# fold with the velocity period, phase 0 = eclipse of 2020
ph=((t-c)/a[0]+.5)%1-.5;g=np.linspace(-.5,.5,121);m=rv(c+g*a[0],*a[:5])+a[5]
n=np.round((t-c)/a[0]-ph).astype(int)%4
json.dump(dict(data=[[[round(float(x),4),round(float(y),2)] for x,y in zip(ph[n==k],v1[n==k])] for k in range(4)],model=[[round(float(x),4),round(float(y),2)] for x,y in zip(g,m)]),open('plot.json','w'))
print(np.bincount(n))
for k in range(4):
    r=(v1-rv(t,*a[:5])-a[5])[n==k];print(k,len(r),'mean %.2f'%r.mean(),'rms %.2f'%r.std(),'phases',np.sort(ph[n==k]).round(2).tolist())
