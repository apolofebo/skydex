"""Check the colour images against an orbit fitted without either July colour date."""
import numpy as np
import pandas as pd
from fit import ROOT,PSF,calc,FOCI,joint,K,matrix
from inject import joined
from dynamics import Orbit,geometry,AU,MAS,VIEWS,DIST

def run():
    tab=joined()
    data=np.loadtxt(ROOT/'detector.csv',delimiter=',').reshape(-1,17,17)[:,K]
    v=pd.read_csv(ROOT/'visits.csv')
    six=v[v.broad & ~v.visit.isin(['ifoo05','idsj04'])]
    m=Orbit(six)
    sol=m.solve(m.scan(top=60))
    w=sol.iloc[0,3:8].to_numpy(dtype=float)
    print('six only',w,flush=True)
    rows=[]
    for r in tab[~tab.filt.eq('F350LP') | tab.visit.isin(['idsj04','idsj51','ifoo05'])].itertuples():
        i=VIEWS.visit.tolist().index(r.visit)
        p,_=geometry(w,[i],np.r_[r.mjd])
        en=p[0,:2]*MAS/(AU*DIST[i])
        z=data[r.Index]
        single=joint(r,z,r.focus1)
        psf=PSF[r.template,r.focus1]
        base=calc(single.x,psf)
        sigma=np.sqrt(16+r.sky+np.maximum(z,0))
        for deg in np.arange(0,360,5):
            c,s=np.cos(np.deg2rad(deg)),np.sin(np.deg2rad(deg))
            pos=np.array([[c,-s],[s,c]])@en
            dv=np.linalg.solve(matrix(r),pos)
            # Count change in a robust loss for a fixed 6% companion.
            # Single-source fit and focus are frozen for every angle.
            pred=calc(np.r_[single.x,dv,.06],psf)
            loss=4.5*np.log1p(((z-pred)/sigma/3)**2).sum()
            rows.append([r.id,r.visit,r.filt,w[0],*en,deg,single.cost-loss])
    return pd.DataFrame(rows,columns='id visit filt period_day pred_E pred_N deg improvement'.split())

def summary(df):
    groups=[]
    for name,g in df.groupby('id'):
        groups.append((name,g.set_index('deg').improvement))
    for name,g in df.groupby(['visit',df.filt=='F350LP']):
        groups.append((str(name),g.groupby('deg').improvement.mean()))
    for name,y in groups:
        c=y.loc[40:320]
        print(name,'central',round(y.loc[0],1),'best angle',y.idxmax(),
              'controls higher',int((c>=y.loc[0]).sum()),'of',len(c),'max',round(c.max(),1))

if __name__=='__main__':
    d=run()
    d.to_csv(ROOT/'angles.csv',index=False,float_format='%.8g')
    summary(d)
