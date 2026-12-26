"""Oscillation frequency, sizes, masses, next eclipses, and the ASAS points in the eclipses."""
import numpy as np,json
from joint import *
from seis import ser,LombScargle
from scipy.optimize import minimize
from astropy.time import Time
rng=np.random.default_rng(7);nu=np.arange(25,250,.4);Q=[]
def fitn(ps,fixed=None):
    def nll(x):
        L=0
        for i,p in enumerate(ps):
            m=np.exp(x[2+4*i])/(1+(nu/np.exp(x[3+4*i]))**4)+np.exp(x[4+4*i])+np.exp(x[5+4*i])*np.exp(-.5*((nu-x[0])/np.exp(x[1]))**2);L+=(np.log(m)+p/m).sum()
        return L+.5*((x[1]-np.log(13))/.3)**2
    b=None
    for n0 in(60,80,100,130):
        z=minimize(nll,[n0,2.5]+[v for p in ps for v in(np.log(p[:40].mean()),3.7,np.log(p[-100:].mean()),np.log(p.mean()))],method='L-BFGS-B',bounds=[(45,160),(1.5,3.5)]+[(-9,12),(3,6),(-9,12),(-9,12)]*len(ps));b=z if b is None or z.fun<b.fun else b
    return b.x
for k in(40,53,79,80):t,s=ser(k);step=1/(np.ptp(t)*.0864);Q.append(LombScargle(t,s).power(nu*.0864,normalization='psd')*2/len(t)*1e12)
x=fitn(Q);one=[fitn([q])[0] for q in Q];print('numax all %.1f, width %.1f'%(x[0],np.exp(x[1])),'each',np.round(one,1));nm=np.mean(one);en=np.std(one,ddof=1)/2;print('mean %.1f+-%.1f'%(nm,en))
C=np.load('ch_base_asas.npy');C=C[rng.integers(0,len(C),4000)]
P,tc,e,w,K,ga,b,ra,k=C[:,:9].T;ci=b*ra*(1+e*np.sin(w))/(1-e*e);print('inclination %.2f+-%.2f'%(np.degrees(np.arccos(ci)).mean(),np.degrees(np.arccos(ci)).std()))
si=np.sqrt(1-ci**2);fm=1.0361e-7*K**3*P*(1-e*e)**1.5/si**3;g2=2*np.pi*np.sqrt(1-e*e)*K*1e3/(P*86400*(k*ra)**2*si)*100;print('logg companion',np.percentile(np.log10(g2),[16,50,84]).round(3))
# giant's radius from V-K (Di Benedetto 2005) and parallax
n=4000;AV=np.clip(rng.normal(.2,.1,n),0,1);V=8.41+rng.normal(0,.03,n)+2.5*np.log10(1.057)-AV;Kk=6.105+.04+rng.normal(0,.02,n)+2.5*np.log10(1.03)-.11*AV;c=V-Kk;S=2.656+1.483*c-.044*c*c;th=10**((S-V)/5);d=1000/(3.173+rng.normal(.03,.02,n));R=th*d/9.301;print('R1 colour %.2f+-%.2f'%(R.mean(),R.std()),'theta',th.mean())
def m2(M1):
    m=np.full_like(M1,1.)
    for _ in range(100):m=(fm*(M1+m)**2)**(1/3)
    return m
def out(sel,nmw):
    M1=rng.uniform(1,4.5,n);MM=m2(M1);a=4.2083*P**(2/3)*(M1+MM)**(1/3);R1=ra*a;num=3090*M1/R1**2/np.sqrt(4950/5777);W=np.zeros(n)
    if 'R' in sel:W-=.5*((R1-R.mean())/np.hypot(R.std(),.03*R.mean()))**2
    if 'n' in sel:W-=.5*((num-nm)/np.hypot(en,.03*nm))**2
    p=np.exp(W-W.max());i=rng.choice(n,20000,p=p/p.sum());print(nmw,'M1 %.2f+-%.2f M2 %.2f+-%.2f R1 %.2f+-%.2f R2 %.2f+-%.2f'%(M1[i].mean(),M1[i].std(),MM[i].mean(),MM[i].std(),R1[i].mean(),R1[i].std(),(k*R1)[i].mean(),(k*R1)[i].std()),'numax',num[i].mean().round(1))
out('R','colour');out('n','numax');out('Rn','both')
print('for Gaia mass 2.04: R1',(ra*4.2083*P**(2/3)*3.255**(1/3)).mean(),'R2',(k*ra*4.2083*P**(2/3)*3.255**(1/3)).mean())
to=np.array([tocc(*c) for c in C[:,:4]]);to+=np.round((3400-to)/P)*P
for nme,m in(('transit',tc),('eclipse',to)):
    print(nme,'middle',m.mean().round(2),m.std().round(3),'next',[(Time(2457000+(m+j*P).mean(),format='jd').iso[:16],round((m+j*P).std()*24,1)) for j in range(3,8)])
x=np.median(C,0)
for nme,m in(('transit',x[1]),('eclipse',to.mean())):
    tg2=m+np.arange(-3,3,.005);y=light(tg2,*x[:4],x[6],x[7],x[8],x[10],UG);print(nme,'length h',(y<.99995).sum()*.005*24,'flat',(y<y.min()+(.0003 if nme=='eclipse' else .004)).sum()*.12,'depth',1-y.min())
    q=(ta-m+x[0]/2)%x[0]-x[0]/2;kk=abs(q)<2.6;yv=-2.5*np.log10(light(ta[kk],*x[:4],x[6],x[7],x[8],x[10]*1.12,UV));print([(round(a+7000,2),round(a2,2),round(b2,3),round(cc,3)) for a,a2,b2,cc in zip(ta[kk],q[kk],ma[kk],yv)])
    q=(tg-m+x[0]/2)%x[0]-x[0]/2;kk=abs(q)<2.6;print('gaia',list(zip(tg[kk].round(2),q[kk].round(2),(-2.5*np.log10(mg[kk])).round(4),(-2.5*np.log10(light(tg[kk],*x[:4],x[6],x[7],x[8],x[10],UG))).round(4))))
print('ASAS faint by >.045:',(ma>.045).sum(),'of',len(ma),'light ratio G',np.percentile(C[:,10],[2.5,50,97.5]).round(3))
