"""A pair with nothing else: fixed period, fixed gap between main and second eclipse. How badly does it fit? Mirror times for single Gaia points are allowed."""
import numpy as np,json,itertools
T=json.load(open('times.json'))['times'];n={a:(b,max(c,.0008)) for a,b,c in T}
P=[(n['TESS S11 p'],0),(n['TESS S38 p'],34),(n['TESS S65 p'],67),(n['Gaia p'],None)]
def data(a26,a13):   # (time, error, epoch, second?)
    L={x[0]:x for x in T};g=[x for x in T if x[0]=='Gaia p'];return [(T[0][1],.0008,0,0),(T[1][1],.0008,34,0),(T[2][1],.0008,67,0),(g[0][1],.0035,-12,0),(a26,.0045,-71,0),(T[4][1],.0035,0,1),(T[3][1],.0011,66,1),(a13,.0035,-11,1)]
A26=(26.4630,26.5276);A13=(1369.9713,1369.8947)
if __name__=='__main__':
    for a,b in itertools.product(A26,A13):
        d=np.array(data(a,b));A=np.c_[1-d[:,3],d[:,3],d[:,2]];w=1/d[:,1];x=np.linalg.lstsq(A*w[:,None],d[:,0]*w,rcond=None)[0];r=(d[:,0]-A@x);print(a,b,'chi2 %.0f of 5'%((r*w)**2).sum(),'P %.5f'%x[2],'left over (min)',(r*1440).round(1))
        k=d[:,3]==0;x=np.linalg.lstsq(A[k][:,[0,2]]*w[k,None],d[k,0]*w[k],rcond=None)[0];r=d[k,0]-A[k][:,[0,2]]@x;print('    main eclipses only chi2 %.0f of 3'%((r*w[k])**2).sum(),(r*1440).round(1))
