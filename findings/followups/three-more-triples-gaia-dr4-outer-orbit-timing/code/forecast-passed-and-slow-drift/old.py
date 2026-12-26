"""Check the slow bend with data not used to find it: Gaia epoch photometry (2014-2020) and ASAS-3 (2000-2009).
The eclipse shape, period, curve and bend come from ASAS-SN; only a time offset per block, a depth factor and a zero are fitted."""
import sys,json
from asn import *
from scipy.optimize import minimize
from score import SG
tic=int(sys.argv[1]);A,Q={101816646:(6.4,3.83),273241608:(5.7,-2.22)}[tic];k=Clock(tic)
U=lambda t:((t-2000)/1000)**2;g=k.g
def curve(t):return A*shp(t,g.outer_period_d,g.t_periastron_btjd,g.eccentricity,np.radians(g.arg_periastron_deg))
out={}
for nm,b in(('with bend',Q),('no bend',0.)):
    S=A/A*(curve(k.t)+b*U(k.t));r=min((minimize(lambda x:k.fit((x[0],1.),S=S)[0],[p],method='Nelder-Mead',options=dict(initial_simplex=[[p-1],[p+1]],xatol=.01,fatol=.05)) for p in(-10,-5,0,5,10)),key=lambda r:r.fun)
    P=k.P+r.x[0]*1e-6;q=k.fit((r.x[0],1.),S=S)[2];D=[]
    d=pd.read_csv(f'{tic}/gphot.csv');d=d[d.m.notna()];gt=d.t.values+2455197.5-2457000;gm=(d.m-d.m.median()).values;mid=np.median(gt)
    D+=[('Gaia',gt[i],gm[i],.004) for i in(gt<-600,(gt>=-600)&(gt<0),(gt>=0)&(gt<600),(gt>=600)&(gt<1300),gt>=1300)]
    try:
        x=[l.split() for l in open(f'{tic}/asas.txt') if l[0]!='#' and l.strip()];x=np.array([(float(a[0])-7000,float(a[2])) for a in x if a[11] in'AB' and float(a[2])<20]);x[:,1]-=np.median(x[:,1]);x=x[abs(x[:,1])<.8];c=np.linspace(x[:,0].min(),x[:,0].max()+1,4);D+=[('ASAS-3',x[(x[:,0]>=a)&(x[:,0]<b_)][:,0],x[(x[:,0]>=a)&(x[:,0]<b_)][:,1],.05) for a,b_ in zip(c[:-1],c[1:])]
    except FileNotFoundError:pass
    print(tic,nm,'P %.7f'%P)
    for s,t,m,e in D:
        if len(t)<12:continue
        def res(d,ret=0):
            a=2*np.pi*np.outer((t-(d+curve(t)+b*U(t))/1440)/P,np.arange(1,k.H+1));v=np.hstack([np.cos(a),np.sin(a)])@q;w=np.ones(len(t))
            for _ in range(8):
                X=np.c_[v,np.ones(len(t))];z=np.linalg.lstsq(X*w[:,None],m*w,rcond=None)[0];r=m-X@z;sc=max(1.4826*np.median(abs(r)),e);w=1/np.maximum(1,abs(r)/(2*sc))**.5
            return ((np.minimum(abs(r)/sc0,4))**2).sum() if ret==0 else (sc,z[0])
        G=np.arange(-150,150.1,1.);sc0=1;sc0=min(res(d,1)[0] for d in G[::3]);c=np.array([res(d) for d in G]);j=c.argmin();ok=c<c.min()+1*max(1,c.min()/len(t));print('   %s %.0f n=%d offset %.0f (68%%: %.0f to %.0f) min, depth %.2f, scatter %.3f, chi2 better than no eclipse by %.0f'%(s,t.mean(),len(t),G[j],G[ok].min(),G[ok].max(),res(G[j],1)[1],sc0,np.median(c)-c.min()),flush=True)
