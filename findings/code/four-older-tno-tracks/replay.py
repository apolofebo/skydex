"""Recompute from frozen geometry and the candidate pool. No network required."""
import os
from pathlib import Path
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
os.chdir(Path(__file__).resolve().parent)
import pandas as pd
import numpy as np
import controls,results,robustness,forecast,simulate

def compare(path,actual):
    expected=pd.read_csv(path+'.csv')
    pd.testing.assert_frame_equal(actual,expected,check_dtype=False,atol=3e-5,rtol=1e-4)

x=pd.read_csv('eligible.csv')
l=x.query('cl=="L1" and sep<6')
hit=l.groupby('fmg_name').day.nunique()
kept=l[l.fmg_name.isin(hit[hit>=2].index)]
q=results.q
assert len(l)==27 and len(hit)==22 and len(kept)==9
assert len(kept.fmg_name.unique())==4 and (q.source=='HSC').sum()==51
assert len(q)==82 and len(Path('selected.txt').read_text().splitlines())==31
for a in kept.itertuples():
    m=(q.name==a.fmg_name)&(np.floor(q.mjd)==a.day)&(q.label==a.tag.strip())&(q.source=='ITF')
    assert m.sum()==a.n
near=pd.read_csv('nearest.csv')
assert set(near.target)==set(q.name) and near.rms_arcsec.min()>717
for k,t in zip(['thresholds','displacements'],controls.run()):compare(k,t)
x,y,z=results.reduce()
for k,t in zip(['fit','withheld','catalog'],[x,y,z]):compare(k,t)
print(x[x.errors=='base'].round(4).to_string(index=False))
print('Withheld maxima (arcsec)',y.groupby('source').withheld.max().to_dict())
import nearby
compare("separations",nearby.check())
import prior
compare("season",prior.compare())
compare('stress',robustness.stress())
compare('predictions',forecast.predict())
compare('resampling',simulate.mc())
print('Replayed four arcs, withheld dates, displaced controls, forecast and paired refits.')
