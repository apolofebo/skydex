"""Measure recovery errors by moving the fitted moon to other position angles."""
import numpy as np
import pandas as pd
from fit import ROOT, PSF, calc, joint, matrix, scan, peak, K, x, y

def take(g):
    return (g.ratio.between(.04,.085)&(g.improvement>=12.)&(g.separation>=60.))

def joined():
    frame=pd.read_csv(ROOT/'frames.csv')
    t=pd.read_csv(ROOT/'fits.csv')
    g=frame.merge(t,on=['id','visit','filt'],suffixes=['','_fit'],validate='one_to_one')
    assert frame.id.equals(g.id)
    g['keep']=take(g)
    return g

def run():
    tab=joined()
    data=np.loadtxt(ROOT/'detector.csv',delimiter=',').reshape(-1,17,17)[:,K]
    rng=np.random.default_rng(532037)
    rows=[]
    groups=tab[tab.keep]
    for (name,broad),part in groups.groupby(['visit',groups.filt=='F350LP']):
        print(name,'broad' if broad else 'colour',len(part),flush=True)
        # One angular radius per group and fixed injected moon-to-primary flux ratio.
        radius=part.separation.median()
        for angle in np.arange(0,360,15):
            a=np.deg2rad(angle)
            truth=radius*np.array([np.sin(a),np.cos(a)])
            shots=[]
            for r in part.itertuples():
                mat=matrix(r)
                w=np.r_[r.x,r.y,r.flux,r.bg,r.dx,r.dy,r.ratio]
                psf=PSF[r.template,r.focus2]
                primary=calc(w[:4],psf)
                clean=data[r.Index]+primary-calc(w,psf)
                alt=np.r_[w[:4],np.linalg.solve(mat,truth),.06]
                expected=np.maximum(0,calc(alt,psf)-primary)
                moved=clean+rng.poisson(expected)
                s=joint(r,moved,r.focus2)
                grid=scan(r,moved,s,r.focus2)
                shots.append([r,moved,s,grid])
            seed=peak(np.median([shot[-1] for shot in shots],axis=0))
            for r,moved,s,grid in shots:
                mat=matrix(r)
                m=joint(r,moved,r.focus2,seed,s.x)
                loss=s.cost-m.cost
                uv=mat@m.x[4:6]
                # Refit at injected position as a conditional precision diagnostic.
                q=joint(r,moved,r.focus2,truth,s.x)
                uv2=mat@q.x[4:6]
                rows.append([r.id,name,broad,angle,*truth,*seed,*uv,m.x[6],loss,
                             np.linalg.norm(uv-truth),*uv2,np.linalg.norm(uv2-truth)])
    return pd.DataFrame(rows,columns='id visit broad angle truth_E truth_N seed_E seed_N E N ratio improvement err_mas local_E local_N local_err'.split())

if __name__=='__main__':
    rows=run()
    rows.to_csv(ROOT/'injections.csv',index=False,float_format='%.8g')
