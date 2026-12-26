import pandas as pd,numpy as np,json
def tup(x):
    if not isinstance(x,str):return np.array([])
    return np.array([np.nan if y.strip() in('','null','NaN','nan','--') else float(y) for y in x.strip('()[]').split(',')])
def gaia_t(t):
    # Gaia barycentric time (TCB, days since JD 2455197.5) to barycentric MJD on the UTC scale
    t=np.asarray(t,float)+55197.0;tcb_tdb=1.550520e-8*(t-43144.0);utc=(np.where(t>=57754,69.184,np.where(t>=57204,68.184,67.184)))/86400
    return t-tcb_tdb-utc
def read(s,d='ccd'):
    q=pd.read_csv(f'{d}/{s}.csv',comment='#');R=[]
    for r in q.itertuples():
        t=tup(r.af_obs_time);f=tup(r.af_flux);e=tup(r.af_flux_error)
        for i in range(min(len(t),len(f))):R.append((r.transit_id,i+1,t[i],f[i],e[i] if i<len(e) else np.nan,r.transit_proc_flags))
        R.append((r.transit_id,0,r.sm_obs_time,r.sm_flux,r.sm_flux_error,r.transit_proc_flags))
    d=pd.DataFrame(R,columns='tr ccd t f e fl'.split());d=d[np.isfinite(d.t)&np.isfinite(d.f)].copy();d['mjd']=gaia_t(d.t.values)
    m=d.groupby('ccd').f.median();d['r']=d.f/d.ccd.map(m);d['re']=d.e/d.ccd.map(m);return d
