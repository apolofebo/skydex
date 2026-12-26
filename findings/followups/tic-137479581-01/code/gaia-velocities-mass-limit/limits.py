"""Careful mass limits: a negative speed counts as zero, and the error is the scatter of the comparison stars. After vel.py."""
import pandas as pd,vel
d=pd.read_csv('vel_results.csv').merge(pd.read_csv('targets.csv')[['id','P','mass_flame']],on='id')
for z,n in((1.645,'95'),(2.326,'99')):d['limit_MJ_'+n]=[round(vel.m_of(max(k,0)+z*s,m,p)) for k,s,m,p in zip(d.K,d.control_scatter,d.mass_flame,d['P'])]
d[['id','visits','valid','K','sd','control_scatter','limit_MJ_95','limit_MJ_99']].to_csv('limits.csv',index=False);print(d[['id','K','control_scatter','limit_MJ_95','limit_MJ_99']].to_string())
