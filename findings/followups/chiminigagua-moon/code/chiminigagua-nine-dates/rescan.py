"""Repeat the complete period search from scratch on omitted-epoch datasets."""
from dynamics import ROOT,Orbit
from evaluate import table
import pandas as pd

def scan():
    v=table('visits').query('n20>=16')
    rows=[]
    for label in [*v.visit,'both_colours','original_six']:
        if label=='original_six':
            sample=v[v.broad & (v.visit!='ifoo05')]
        elif label=='both_colours':
            sample=v[v.broad]
        else:
            sample=v[v.visit!=label]
        m=Orbit(sample)
        sol=m.solve(m.scan(100)).head(6)
        sol['omitted']=label
        rows.append(sol)
        print(label,sol.period_day.iloc[0],sol.score.iloc[0],flush=True)
    return pd.concat(rows,ignore_index=True)

if __name__=='__main__':
    t=scan()
    t.to_csv(ROOT/'rescans.csv',index=False,float_format='%.11g')
