"""Optional rebuild of the catalog selection from the dated MPCORB.DAT.gz file."""
import gzip,sys
from pathlib import Path
import numpy as np,pandas as pd
from test_orbits import start,axis,HERE
rows=[]
with gzip.open(sys.argv[1],'rt',encoding='ascii',errors='replace') as fh:
    for l in fh:
        if l[20:25]!='K2669':
            continue
        try:
            M,w,O,i,e,n,a=map(float,l[26:103].split())
            opp=int(l[123:126].strip() or -1)
        except ValueError:
            continue
        if a>=78 and e<1 and opp>=2 and a*(1-e)>=24:
            rows.append([l[:7].strip(),M,w,O,i,e,a])
d=pd.DataFrame(rows,columns='packed M w Om inc e a'.split())
d['ab']=axis(start(d))
d['period']=(d.ab/30.07)**1.5
d=d[d.ab.between(83,420)&(np.abs(d.period-np.rint(d.period))<.22)].sort_values('period')
saved=pd.read_csv(HERE/'screen.csv')
assert list(saved.packed)==list(d.packed)
np.testing.assert_allclose(d.period,saved.period,atol=1e-7)
print(len(d),'matches')
