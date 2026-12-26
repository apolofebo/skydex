"""Does the light centre move toward the third star while the pair is in eclipse? Gaia positions and brightness, transit by transit."""
import numpy as np,pandas as pd,json,csv
from data import *
from orb import kep
R=json.load(open('recount_summary.json'));P,Tp,e0=R['p_out_d'],R['tp_j20175'],R['e_out']
rows=list(csv.DictReader(open('ast.csv')));d=transits();print(d.shape,d[0]);
if __name__=='__main__':
    g=pd.read_csv('gphot.csv');gt=g.t.values;gm=(g.m-g.m.median()).values
    tt=d[:,0]+936.875;tg=gt+2455197.5-2457000;j=np.array([np.argmin(abs(tg-x)) for x in tt]);dt=tg[j]-tt;print('time match max d',np.nanmax(abs(dt)),np.median(dt))
    dm=np.where(abs(dt)<.02,gm[j],np.nan)
    ph=lambda q:((q-1573.73361+0)/2.9294165)%1
    print('faint transits',[(round(a,1),round(float(ph(a)),3),round(b,3)) for a,b in zip(tt,dm) if b>.02])
    np.savez('pos.npz',tt=tt,dm=dm)
