"""Optional regeneration of trajectory coefficients from the preceding Skydex package."""
from pathlib import Path
import sys
import pandas as pd
here=Path(__file__).resolve().parent
prior=here.parent/'arawnisia-moving-blend'
sys.path.insert(0,str(prior))
from fit import evaluate
rows=[]
for fs in [.80,.85,.89,.92,.95]:
    r=evaluate(fs=fs)
    rows.append([fs,*r.v,r.d.p[0]])
pd.DataFrame(rows,columns='fs x y vx vy t0'.split()).to_csv(here/'paths.csv',index=False)
pd.read_csv(prior/'trajectories.csv').iloc[:,:4].to_csv(here/'draws.csv',index=False)
rows=[]
for fs in [.13,.5,.7,.89]:
    for branch in [0,1]:
        r=evaluate(fs=fs,ground=True,fixed=branch)
        rows.append([fs,branch,*r.v,r.d.p[0],r.d.p[1],r.speed,r.w.delta])
pd.DataFrame(rows,columns='fs branch x y vx vy t0 te speed gain'.split()).to_csv(here/'joint.csv',index=False)
