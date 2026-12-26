"""Gaia passes during transit: depth in G, BP and RP, for the star, the 4.1-arcsec neighbour and all other stars nearby."""
import pandas as pd,numpy as np,json
d=pd.read_csv('gaia_epoch.csv',dtype={'sid':str});W='5622490972222910080';N='5622490976517924352'
P,T=6.32655,1519.4700
import os
if os.path.exists('fit.json'):P,T=json.load(open('fit.json'))['best'][:2]
def ph(t):x=t+2455197.5-2457000-T;return (x+P/2)%P-P/2
print('period error drift over baseline: Gaia centre',(d.g_obs_time.median()+2455197.5-2457000-T)/P,'cycles before TESS')
O={}
def dep(q,b,shift=0,half=.085):
    t=q[f'{b}_obs_time'].values;f=q[f'{b}_flux'].values;e=q[f'{b}_flux_error'].values;k=np.isfinite(f)&np.isfinite(e)&np.isfinite(t);t,f,e=t[k],f[k],e[k]
    p=ph(t-shift);md=np.median(f[abs(p)>.15]);f,e=f/md,e/md;out=abs(p)>.13;sc=1.4826*np.median(abs(f[out]-1));k=(abs(f-1)<max(6*sc,.03));f,e,p,out=f[k],e[k],p[k],out[k];s=max(f[out].std(),1e-5);i=abs(p)<half
    return 1e3*(f[out].mean()-f[i].mean()) if i.any() else np.nan,1e3*s/np.sqrt(max(i.sum(),1)),int(i.sum()),1e3*s
q=d[d.sid==W]
for b in('g','bp','rp'):
    c=np.array([dep(q,b,s)[0] for s in np.linspace(.35,P-.35,150)]);r=dep(q,b);O[b]=dict(depth=r[0],err=r[1],n=r[2],scatter=r[3],control_sd=float(np.nanstd(c)));print(b,'depth %.1f +- %.1f ppt from %d passes, scatter %.1f'%r,'controls sd %.1f'%np.nanstd(c))
p=ph(q.g_obs_time.values);i=np.argsort(p);md=q.g_flux[abs(p)>.15].median();print([(round(float(p[j]*24),1),round(float(1e3*(q.g_flux.values[j]/md-1)),1)) for j in i if abs(p[j])<.2])
for s in d.sid.unique():
    if s!=W:
        x=d[d.sid==s];r=dep(x,'g');O.setdefault('others',{})[s]=r
        if s==N:print('neighbour',r,'needed %.0f ppt'%(1000*11.5/1000*10**(.4*(17.419-12.496))));
v=np.array([r[0]/max(r[1],.3) for r in O['others'].values()]);print('others depth/error sd',np.nanstd(v),'max',np.nanmax(v),len(v))
json.dump(O,open('gcol.json','w'),indent=1,default=float)
