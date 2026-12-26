"""Checks: other star masses, Gaia's orbit moved to wrong dates."""
import numpy as np,json,trip
from multiprocessing import Pool
def job(a):
    nm,ma,mb,dt,i1,n,sg=a;trip.MA,trip.MB,trip.T3=ma,mb,270.219+dt*588.928;m=.8
    for _ in range(100):m=trip.A3/trip.PLX*(ma+mb+m)**(2/3)/(trip.P3/365.25)**(2/3)
    trip.m3=m;r=trip.ev((i1,n,sg,1.));return nm,sg,i1,n,r[4],trip.chi(r[5:8]),(-1 if i1<90 else 1)*r[8],m
if __name__=='__main__':
    N=list(range(-180,180,12));L=[('lighter pair 1.6+1.05',1.6,1.05,0),('heavier pair 2.3+1.5',2.3,1.5,0)]+[(f'date moved by {d}',1.95,1.29,d) for d in(-.03,.03,.15,.3,.45,.6,.75,.85)]
    J=[(*l,97.6,n,sg) for l in L for n in N for sg in(1,-1)];O={}
    with Pool(10) as p:Q=p.map(job,J,chunksize=2)
    for l in L:
        for sg in(1,-1):
            q=[r for r in Q if r[0]==l[0] and r[1]==sg];c=min(r[5] for r in q);O[f'{l[0]} {sg}']=c;print(l[0],'direction',sg,'best chi2 %.1f'%c,'third star %.2f'%q[0][7],'fits with fading:',[(round(r[4]),round(r[6],2)) for r in q if r[5]<6 and .05<r[6]<.2],flush=True)
    json.dump(O,open('trip2.json','w'))
