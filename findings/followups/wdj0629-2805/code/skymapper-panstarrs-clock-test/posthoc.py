"""Post-hoc: Gaia's own ephemeris (not the joint one) carried back to Pan-STARRS; and comparison controls. Run after robust.py"""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from audit import *
import csv
L=[r for r in csv.DictReader(open('../../../../code/wdj0629-2805/lightcurves.csv')) if r['star']=='target' and r['filter']=='Gaia G'];t=np.array([float(r['year']) for r in L]);y=np.array([float(r['percent']) for r in L]);e=np.array([float(r['error']) for r in L])
def fit(p):
    a=np.stack([np.ones(len(t)),np.cos(2*np.pi*t/p),np.sin(2*np.pi*t/p)],1);c=np.linalg.lstsq(a/e[:,None],y/e,rcond=None)[0];return (((y-a@c)/e)**2).sum(),np.arctan2(c[2],c[1])/2/np.pi*p,np.hypot(c[1],c[2])
g=np.arange(1.70,1.95,.005);c=np.array([fit(p)[0] for p in g]);p=g[c.argmin()];red=c.min()/(len(t)-4);print('Gaia only: P %.3f, half-height %.2f, red chi2 %.2f'%(p,fit(p)[2],red))
Y,V,C=PS['g'];res=[]
for q in g[(c-c.min())/max(red,1)<4]:
    t0=fit(q)[1];h=half(Y,V,q,t0);cc=np.array([half(Y,x,q,t0) for x in C]);res.append((round(float(q),3),round(float(h),2),round(float(np.nanstd(cc)),2),int((cc>=h).sum()),round(float(fit(q)[0]-c.min()),1)))
for r in res:print('  P,half-height,control sd,controls as large (of 25),dchi2 Gaia:',r)
json.dump(dict(gaia_P=p,rows=res),open('posthoc.json','w'),indent=1,default=float)
rows=[]
for f,(a,b,cc) in [('PS1 g',PS['g']),('SM g',SM['g']),('SM v',SM['v']),('SM u',SM['u'])]:
    for i in range(len(a)):rows.append((f,round(a[i],3),round(-(b[i]-np.nanmean(b))/1.0857*100,2),round(float(np.nanstd(cc[:,i]-np.nanmean(cc,1)))/1.0857*100,2)))
open('visits.csv','w').write('series,year,percent,error\n'+'\n'.join(','.join(map(str,r)) for r in rows)+'\n');print(open('visits.csv').read())
