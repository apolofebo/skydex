"""Sensitivity of conjunction times to the injection-based perturbations."""
from dynamics import ROOT,DELAY,EPOCH,EVENT,ROT,SOLAR
from evaluate import table
from perturb import run
import numpy as np
import pandas as pd

def extrema(fit,rot):
    # Circular projected minima occur at the extrema of the line-of-sight coordinate.
    p,a,angle,c,l=fit.T
    b1=np.column_stack([np.cos(angle),np.sin(angle),np.zeros_like(p)])@rot[2]
    b2=np.column_stack([-np.sin(angle)*c,np.cos(angle)*c,np.sqrt(1.-c*c)])@rot[2]
    center_phase=np.arctan2(b2,b1)
    r=l+2*np.pi*(EVENT-EPOCH-DELAY[7])/p
    diff=np.mod(center_phase-r+np.pi/2,np.pi)-np.pi/2
    best=24*p*diff/(2*np.pi)
    b2sum=b1*b1+b2*b2
    minimum=a*np.sqrt(np.maximum(1.-b2sum,0.))
    half=24*p/(2*np.pi)*np.arcsin(np.sqrt(np.maximum(0.,((465./a)**2+b2sum-1.)/b2sum)))
    return best,minimum,half

def timing(params):
    frames=table('frames').query("visit=='ifoo02'").sort_values('mjd')
    start=(frames.mjd.iloc[0]-EVENT)*24-frames.sec.iloc[0]/7200
    stop=(frames.mjd.iloc[-1]-EVENT)*24+frames.sec.iloc[-1]/7200
    sol=table('circular')
    out=[]
    for j,z in enumerate(params):
        w=sol.iloc[j,3:8].to_numpy(dtype=float)
        for view,rot in [('HST',ROT[7]),('Sun',SOLAR[7])]:
            best,minimum,half=extrema(np.vstack([w,z]),rot)
            end=best+half
            overlap=(half>0.)&(end>start)&((best-half)<stop)
            out.append([j,view,best[0],*np.percentile(best[1:],[16,50,84]),minimum[0],
                        (minimum[1:]<465).mean(),end[0],overlap[1:].mean(),start,stop])
    return pd.DataFrame(out,columns='branch viewpoint best_hours p16_h p50_h p84_h minimum_km possible_arc nominal_end_h during_window start_h stop_h'.split())
if __name__=='__main__':
    _,params=run()
    out=timing(params)
    print(out.round(3).to_string(index=False))
    out.to_csv(ROOT/'clock.csv',index=False,float_format='%.10g')
