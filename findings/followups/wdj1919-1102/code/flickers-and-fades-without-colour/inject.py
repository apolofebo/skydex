"""Would the period search have found a steady repeat? A sine wave with the same scatter, at 40 periods, in the same visits."""
import numpy as np,json,period as P
rng=np.random.default_rng(5);q=P.d[P.d.sid==P.W];t,s=q.t.values,q.s.values;hit=[];L=json.load(open('period.json'))['shuffled'][2]
for i in range(40):
    f=np.exp(rng.uniform(np.log(.1),np.log(15)));m=.033*2**.5*np.sin(2*np.pi*(t*f+rng.random()))+s*rng.normal(size=len(t));r=P.scan((t,m,s));hit.append((1/f,1/r[2],abs(r[2]-f)<.01,r[1]>L))
h=np.array(hit);print('period recovered',h[:,2].mean(),'above the 99% shuffle limit',h[:,3].mean());O=json.load(open('period.json'));O['injected_found']=float(h[:,2].mean());O['injected_significant']=float(h[:,3].mean());json.dump(O,open('period.json','w'),indent=1)
