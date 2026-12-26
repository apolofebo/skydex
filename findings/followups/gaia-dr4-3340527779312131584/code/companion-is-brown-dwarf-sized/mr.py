"""Cool bodies by age in the BHAC15 models: size at each mass, and the size expected from heat balance."""
import re,numpy as np
A={};cur=None
for l in open('bhac15.dat'):
    m=re.search(r't \(Gyr\) =\s+([\d.]+)',l)
    if m:cur=float(m[1]);A[cur]=[]
    elif cur and l.strip() and not l.strip().startswith('!'):A[cur].append([float(x) for x in l.split()[:5]])
for a in(.5,1.,3.,5.,10.):x=np.array(A[a]);print(a,[(m,r) for m,r in zip(x[:,0],x[:,4]) if m<=.13])
