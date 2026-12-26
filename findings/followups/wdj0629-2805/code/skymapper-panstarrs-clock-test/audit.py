"""WDJ0629-2805: does the published 1.75-year clock predict SkyMapper DR4 (2014-2021) and Pan-STARRS DR2 (2010-2015)?
Every exposure is calibrated on stars in the same images, and the same fit is run on those stars. Run: python3 audit.py"""
import numpy as np,json
from astropy.table import Table
from astropy.time import Time
P,T0=1.748,2019.84   # one-clock fit of the finding (check_wave.py): period, time of maximum
yr=lambda t:2000+(np.asarray(t,float)-51544.5)/365.25
rng=np.random.default_rng(5);out={}
def calib(o,t,m,w,minfrac=.6):
    """o object, t visit time, m mag; returns times, comparison residual matrix, target residuals (mag, + = fainter)"""
    T=np.unique(t[o==w]);st=np.unique(o);A=np.full((len(st),len(T)),np.nan)
    for a,b,c in zip(o,t,m):
        j=np.argmin(abs(T-b))
        if abs(T[j]-b)<2e-4:A[np.searchsorted(st,a),j]=c
    tg=np.searchsorted(st,w);k=(np.isfinite(A).sum(1)>=max(2,minfrac*len(T)))&(np.arange(len(st))!=tg);C=A[k];z=np.zeros(len(T))
    for _ in range(40):z=np.nanmedian(C-np.nanmedian(C-z,1)[:,None],0)
    return T,C-z,A[tg]-z,st[k]
def visits(T,A,gap=.02):
    """mean of exposures within a week"""
    y=yr(T);g=np.concatenate([[0],np.cumsum(np.diff(y)>gap)]);return np.array([y[g==i].mean() for i in range(g[-1]+1)]),np.stack([np.nanmean(np.atleast_2d(A)[:,g==i],1) for i in range(g[-1]+1)],1)
def half(y,m,p=P,t0=T0):
    """half-height in percent of a wave with fixed clock, free level (positive = bright when predicted)"""
    k=np.isfinite(m);x=np.cos(2*np.pi*(y[k]-t0)/p)
    if k.sum()<2 or np.ptp(x)<.3:return np.nan
    x=x-x.mean();f=-(m[k]-m[k].mean())/1.0857*100;return (x*f).sum()/(x*x).sum()
def report(name,T,C,tg):
    y,vc=visits(T,C);_,vt=visits(T,tg);a=half(y,vt[0]);c=np.array([half(y,v) for v in vc]);c=c[np.isfinite(c)];sd=1.4826*np.median(abs(c-np.median(c)))
    out[name]=dict(half=a,control_sd=sd,n_controls=len(c),controls_as_large=int((abs(c)>=abs(a)).sum()),visits=[[float(p),float(q)] for p,q in zip(y,vt[0]-np.nanmean(vt[0]))])
    print(f'{name:12s} visits {len(y)} half-height {a:+.1f} +- {sd:.1f}%  (controls {len(c)}, as large {(abs(c)>=abs(a)).sum()})',' '.join('%.2f:%+.3f(%+.2f)'%(p,q,np.cos(2*np.pi*(p-T0)/P)) for p,q in zip(y,vt[0]-np.nanmean(vt[0]))));return y,vt[0],vc
# ---- SkyMapper DR4
S=Table.read('sm.csv',format='ascii.csv');M=Table.read('sm_m.csv',format='ascii.csv');gm={int(r['object_id']):(r['g_psf'],r['g_psf']-r['r_psf']) for r in M}
WD=33075054;so=np.array(S['object_id']);sf=np.array(S['filter']).astype(str)
st=np.array([Time(f'{s[:4]}-{s[4:6]}-{s[6:8]}T{s[8:10]}:{s[10:12]}:{s[12:14]}').mjd for s in map(str,S['image_id'])]);SM={}
fl=np.array(S['flags']);ok=(fl<4)&(np.array(S['nimaflags'])==0)
for f in 'uvgriz':
    for clean in ((True,False) if f in 'uv' else (True,)):
        k=(sf==f)&(ok if clean else (fl<32));mag=np.array(S['mag_psf'],float)
        T,C,tg,ids=calib(so[k],st[k],mag[k],WD);b=np.array([abs(np.nanmedian(c)-np.nanmedian(tg))<.6 for c in C]);C=C[b]
        SM[f]=report('SM '+f+('' if clean else ' all'),T,C,tg)
# ---- Pan-STARRS DR2
D=Table.read('ps1_field_det.csv',format='ascii.csv');Q=Table.read('ps1_detection.csv',format='ascii.csv');c0=np.cos(np.radians(-28.1));Q=Q[np.hypot((Q['ra']-97.298377)*c0,Q['dec']+28.09939)*3600<1.5]
PS={}
for i,f in enumerate('grizy',1):
    a=[(np.array(X['objID']) if X is D else np.zeros(len(X),int),np.array(X['obsTime'],float),np.array(X['psfFlux'],float),np.array(X['psfQfPerfect'],float),np.array(X['filterID'])) for X in (D,Q)]
    o,t,fx,q,fi=[np.concatenate(z) for z in zip(*a)];k=(fi==i)&(q>.95)&(fx>0)
    T,C,tg,ids=calib(o[k],t[k],-2.5*np.log10(fx[k]),0);PS[f]=report('PS1 '+f,T,C,tg)
# PS1 combined: amplitude scale relative to the published heights (g 3.4, r 1.3; i,z assumed 1.0)
EX=dict(g=3.4,r=1.3,i=1.0,z=1.0);w=np.array([(EX[f]/out['PS1 '+f]['control_sd'])**2 for f in EX]);v=np.array([out['PS1 '+f]['half']/EX[f] for f in EX]);out['ps1_scale']=(float((w*v).sum()/w.sum()),float(w.sum()**-.5));print('PS1 scale relative to the published wave (1 = as predicted)',out['ps1_scale'])
# free phase in PS1 g and r: is any phase good?
for f in 'gr':
    y,m,vc=PS[f];sc=np.array([[half(y,x,P,T0+d) for d in np.arange(0,P,P/24)] for x in np.vstack([m,vc])]);print('PS1',f,'best half-height over phase: target %.1f at shift %.2f yr; controls median %.1f 90%% %.1f'%(np.nanmax(sc[0]),np.arange(0,P,P/24)[np.nanargmax(sc[0])],np.nanmedian(np.nanmax(sc[1:],1)),np.nanpercentile(np.nanmax(sc[1:],1),90)))
# colour change: v between the 2018 and 2019 visits
y,m,vc=SM['v'];y2,m2,vc2=SM['v'];dv=m[-1]-m[0];cv=vc[:,-1]-vc[:,0];cv=cv[np.isfinite(cv)];out['v_change']=dict(target=dv,control_sd=np.std(cv),n=len(cv),as_large=int((abs(cv)>=abs(dv)).sum()));print('v change 2018.21->2019.19',out['v_change'])
json.dump(out,open('results.json','w'),indent=1,default=float)
