"""Audit the dependence on offset radius, rejected pixels and overlapping positions."""
import numpy as np,pandas as pd
im=pd.read_csv("inputs.csv")
from scipy.ndimage import gaussian_filter
def report():
    rng=np.random.default_rng(8808912)
    a=rng.uniform(-np.pi,np.pi,16384)
    radius=np.sqrt(rng.uniform(5**2,58**2,len(a)))
    xy=np.c_[np.cos(a)*radius,np.sin(a)*radius]
    items=im.query('not record').k
    for k in items:
        v=gaussian_filter(np.loadtxt(k+'-ps1.csv',delimiter=','),1.6)
        print('Pan-STARRS DR1 score',k,round((v[30,30]-np.median(v))/(1.4826*np.median(abs(v-np.median(v)))),3))
    for ext in ['', '-holdout']:
        v=np.stack([pd.read_csv(k+ext+'.csv').score.values for k in items])
        z=v[:,1:]
        ok=np.all(np.isfinite(z),axis=0)
        tests=[('both above weaker target score',np.min(z,0)>=np.min(v[:,0])),
               ('both above their own target scores',np.all(z>=v[:,:1],axis=0)),
               ('mean at least as large',np.mean(z,0)>=np.mean(v[:,0]))]
        for label,test in tests:
            print(ext,label,'(hits, total) in 5-30 and 30-58 arcsec')
            print([(int(sum(ok&rad&test)),int(sum(ok&rad))) for rad in [radius<30,radius>=30]])
        print('Displaced controls above weaker score in both frames, east and north arcsec')
        print(xy[ok&tests[0][1]].round(1))
if __name__=='__main__':report()
