import requests, io, numpy as np, pandas as pd
from pathlib import Path

p = Path("work")


def horizons(times, center):
    q = dict(
        COMMAND="2013 FY27;",
        CENTER=center,
        EPHEM_TYPE="VECTORS",
        VEC_CORR="LT",
        REF_PLANE="FRAME",
        OUT_UNITS="AU-D",
        VEC_TABLE="1",
        CSV_FORMAT="YES",
        OBJ_DATA="NO",
        TIME_TYPE="UT",
        TLIST="\n".join(f"{2400000.5 + t:.8f}" for t in times),
    )
    r = requests.get(
        "https://ssd.jpl.nasa.gov/api/horizons.api",
        params={"format": "text", **{k: f"'{v}'" for k, v in q.items()}},
        timeout=48,
    )
    r.raise_for_status()
    seq = r.text.split("$$SOE")[-1].split("$$EOE")[0].strip()
    return np.loadtxt(io.StringIO(seq), delimiter=",", usecols=(2, 3, 4))


if __name__=='__main__':
 d=pd.read_csv('full.csv').query('target_name=="2013FY27" and instrument_name=="WFC3/UVIS"').copy()
 d['visit']=d.observation_id.str[:6]
 d['mjd']=.5*(d.start_time_mjd+d.end_time_mjd)
 q=d.groupby('visit').mjd.mean().sort_values()
 for center in ['500@-48','500@399']:
  try:
   a=horizons(q.values,center)
   pd.DataFrame(dict(visit=q.index,mjd=q.values,x=a[:,0],y=a[:,1],z=a[:,2])).to_csv('view'+center[-2:]+'.csv',index=False)
  except Exception as e:print(str(e)[:200])
