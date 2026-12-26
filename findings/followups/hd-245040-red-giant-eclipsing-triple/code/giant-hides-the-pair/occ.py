"""Sector 98: is every eclipse there? Depth of each single eclipse against the template, and the raw light at the start."""
import numpy as np
from clock import *
from ctl import giantx,Po,T
L=[lc(71),lc(72)];sh=[0,0]
for _ in range(4):q=template(L,1.5,sh);sh=[scan(l,q,1.5)[0]/1440 for l in L]
x=np.linspace(0,1,2000);m=har(T0+x*P,0)@q;print('template depth pri/sec relative to the median: %.4f %.4f'%(np.median(m)-m[(x<.1)|(x>.9)].min(),np.median(m)-m[(x>.4)&(x<.6)].min()))
tt=np.arange(-100,4900,.1);z=giantx(tt);i=np.where((z[1:-1]<z[:-2])&(z[1:-1]<z[2:]))[0]+1
import math
u=np.array([giantx(np.array([a]))[0] for a in tt[i]]);print('giant nearest to us (rough times of the crossing)',tt[i].round(1))
a=np.load('s98.npz');g=(a['t']>0)&np.isfinite(a['t']);t,Q=a['t'][g],a['q'][g];b=np.nanpercentile(a['F'][g].reshape(g.sum(),-1),20,axis=1);y,xx=np.indices((15,15));A=np.hypot(xx-7,y-7)<=1.5;f=np.nansum(a['F'][g][:,A],1)-b*A.sum()
print('all exposures, half-day bins: time, background, light, share flagged')
for k in np.arange(3996.5,4010,.5):
    j=(t>=k)&(t<k+.5)
    if j.sum()>5:print('  %.1f bg %.0f light %.5f scatter %.5f flagged %.2f bits %d'%(k,np.median(b[j]),np.median(f[j])/np.median(f),1.48*np.median(abs(np.diff(f[j])))/1.41/np.median(f),(Q[j]>0).mean(),np.bitwise_or.reduce(Q[j].astype(int))))
s=scan(lc(98),q,1.5)[0]/1440
def each(t,f):
    O=[]
    for n in np.arange(np.floor((t.min()-T0)/P*2),np.ceil((t.max()-T0)/P*2)):
        c=T0+n*P/2+s;j=abs(t-c)<.26
        if j.sum()<30 or abs(t[j]-c).min()>.05 or (abs(t[j]-c)<.08).sum()<8:continue
        X=np.c_[har(t[j]-s,1/144)@q,np.ones(j.sum()),t[j]-c,(t[j]-c)**2];p,*_=np.linalg.lstsq(X,f[j],rcond=None);r=f[j]-X@p;C=np.linalg.inv(X.T@X)*r.var()*1.5;O.append((c,int(n)%2,p[0],C[0,0]**.5))
    return O
def bins(t,f,w=1/144):
    k,i,c=np.unique(np.floor(t/w).astype(int),return_inverse=True,return_counts=True);return np.bincount(i,t)/c,np.bincount(i,f)/c
for name,sel in(('unflagged',Q==0),('all exposures',Q>=0)):
    o=each(*bins(t[sel],f[sel]/np.median(f)));print(name,'eclipse: time kind depth/template');print('  '+' | '.join('%.2f %s %.2f+-%.2f'%(c,'PS'[k],a,e) for c,k,a,e in o[:22]));v=np.array([[a,e] for _,_,a,e in o[10:]]);print('  later eclipses: mean %.2f scatter %.2f n %d'%(v[:,0].mean(),v[:,0].std(),len(v)))
