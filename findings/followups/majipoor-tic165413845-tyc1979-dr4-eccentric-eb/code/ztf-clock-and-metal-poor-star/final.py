"""Outside check with LAMOST velocities, eclipse duration, second-eclipse window, future dates, plotted curve."""
import numpy as np,pandas as pd,json,sys
from joint import rv,sec_phase,lc,X,Y,T0
from astropy.time import Time
C=pd.read_csv('chain.csv');O={};a=C.values;rng=np.random.default_rng(6);a=a[rng.permutation(len(a))[:3000]]
L=pd.read_csv('lamost.csv');res=[]
for _,r in L.iterrows():     # observation hour not in the table: night in China, MJD + 0.5 to 0.95
    p=np.array([rv(np.array([r.mjd+2400000.5+u-T0]),c[1],c[0],*c[2:6])[0] for c,u in zip(a,rng.uniform(.5,.95,len(a)))]);res.append((r.date,r.velocity,p.mean(),p.std()));print(res[-1])
o=np.array([[x[1],x[2],x[3]] for x in res]);diff=o[:,0]-o[:,1];off=diff.mean();O['lamost']=dict(rows=res,offset=off,residuals=(diff-off).tolist());print('offset',off,'residuals',diff-off,'velocity differences seen',np.ptp(o[:,0]),'predicted',np.ptp(o[:,1]))
# duration
b=json.load(open('joint.json'))['joint']['best'];x=np.linspace(-.1,.1,20001);k=b[6];from joint import pr;lc(b,x[:5]);
def z(c):
    P,h,kk,r,bb,aR=c[1],c[4],c[5],c[6],c[7],c[11];e=np.hypot(h,kk);f=np.sqrt(1-e*e)/(1+kk);si=1-(bb/aR*(1+kk)/(1-e*e))**2
    return [24*P/np.pi*np.arcsin(np.sqrt((1+s*r)**2-bb**2)/aR/np.sqrt(si))*f for s in(1,-1)]
d=np.array([z(c) for c in a]);O['T14_h'],O['T23_h']=[(float(d[:,i].mean()),float(d[:,i].std())) for i in(0,1)];print('T14,T23',O['T14_h'],O['T23_h'])
P=a[:,1];t0=T0+a[:,0];s=np.array([sec_phase(h,k) for h,k in a[:,4:6]]);w=np.percentile(t0-2457000+s*P,[2.5,16,50,84,97.5]);O['second_in_sector48_BTJD']=w.tolist();O['share_in_gap']=float(((t0-2457000+s*P>2621.63+.05)&(t0-2457000+s*P<2623.36)).mean());print('second eclipse',w,O['share_in_gap'])
O['next']=[]
for n in range(107,115):
    t=t0+n*P;u=t+s*P;f=lambda j:Time(j,format='jd').iso[:16];O['next'].append((n,f(t.mean()),1440*t.std(),f(u.mean()),24*u.std()))
for r in O['next']:print(r)
O['old_clock_error_2027_h']=24*.00071*110;O['new_clock_error_2027_h']=24*(t0+110*P).std()
rows=[('TESS',24*x,100*y) for i in(0,1) for x,y in zip(X[i]-b[0]-i*(b[1]-16.65418),Y[i]) if abs(x)<.12];g=np.arange(-2.8,2.81,.1);m=lc(b,g/24);rows+=[('model',x,100*y) for x,y in zip(g,m)];q=pd.read_csv('ztf_eclipse_points.csv');rows+=[('ZTF',x,100*y) for x,y in zip(q.hours,q.y)]
open('eclipse_points.csv','w').write('source,hours,flux_percent\n'+'\n'.join(f'{a},{b:.3f},{c:.3f}' for a,b,c in rows));O['min_model']=float(m.min());json.dump(O,open('final.json','w'),indent=1)
