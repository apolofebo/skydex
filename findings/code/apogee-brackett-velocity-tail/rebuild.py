"""Recover public APOGEE visits and independently rebuild the measurements."""
import sys,hashlib,time,io
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd,numpy as np,requests
from astropy.io import fits
from lines import run,N,X
from emission import summary
from stress import sensitivity
HERE=Path(__file__).resolve().parent
cache=Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'cache'
cache.mkdir(parents=True,exist_ok=True)
def check_inputs(d):
    # Verify first and last visit choices, target identity, barycentric correction and velocity.
    first=d.iloc[0]
    key=cache/(first.APOGEE+'.head')
    if not key.exists():
        with requests.get(first.star_url,headers={'Range':'bytes=0-115199'},stream=True,timeout=80) as r:
            r.raise_for_status()
            h=fits.Header.fromfile(io.BytesIO(r.raw.read(115200,decode_content=True)))
            key.write_text(h.tostring())
    h=fits.Header.fromstring(key.read_text())
    assert abs(h['VHELIO']-first.HRV)<.1
    i=str(h['NVISITS'])
    assert (len(d)==2)==(h['SFILE1'].split('-')[3]!=h['SFILE'+i].split('-')[3])
    for x,k in zip(d.itertuples(),['1',i]):
        assert h['SFILE'+k]==x.visit and abs(h['BC'+k]-x.bc)<.001 and abs(h['VHELIO'+k]-x.v1)<.001
        f=cache/x.visit
        if not f.exists():
            res=requests.get(x.visit_url,timeout=80);res.raise_for_status()
            assert hashlib.sha256(res.content).hexdigest()==x.sha256
            f.write_bytes(res.content)
        assert hashlib.sha256(f.read_bytes()).hexdigest()==x.sha256
        assert fits.getheader(f)['OBJID']==x.APOGEE
def verify(d):
    for n in range(3):
        try:return check_inputs(d)
        except Exception:
            if n==2:raise
            time.sleep(2)
def rebuild(d):
    raw=d[['APOGEE','visit','bc']]
    t,P,Y=run(raw,cache)
    vel,v,n,H=summary(P)
    t['peak']=v;t['countE']=n
    for j,k in enumerate(N):
        t['e'+str(k)]=vel[:,j];t['h'+str(k)]=H[:,j]
    for c in t.columns[3:]:
        assert np.allclose(t[c],d[c],atol=2.e-6,equal_nan=True),c
    if 'group' in d:
        j=d.group=='test'
        with np.errstate(invalid='ignore'):
            L=np.ma.median(np.ma.masked_invalid(P[j,:,::4]),axis=1).filled(np.nan)
        assert np.allclose(L,pd.read_csv(HERE/'profiles.csv').values,atol=.0001,equal_nan=True)
        stress=sensitivity(Y[j],d[j])
        pd.testing.assert_frame_equal(stress,pd.read_csv(HERE/'stress.csv'),check_dtype=False)
    print('Verified spectral measurements',len(t))
if __name__=='__main__':
    d,t=[pd.read_csv(HERE/(k+'.csv')) for k in ('first','last')]
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(verify,[s for _,s in pd.concat([d,t]).groupby('APOGEE')]))
    for table in [d,t]:rebuild(table)
