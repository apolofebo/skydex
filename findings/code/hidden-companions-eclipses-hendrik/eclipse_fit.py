"""Mid-times and depths of single eclipses: one trapezoid plus a straight line per event.
usage: eclipse_fit.py eclipse_lightcurves.csv
Input: object,sector,epoch,btjd,flux (relative flux within 0.35 d of the predicted time).
Output: object, sector, epoch, year, mid-time (BTJD), error, O-C in minutes against EPH, depth, error."""
import csv,sys
import numpy as np
from scipy.optimize import least_squares
EPH={'TIC 30738202':(4349.71,73.3438,.10,.10),'TIC 73630660':(6.04806,13.31386,.125,.08)}  # T0 (BTJD), period, duration guess, window (d)
def trap(x,c,d,T): return -d*np.clip((T/2-abs(x-c))/(T/2*.6),0,1)
def fit(o,n,t,y):
    T0,P,T,win=EPH[o]; c=T0+n*P; x=t-c; ex=np.median(np.diff(t))
    f=lambda p:y-(p[3]+p[4]*x+np.mean([trap(x+u*ex,*p[:3]) for u in(-.4,-.2,0,.2,.4)],0))
    b=min((least_squares(f,[a,.02,T,1,0],bounds=([-win,0,.05,.8,-1],[win,.2,.2,1.2,1]),loss='soft_l1',f_scale=.004,x_scale=[.01,.01,.02,.01,.02]) for a in(-.04,0,.04)),key=lambda q:q.cost)
    r=f(b.x); s=1.4826*np.median(abs(r-np.median(r))); C=np.sqrt(np.diag(np.linalg.pinv(b.jac.T@b.jac)))*s
    return c+b.x[0],C[0],b.x[1],C[1]
if __name__=='__main__':
    G={}
    for r in csv.DictReader(open(sys.argv[1])): G.setdefault((r['object'],int(r['sector']),int(r['epoch'])),[]).append((float(r['btjd']),float(r['flux'])))
    print('object,sector,epoch,year,mid_btjd,err_d,o_minus_c_min,err_min,depth,err_depth')
    for (o,s,n),v in sorted(G.items()):
        t,y=np.array(sorted(v)).T; m,e,d,de=fit(o,n,t,y); T0,P=EPH[o][:2]
        print(f'{o},{s},{n},{2000+(m+2457000-2451545)/365.25:.3f},{m:.4f},{e:.4f},{1440*(m-T0-n*P):.1f},{1440*e:.1f},{d:.4f},{de:.4f}')
