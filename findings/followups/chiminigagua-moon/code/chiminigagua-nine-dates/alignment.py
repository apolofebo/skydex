"""Timing of the possible 2025 alignment for each leading circular solution."""
from dynamics import ROOT,EVENT,geometry
from evaluate import table,vectors
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar

def run():
    m=table('frames').query("visit=='ifoo02'").mjd.to_numpy()
    rows=[]
    for i,w in enumerate(vectors(table('circular').iloc[:4])):
        for k,view in enumerate(['HST','Sun']):
            def dist(t):
                a=np.atleast_1d(t)
                p=geometry(w,np.repeat(7,len(a)),a)[k]
                return np.linalg.norm(p[:,:2],axis=1)
            q=minimize_scalar(lambda dt:dist(EVENT+dt)[0],bounds=(-.4,.4),method='bounded',
                              options={'xatol':1e-8})
            dt=pd.to_datetime(EVENT+q.x,unit='D',origin='1858-11-17',utc=True)
            rows.append([i,view,w[0],*dist(m),dt.strftime('%Y-%m-%dT%H:%MZ'),q.fun,q.x*24])
    return pd.DataFrame(rows,columns='branch viewpoint period exposure1 exposure2 exposure3 exposure4 exposure5 closest_utc closest_km hours_from_reference'.split())
if __name__=='__main__':
    d=run()
    d.to_csv(ROOT/'alignment.csv',index=False,float_format='%.10g')
    print(d.round(1).to_string(index=False))
