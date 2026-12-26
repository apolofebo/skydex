"""Quick offline check. See README for the full REBOUND experiment."""
from pathlib import Path
import pandas as pd
import numpy as np
root=Path(__file__).resolve().parent
def get(n):
    return pd.read_csv(root/n)
screen=get('screen.csv')
assert len(screen)==127
selected=screen[(screen.period>14)&(screen.angle_span_200kyr_deg<360)].copy()
selected['short']=selected.name.str.replace(r'^\(\d+\) ','',regex=True)
print('Screen passing beyond 14',selected.short.tolist())
assert len(selected)==5
t=get('nominal_0.5.csv')
t['object']=t.label.str.rsplit(' ',n=1).str[0]
t=t[t.object.isin(selected.short)]
assert len(t)==20 and max(t.max_sample_step)<180
persist=(t.groupby('object').span.max()<360)
assert list(persist[persist].index)==['2003 SS422']
print(t.pivot(index='label',columns='dt',values='span').round(2))
s=get('angle.csv')
assert len(s)==5001 and np.all(np.diff(s.yr)==2000)
for sol in ('MPC','JPL'):
    lo,hi=s[sol+'_min'].min(),s[sol+'_max'].max()
    vals=t[t.label=='2003 SS422 '+sol]
    assert np.allclose([lo,hi],[vals.min_deg.min(),vals.max_deg.max()],rtol=0,atol=.00006)
    assert np.all(s[sol+'_first'].between(s[sol+'_min'],s[sol+'_max']))
    assert lo>10 and hi<350
    print(sol,'range and span',lo,hi,round(hi-lo,3))
g=get('grid_0.5.csv')
assert len(g)==50 and max(g.max_sample_step)<180
within=g.groupby('label').span.max()<360
print('Both directions below one turn',list(within[within].index))
s=get('nominal_0.25.csv')
print(s[s.label.str.startswith('2003 SS422')][['label','dt','span','max_sample_step']])
assert s[s.label.str.startswith('2003 SS422')].span.max()<360
p=get('pointings.csv')
assert len(p)==44 and p.date.nunique()==22
print('Pointings and nights, no new astrometry',len(p),p.date.nunique())
