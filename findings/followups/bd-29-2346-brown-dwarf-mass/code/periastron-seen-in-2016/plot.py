"""Checks of the digitised points and numbers for the plot."""
import json,numpy as np,joint
from astropy.time import Time
from joint import *
print('points',len(vq),'std m/s %.1f (thesis table: 1174.8, 69 spectra)'%(np.std(vq,ddof=1)*1e3),'without one point',sorted({round(np.std(np.delete(vq,i),ddof=1)*1e3,1) for i in range(70)})[::69 or 1],'median bar %.1f'%(np.median(eq)*1e3))
J=json.load(open('joint.json'));D=lambda x:Time(x+2457936.875,format='jd').iso[:10]
for n in J:print(n,'periastron',D(J[n]['Tp'][2]),'next',[D(z) for z in J[n]['next']])
j=J['dark'];dt=j['dt'][2];g=0;print('first and last thesis date',D(dt+tq.min()),D(dt+tq.max()),'climb points',[D(dt+t) for t in np.sort(tq[abs(ph)<.012])])
P,e,Tp,w,K=(j[k][2] for k in('P','e','Tp','w','K'));w=np.radians(w)
mod=lambda t:velocity(np.asarray(t,float)[None],*[np.array([[z]]) for z in(P,e,Tp,w,K)])[0]
s=np.hypot(eq,.006);z=np.average(vq-mod(tq+dt),weights=1/s**2);r=vq-z-mod(tq+dt);print('thesis chi2 %.1f'%((r/s)**2).sum());sa=np.hypot(ea,.056);ga=np.average(va-mod(ta),weights=1/sa**2);print('APOGEE rms',np.std(va-ga-mod(ta)),'chi2',(((va-ga-mod(ta))/sa)**2).sum())
tt=np.linspace(-1600,900,6001);m=mod(tt);print('climb in the model %.2f km/s, from'%(m.max()-m.min()),D(tt[m[:3500].argmin()]),'to',D(tt[m.argmax()]))
yr=lambda t:(2017.5+np.asarray(t)/365.25);gr=np.r_[np.linspace(-1600,-560,25),np.linspace(-555,-480,55),np.linspace(-475,-300,20),np.linspace(-280,620,20)]
json.dump(dict(thesis=[[round(float(yr(a)),4),round(float(b),3)] for a,b in zip(tq+dt,vq-z)],apogee=[[round(float(yr(a)),4),round(float(b),3)] for a,b in zip(ta,va-ga)],model=[[round(float(yr(a)),4),round(float(b),3)] for a,b in zip(gr,mod(gr))]),open('plot.json','w'))
x=(r*1e3).round(0);print('left over',x.tolist())
