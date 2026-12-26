"""Newer sectors have no SPOC files: take the spacecraft time from TESScut and add my own light-travel correction (Earth's centre, good to about 1.2 s)."""
import sys,io,zipfile,requests,numpy as np
from astropy.io import fits
from cause import E,n,C
from qget import fetch
rng=np.random.default_rng(4)
for s in map(int,sys.argv[1].split(',')):
    L=[l.split(',') for l in open(f'lists/q{s}.csv') if l[:1].isdigit() and l.count(',')==2 and l.endswith('\n')];k=0
    for i in rng.choice(len(L),8,replace=False):
        if k==3:break
        tic,ra,de=int(L[i][0]),float(L[i][1]),float(L[i][2]);f=fetch(tic,s,'QLP')
        if not f:continue
        try:
            r=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',params=dict(ra=ra,dec=de,y=3,x=3,units='px',sector=s),timeout=250);z=zipfile.ZipFile(io.BytesIO(r.content));d=fits.open(io.BytesIO(z.read(z.namelist()[0])))[1].data
        except Exception as e:print(s,tic,repr(e)[:60],flush=True);continue
        g=np.isfinite(d['TIME'])&(d['TIME']>0);sc=(d['TIME']-d['TIMECORR'])[g];cut=d['TIME'][g];a=fits.getdata(f,1);q=a['TIME'][np.isfinite(a['TIME'])].astype(float);true=sc+E(sc)[0]@n(ra,de)/C/86400
        # the same exposures: both start and end together; match by order in time with the best constant offset below 15 min
        if len(q)==len(true):x=(q-true)*86400
        else:
            c=np.intersect1d(np.round((q-q[0])*432),np.round((true-true[0])*432));x=None
            dt=np.median(np.diff(true));lag=[(np.median(abs(((q-true[0]-o)/dt+.5)%1-.5)),o) for o in[0]];j=np.searchsorted(true,q).clip(1,len(true)-1);j-=(abs(q-true[j-1])<abs(q-true[j]));x=(q-true[j])*86400
        k+=1;print(s,tic,'n QLP %d TESScut %d'%(len(q),len(true)),'same length' if len(q)==len(true) else 'nearest exposure only','QLP error s: start %.1f middle %.1f end %.1f'%(x[5],np.median(x),x[-5]),'TESScut own %.1f'%np.median((cut-true)*86400),flush=True)
