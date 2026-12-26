"""AT 2022jai: the public ZTF light curve (IRSA, 3 arcsec cone, saved as ztf_raw.csv), quiet level and flare."""
import sys
import pandas as pd,numpy as np
d=pd.read_csv('ztf_raw.csv'); d=d[(d.catflags==0)]; print(d.groupby(['oid','filtercode','field']).agg(n=('mjd','size'),ra=('ra','median'),dec=('dec','median'),t0=('mjd','min'),t1=('mjd','max')).to_string())
d['F']=10**(-.4*(d.mag-23.9)); d['e']=d.F*d.magerr/1.0857
for (f,fld),g in d.groupby(['filtercode','field']):
    if len(g)<20: continue
    q=g[(g.mjd<59660)|(g.mjd>60200)]; b=np.average(q.F,weights=q.e**-2); eb=(q.e**-2).sum()**-.5
    n=q.assign(k=q.mjd.floordiv(1)).groupby('k').apply(lambda x:pd.Series(dict(F=np.average(x.F,weights=x.e**-2),e=(x.e**-2).sum()**-.5)))
    s=np.sqrt(((n.F-b)**2).sum()/(len(n)-1)); chi=(((n.F-b)/n.e)**2).sum()/(len(n)-1)
    print('\n',f,fld,'base %.2f+-%.2f uJy nights %d nightly rms %.2f red.chi2 %.2f'%(b,eb,len(n),s,chi))
    w=g[(g.mjd>59660)&(g.mjd<60200)]; m=w.assign(k=w.mjd.floordiv(1)).groupby('k').apply(lambda x:pd.Series(dict(n=len(x),F=np.average(x.F,weights=x.e**-2)-b,e=(x.e**-2).sum()**-.5,sharp=x.sharp.median(),chi=x.chi.median(),lim=x.limitmag.median())))
    m['sig']=m.F/np.hypot(m.e,0); print(m[(m.index<59760)].to_string(float_format=lambda x:'%.2f'%x)); 
    for lo,hi in ((59700,59725),(59840,59960),(59960,60080),(60200,60480),(60500,60800)):
        z=g[(g.mjd>=lo)&(g.mjd<hi)]
        if len(z): F=np.average(z.F,weights=z.e**-2)-b; e=(z.e**-2).sum()**-.5; print(lo,hi,'n',len(z),'excess %.2f +- %.2f'%(F,e))
