"""Companion temperature, eccentricity from the eclipse times, expected tide."""
import numpy as np,pandas as pd,json
from scipy.optimize import brentq
e=json.load(open('eclipses.json'))['radius prior'];w=json.load(open('waves.json'));o={}
B=lambda l,T:1/l**5/(np.exp(1.4388e7/l/T)-1)
def ratio(T2,T1,lo,hi):
    l=np.linspace(lo,hi,200);return (B(l,T2)*l).sum()/(B(l,T1)*l).sum()     # photons, flat band
for T1 in(5900,6000,6150):
    for nm,lo,hi in(('J_T',600,1000),('J_K',430,890)):o[f'T2_{nm}_T1={T1}']=[brentq(lambda T:ratio(T,T1,lo,hi)-j,2500,6000) for j in(e[nm][1],e[nm][2],e[nm][3])]
t=pd.read_csv('timings.csv');a=t.cycle%1==0
for n,m in(('K2',t.source=='K2'),('TESS',t.source!='K2'),('all',t.source!='')):
    p,s=t[m&a].residual_minutes,t[m&~a].residual_minutes;d=s.mean()-p.mean();er=np.hypot(s.std()/len(s)**.5,p.std()/len(p)**.5);o['second_minus_half_min_'+n]=(d,er,np.pi/2*d/(3.236933*1440),np.pi/2*er/(3.236933*1440))
for R1 in(1.65,1.73,1.87):o[f'tide_ppm_R1={R1}']=1.27e6*(.72/1.23)*(R1/11.5)**3*np.sin(np.radians(79.4))**2
o['light_ratio_T']=e['J_T'][2]*e['k'][2]**2
print(json.dumps(o,indent=1));json.dump(o,open('extra.json','w'),indent=1)
