"""Time, depth and width of every single TESS eclipse."""
import numpy as np,pandas as pd
from scipy.optimize import least_squares
d=pd.read_csv('tess.csv');P=4.97319159;C=(.4442,.7466);O=[]
for (s,m,h),q in d.groupby(['sector','cycle','second']):
    c=(m+C[int(h)])*P;x=q.btjd.values-c;y=q.change.values;ex=1/48 if s<20 else 1/144;off=np.linspace(-.4,.4,5)*ex
    f=lambda p:p[0]+p[1]*x+p[2]*x*x-p[3]*np.mean([np.exp(-.5*((x+o-p[4])/p[5])**2) for o in off],0)-y
    r=least_squares(f,[0,0,0,.2,0,.05],x_scale=[.01,.01,.05,.05,.005,.01],loss='soft_l1',f_scale=.004);sd=np.std(f(r.x));e=np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac)))*sd;O.append((s,m,h,c+r.x[4],e[4],r.x[3],e[3],r.x[5],e[5],sd,len(x)))
O=pd.DataFrame(O,columns='sector cycle second btjd terr depth derr width werr noise n'.split());O.to_csv('events.csv',index=False)
O['omc_min']=(O.btjd-(O.cycle+np.where(O.second==0,*C))*P)*1440
print(O.round(4).to_string());print(O.groupby(['sector','second'])[['omc_min','depth','width']].agg(['mean','std']).round(4))
