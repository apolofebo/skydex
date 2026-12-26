"""Two LAMOST spectra: orbital phases, expected mean velocity factor, and measured velocities (line by line and spectrum against spectrum)."""
import numpy as np,json
from astropy.io import fits
from astropy.time import Time;from astropy.coordinates import SkyCoord,EarthLocation;import astropy.units as u
from scipy.optimize import curve_fit
from scipy.ndimage import median_filter
P,T0=0.0466468378,2458777.94543;C=299792.458;loc=EarthLocation.from_geodetic(117.575,40.396,960);sc=SkyCoord(85.570864*u.deg,12.830707*u.deg)
# start and end of each exposure, UTC (header: Beijing time minus 8 h; two 1800 s in 2016 with the pause between, three 600 s in 2021)
E={506005080:[('2016-09-28T19:57:48',1800),('2016-09-28T20:31:34',1800)],939005017:[('2021-11-04T18:23:17',1800)]};O={};S={}
for o,x in E.items():
    a=[];ph=[]
    for t0,d in x:
        t=Time(t0,location=loc)+np.linspace(0,d,200)*u.s;b=(t.tdb+t.light_travel_time(sc)).jd;p=(b-T0)/P;ph.append((p[0]%1,p[0]%1+p[-1]-p[0]));a.append(np.sin(2*np.pi*p).mean())
    h=fits.open(f'lam_{o}.fits.gz');d=h[1].data;w=d['WAVELENGTH'][0].astype(float);f=d['FLUX'][0].astype(float);iv=d['IVAR'][0].astype(float);S[o]=(w,f,iv)
    # star's velocity = gamma - K sin(2 pi phase) : phase 0 = dark body in front, afterwards the star approaches
    O[o]=dict(phases=ph,factor=-float(np.mean(a)));print(o,'phases',np.round(ph,3),'mean velocity = gamma %+.2f K'%O[o]['factor'],'heliocentric term in header',h[0].header['HELIO_RV'])
air=lambda l:l*(1+2.735182e-4+131.4182/l**2+2.76249e8/l**4)
L=dict(Hbeta=4861.35,Hgamma=4340.47,Hdelta=4101.73,Halpha=6562.79,HeI4471=4471.5,HeI5876=5875.62,HeI4026=4026.2,HeII4686=4685.71,HeI4922=4921.93)
def g(x,a,v,s,c,d,a2,s2,l0=1):y=(x/l0-1)*C-v;return c+d*(x-l0)-a*np.exp(-.5*(y/s)**2)-a2*np.exp(-.5*(y/s2)**2)
for o,(w,f,iv) in S.items():
    V=[]
    for n,l in L.items():
        l=air(l);H=n[0:2]!='He';k=(abs(w/l-1)*C<(3500 if H else 1200))&(iv>0);m=np.median(f[k]);y=f[k]/m;e=1/np.sqrt(iv[k])/m
        try:
            if H:x,c=curve_fit(lambda x,a,v,s,c,d,a2,s2:g(x,a,v,s,c,d,a2,s2,l),w[k],y,[.2,0,300,1,0,.2,1000],e,bounds=([0,-400,100,0,-1,0,500],[1,400,600,3,1,1,3000]))
            else:x,c=curve_fit(lambda x,a,v,s,c,d:g(x,a,v,s,c,d,0,1000,l),w[k],y,[.1,0,120,1,0],e,bounds=([-.5,-400,60,0,-1],[1,400,400,3,1]))
            r=(y-(g(w[k],*x,l) if H else g(w[k],*x,0,1000,l)))/e;s=c[1,1]**.5*max(1,(r**2).mean()**.5);V.append((n,x[1],s,x[0]))
        except Exception as q:print(n,repr(q)[:60])
    print(o,[(a,round(b,1),round(c,1),round(d,3)) for a,b,c,d in V]);O[o]['lines']={a:[b,c,d] for a,b,c,d in V}
# spectrum against spectrum, both divided by a running median, in windows around the lines
def nrm(o,win=301):w,f,iv=S[o];c=median_filter(f,win);return w,f/c,np.sqrt(np.where(iv>0,1/np.maximum(iv,1e-12),1e9))/c
(w1,y1,e1),(w2,y2,e2)=nrm(506005080),nrm(939005017);v=np.arange(-300,301,2.)
def shift(k,y2=y2,e2=e2):
    x2=[]
    for s in v:m=np.interp(w2[k]/(1+s/C),w1,y1);em=np.interp(w2[k]/(1+s/C),w1,e1);A=np.stack([m,np.ones(k.sum())],1)/np.hypot(e2[k],em)[:,None];b=np.linalg.lstsq(A,y2[k]/np.hypot(e2[k],em),rcond=None)[0];x2.append((((y2[k]/np.hypot(e2[k],em))-A@b)**2).sum())
    x2=np.array(x2);j=x2.argmin();q=max(x2.min()/k.sum(),1);p=np.exp(-.5*(x2-x2.min())/q);m=(p*v).sum()/p.sum();return m,((p*(v-m)**2).sum()/p.sum())**.5,x2.min()/k.sum()
W={}
for nm,ls in(('blue lines',('Hbeta','Hgamma','Hdelta','HeI4471','HeI4026','HeII4686','HeI4922')),('Hbeta',('Hbeta',)),('Hgamma',('Hgamma',)),('Hdelta',('Hdelta',)),('He blue',('HeI4471','HeI4026','HeII4686','HeI4922')),('Halpha',('Halpha',)),('He 5876',('HeI5876',))):
    k=np.zeros(len(w2),bool)
    for n in ls:k|=abs(w2/air(L[n])-1)*C<(2500 if n[:2]!='He' else 900)
    W[nm]=shift(k&(e2<1));print('2021 minus 2016',nm,'%.0f +- %.0f km/s (chi2/n %.2f)'%W[nm])
# interstellar lines (calcium 3934, sodium 5890/5896) must not move
for nm,l in(('Ca K (gas between the stars)',3933.66),('Na D (gas)',5889.95),('Na D2',5895.92)):
    k=(abs(w2/air(l)-1)*C<600)&(e2<1);W[nm]=shift(k);print('check',nm,'%.0f +- %.0f (chi2/n %.2f)'%W[nm])
O['diff']=W;json.dump({str(k):v for k,v in O.items()},open('lam.json','w'),indent=1)
