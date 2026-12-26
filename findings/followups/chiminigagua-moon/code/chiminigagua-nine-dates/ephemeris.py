"""Fetch geocentric light-time corrected positions for follow-up planning."""
import requests
import io
import pandas as pd
import numpy as np
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def vectors(target):
    params=dict(COMMAND=target,CENTER='500@399',EPHEM_TYPE='VECTORS',
        VEC_CORR='LT',REF_PLANE='FRAME',OUT_UNITS='AU-D',VEC_TABLE='1',CSV_FORMAT='YES',
        OBJ_DATA='NO',TIME_TYPE='UT',START_TIME='2027-01-01',STOP_TIME='2027-10-01',STEP_SIZE='6 h')
    q={a:f"'{b}'" for a,b in params.items()}
    r=requests.get('https://ssd.jpl.nasa.gov/api/horizons.api',params={'format':'text',**q},timeout=90)
    r.raise_for_status()
    assert '$$SOE' in r.text,r.text[:200]
    block=r.text.split('$$SOE')[1].split('$$EOE')[0].strip()
    return np.loadtxt(io.StringIO(block),delimiter=',',usecols=(0,2,3,4))

if __name__=='__main__':
    obj=vectors('2013 FY27;')
    sun=vectors('10')
    np.testing.assert_allclose(obj[:,0],sun[:,0])
    out=np.c_[obj[:,0]-2400000.5,obj[:,1:],sun[:,1:]]
    pd.DataFrame(out,columns='mjd x y z sunx suny sunz'.split()).to_csv(ROOT/'ephemeris.csv',index=False,float_format='%.13g')
    print(len(out))
