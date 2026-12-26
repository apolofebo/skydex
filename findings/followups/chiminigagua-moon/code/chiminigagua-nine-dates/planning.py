"""Geocentric test dates for the two principal cycle-count families."""
import numpy as np
import pandas as pd
from evaluate import vectors,table
from dynamics import ROOT,AU,MAS,xyz,EPOCH,FR,frame,unit
from perturb import run,batch

def forecast():
    e=table('ephemeris')
    vec=e[['x','y','z']].values
    sun=e[['sunx','suny','sunz']].values
    theta=np.rad2deg(np.arccos(np.sum(unit(vec)*unit(sun),axis=1)))
    distance=np.linalg.norm(vec,axis=1)
    dt=e.mjd.values-EPOCH-distance*.00577551833
    mat=(frame(vec)[:,:2]@FR[0].T)*MAS/(AU*distance[:,None,None])
    circ=table('circular').iloc[:4]
    def offsets(w):
        return np.einsum('ijk,ik->ij',mat,xyz(w,dt))
    p=np.stack([offsets(w) for w in vectors(circ)])
    d=np.linalg.norm(p,axis=2)
    gap=np.min(np.stack([np.linalg.norm(p[i]-p[j],axis=1)
                          for i in (0,1) for j in (2,3)]),axis=0)
    t=pd.to_datetime(e.mjd.values,unit='D',origin='1858-11-17',utc=True)
    rows=[]
    choices=[]
    for month in range(1,10):
        available=(t.month==month)&(theta>85)&(d.min(0)>105)
        if not available.any():
            continue
        i=np.argmax(np.where(available,gap,-np.inf))
        choices.append(i)
    summary,params=run()
    for k,w in enumerate(vectors(circ)):
        cloud=batch(params[k],dt[choices])[0]
        proj=np.einsum('ijk,nik->nij',mat[choices],cloud)
        for j,i in enumerate(choices):
            scatter=np.linalg.norm(proj[:,j]-p[k,i],axis=1)
            rows.append([t[i].strftime('%Y-%m-%dT%H:%MZ'),k,w[0],theta[i],*p[k,i],d[k,i],
                         gap[i],*np.percentile(scatter,[50,84,95])])
    return pd.DataFrame(rows,columns='utc branch period_day elongation E N sep min_gap err50 err84 err95'.split())

def stress():
    # Sensitivity to varying the assumed model and observation time.
    e=table('ephemeris')
    t=pd.to_datetime(e.mjd.values,unit='D',origin='1858-11-17',utc=True)
    use=(t>='2027-02-06T12:00')&(t<='2027-02-07T12:00')
    v=e.loc[use,['x','y','z']].values
    d=np.linalg.norm(v,axis=1)
    dt=e.loc[use,'mjd'].values-EPOCH-.00577551833*d
    m=(frame(v)[:,:2]@FR[0].T)*MAS/(AU*d[:,None,None])
    rows=[]
    for label in ['circular','eccentric','variants']:
        q=table(label)
        if label=='variants':
            q=q[(q.seed<4)&(q.test!='original_six')]
        else:
            q=q.head(4)
        pos=[]
        for u in q.itertuples():
            w=np.r_[u.period_day,u.axis_km,u.angle,u.cos_i,u.phase,u.k,u.h]
            pos.append(np.einsum('ijk,ik->ij',m,xyz(w,dt)))
        dist=np.linalg.norm(np.stack(pos),axis=2)
        for mask,family in [(q.period_day>15,'long'),(q.period_day<15,'short')]:
            for time,z in zip(t[use],dist[mask].T):
                rows.append([label,family,time.strftime('%Y-%m-%dT%H:%MZ'),len(z),z.min(),z.max()])
    return pd.DataFrame(rows,columns='model family utc n min_sep_mas max_sep_mas'.split())

if __name__=='__main__':
    q=forecast()
    print(q.sort_values('utc').round(2).to_string(index=False))
    q.to_csv(ROOT/'windows.csv',index=False,float_format='%.10g')
    stress().to_csv(ROOT/'forecast_checks.csv',index=False,float_format='%.10g')
