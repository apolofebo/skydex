"""ASAS against the eclipse model at made-up phases: is the match at the real phase special?"""
import numpy as np
from joint import *
C=np.load('ch_base.npy');c=C[len(C)//2].copy();fl=np.log(.95*np.exp(-(ma/SA)**2/2)+.05*np.exp(-(ma/SA)**2/50)/5).sum()
rng=np.random.default_rng(5);real=np.array([lasas(x)-fl for x in C[rng.integers(0,len(C),300)]]);print('real phase',np.percentile(real,[2.5,50,97.5]).round(2),'mean likelihood %.2f'%np.log(np.exp(real).mean()))
o=[]
for i in range(200):
    s=rng.uniform(15,248);y=[]
    for x in C[rng.integers(0,len(C),40)]:
        z=x.copy();z[1]+=s;y.append(lasas(z)-fl)
    o.append(np.log(np.exp(y).mean()))
o=np.array(o);print('moved phases',np.percentile(o,[2.5,16,50,84,97.5]).round(2),'as good:',(o>=np.log(np.exp(real).mean())).sum(),'of 200')
P,tc,e,w=c[:4]
for nm,m in(('transit',tc),('eclipse',tocc(P,tc,e,w))):
    q=(ta-m+P/2)%P-P/2;k=abs(q)<2.5;print(nm,[(round(a,2),round(b,3)) for a,b in zip(q[k],ma[k])])
