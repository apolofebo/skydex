"""Aggregate both signed runs. Each bin preserves extrema at the saved cadence."""
from pathlib import Path
import numpy as np
import pandas as pd
import sys
here=Path(__file__).resolve().parent
root=Path(sys.argv[1])
for kind,dt,span in [('nominal',.5,5000000),('grid',.5,2000000),('nominal',.25,2000000)]:
    files=[root/f'{kind}_{sign*dt}_{span}.csv' for sign in [-1,1]]
    if not all(f.is_file() for f in files):
        print('Missing pair',files)
        continue
    table=pd.concat([pd.read_csv(f) for f in files])
    table.to_csv(here/f'{kind}_{dt}.csv',index=False,float_format='%.8f')
    if kind=='grid' or dt==.25:
        continue
    parts=[]
    for f in files:
        with np.load(f.with_suffix('.npz')) as data:
            time=data['times'].astype(int)
            sel=[list(data['labels']).index('2003 SS422 '+s) for s in ['MPC','JPL']]
            parts.append(pd.DataFrame(dict(yr=time,MPC=data['phi'][:,sel[0]]%360,JPL=data['phi'][:,sel[1]]%360)))
    series=pd.concat(parts).sort_values('yr').drop_duplicates('yr')
    assert len(series)==100001
    for k in ['MPC','JPL']:
        q=series[k].to_numpy()
        assert np.max(abs(np.diff(q)))<4
        print(k,min(q),max(q),np.ptp(q),np.sum((q[1:]>180)&(q[:-1]<=180)))
    agg=series.groupby(series.yr//2000)[['MPC','JPL']].agg(['min','max','first'])
    agg.columns=['_'.join(c) for c in agg.columns]
    agg.index=agg.index*2000
    agg.to_csv(here/'angle.csv',float_format='%.4f')
