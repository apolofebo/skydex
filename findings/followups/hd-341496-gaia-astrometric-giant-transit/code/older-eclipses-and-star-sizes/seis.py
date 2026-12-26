"""Oscillations of the giant in the TESS image data."""
import numpy as np
from tess import lc
from scipy.ndimage import gaussian_filter1d,median_filter
from astropy.timeseries import LombScargle
nu=np.arange(20,300,.05);T=[]
def ser(k):
    t,f,b=lc(k,3);dt=np.median(np.diff(t));g=np.isfinite(f)
    if k==80:g&=(t>3484.2)|(t<3481)
    t,f=t[g],f[g]
    n=max(3,int(.8/dt)|1);s=f-median_filter(f,n)
    # local scatter cut
    w=int(.5/dt);r=np.array([1.4826*np.median(abs(s[max(0,i-w):i+w]-np.median(s[max(0,i-w):i+w]))) for i in range(0,len(s),w)]).repeat(w)[:len(s)];g=(r<2*np.median(r))&(abs(s)<4*np.median(r));return t[g],s[g]
if __name__=='__main__':
    P=[]
    for k in(40,53,79,80):
        t,s=ser(k);p=LombScargle(t,s).power(nu*.0864,normalization='psd')*2/len(t)*1e12;sm=gaussian_filter1d(p,5/.05);P.append((k,p));m=(nu>40)&(nu<150)
        bg=np.interp(np.log(nu),np.log([32,200]),np.log([np.mean(p[(nu>25)&(nu<40)]),np.mean(p[(nu>170)&(nu<230)])]));r=sm/np.exp(bg);j=np.argmax(np.where(m,r,0));print(k,len(t),'rms %.0f ppm'%(s.std()*1e6),'numax %.1f'%nu[j],'excess %.2f'%r[j],[(a,round(float(np.interp(a,nu,sm)),1)) for a in(30,50,60,70,80,90,100,120,150,200,250)])
    for sel in((40,53,79,80),(79,),(79,80),(40,53)):
        p=sum(q for k,q in P if k in sel);sm=gaussian_filter1d(p,5/.05);w=(nu>55)&(nu<115);x=p[w]/sm[w];x=gaussian_filter1d(x,3);x-=x.mean();ac=np.correlate(x,x,'full')[len(x)-1:];lag=np.arange(len(ac))*.05;g=(lag>4)&(lag<11);j=np.argmax(np.where(g,ac,-9));print(sel,'dnu',lag[j].round(2),ac[j]/ac[0],'at 7.0',np.interp(7.0,lag,ac)/ac[0],'at 3.5',np.interp(3.5,lag,ac)/ac[0])
