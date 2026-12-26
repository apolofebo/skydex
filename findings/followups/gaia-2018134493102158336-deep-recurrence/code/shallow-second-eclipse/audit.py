"""Gaia 2018134493102158336: is there a shallow second eclipse halfway between the deep ones? Period and time of minimum are the finding's.
Needs the ZTF light curves z_*.csv written by fetch.sh. Run: python3 audit.py"""
import numpy as np,json
from astropy.table import Table
P,T0=4.184552171141137,2457970.7469978496;rng=np.random.default_rng(7);out={}
POS=(292.298125,21.533614)
def sep(T):return np.hypot((T['ra']-POS[0])*np.cos(np.radians(POS[1])),T['dec']-POS[1])*3600
def load(b):
    F={'g':['590113400041417','591116300040208'],'r':['590213400121049','591216300099451'],'i':['i']}[b];o=[]
    for f in F:
        T=Table.read(f'z_{f}.csv',format='ascii.csv')
        for q in np.unique(T['oid']):
            k=(T['oid']==q)
            if k.sum()>=40 and np.median(sep(T[k]))<1:o.append((int(q),np.array(T['hjd'][k],float),np.array(T['mag'][k],float),np.array(T['magerr'][k],float)))
    return o
ph=lambda h,p=P,t=T0:((h-t)/p+.5)%1-.5
def flux(L,p=P,t=T0):
    """relative flux; level of each series from phases outside both windows"""
    H,F,E,Q=[],[],[],[]
    for q,h,m,e in L:
        x=ph(h,p,t);o=(abs(x)>.08)&(abs(x)<.42);f=10**(-.4*(m-np.median(m[o])));sd=1.4826*np.median(abs(f[o]-1));H.append(h);F.append(f);E.append(np.full(len(h),sd));Q.append(np.full(len(h),q))
    return map(np.concatenate,(H,F,E,Q))
def dip(x,f,e,c,w=.05,far=.13):
    """clipped mean flux inside +-w of phase c minus that at w+.01..far; returns depth in percent"""
    d=abs((x-c+.5)%1-.5);a,b=d<w,(d>w+.01)&(d<far)
    if a.sum()<8 or b.sum()<8:return np.nan,np.nan,0
    def mc(v,s):
        k=np.ones(len(v),bool)
        for _ in range(4):m=np.average(v[k],weights=s[k]**-2);k=abs(v-m)<4*s
        return m,(np.std(v[k])/k.sum()**.5)
    (ma,ea),(mb,eb)=mc(f[a],e[a]),mc(f[b],e[b]);return 100*(mb-ma),100*np.hypot(ea,eb),int(a.sum())
bins=[]
for b in 'gri':
    L=load(b)
    if not L:continue
    H,F,E,Q=flux(L);x=ph(H);r=dict(series=[(q,len(h)) for q,h,_,_ in L]);d,e,n=dip(x,F,E,.5)
    con=np.array([dip(x,F,E,c)[0] for c in np.concatenate([np.arange(.20,.341,.01),np.arange(.66,.801,.01)])]);r['secondary']=(d,e,n);r['control_mean']=np.nanmean(con);r['control_sd']=np.nanstd(con);r['control_max']=np.nanmax(con)
    r['each_series']=[(int(q),*dip(x[Q==q],F[Q==q],E[Q==q],.5)) for q in np.unique(Q)]
    # deep eclipse: loss at the bottom (|phase| < 0.008), odd and even cycles
    cyc=np.round((H-T0)/P).astype(int);bot=abs(x)<.008;r['primary_loss']=(100*(1-np.median(F[bot])),100*1.2533*np.std(F[bot])/bot.sum()**.5,int(bot.sum()))
    # one shape for all deep eclipses? running median of flux against |phase|, residuals by parity
    a=abs(x)<.055;u=abs(x[a]);o=np.argsort(u);xx,yy=u[o],F[a][o];sm=np.array([np.median(yy[max(0,i-7):i+8]) for i in range(len(yy))]);pc=np.polyfit(xx,sm,6);res=F[a]-np.polyval(pc,u);od=cyc[a]%2==1
    r['parity']=dict(odd_minus_even=100*(np.median(res[od])-np.median(res[~od])),err=100*1.2533*np.hypot(np.std(res[od])/od.sum()**.5,np.std(res[~od])/(~od).sum()**.5),n=(int(od.sum()),int((~od).sum())))
    # secondary in alternate cycles (would be phases 0.25 and 0.75 of the 8.37-day model)
    c2=np.floor((H-T0)/P).astype(int);r['secondary_parity']=[dip(x[c2%2==k],F[c2%2==k],E[c2%2==k],.5) for k in (0,1)]
    r['width_scan']=[(w,round(dip(x,F,E,.5,w)[0],2)) for w in (.03,.04,.05,.06)]
    best=[(c,dip(x,F,E,c)[0]) for c in np.arange(.40,.601,.005)];r['deepest_phase']=float(max(best,key=lambda z:z[1])[0]);out[b]=r;print(b,json.dumps(r,default=lambda z:round(float(z),3)),flush=True)
    y=x%1
    for c in np.arange(.0,1,.02):
        w=abs((y-c+.5)%1-.5)<.01
        if w.sum()>4:bins.append((b,c,100*np.median(F[w]),100*1.2533*np.std(F[w])/w.sum()**.5,w.sum()))
open('folded.csv','w').write('band,phase,flux_percent,err,n\n'+'\n'.join('%s,%.2f,%.2f,%.2f,%d'%z for z in bins)+'\n')
# two steady stars: total losses must not exceed 100%
for b in out:s=out[b]['primary_loss'][0]+out[b]['secondary'][0];out[b]['loss_sum']=s;print(b,'loss in deep + shallow eclipse %.1f%% (limit 100)'%s)
json.dump(out,open('results.json','w'),indent=1,default=float)
