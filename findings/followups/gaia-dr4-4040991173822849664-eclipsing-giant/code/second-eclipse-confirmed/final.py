"""Results, controls and dates from the joint fit."""
import json
from joint import *
from scipy.optimize import least_squares
from astropy.time import Time
rng=np.random.default_rng(2);C=np.load('ch.npy');C=C[rng.integers(0,len(C),3000)];x=np.median(C,0);cal=lambda m:Time(m,format='mjd').iso[:16]
P,tc,e,w,b,ra,k,FV,Fg,FG,K,ga=C.T;bp=lambda v:np.percentile(v,[2.5,16,50,84,97.5]).round(3)
tp=np.array([tocc(*c[:4]) for c in C]);tp+=np.round((58769-tp)/P)*P;print('deep middle',bp(tp),'shallow after deep, share',bp((tc-tp)/P));print('e cos w',bp(e*np.cos(w)),'e',bp(e));ci=b*ra*(1+e*np.sin(w))/(1-e*e);print('incl',bp(np.degrees(np.arccos(ci))));print('R1+R2 /a',bp(ra*(1+k)),'R2/a',bp(ra*k),'surface brightness small/big V',bp(FV/k**2))
bdeep=ci*(1-e*e)/(1-e*np.sin(w))/ra;print('deep: total?',np.mean(bdeep<1-k),'shallow: annular?',np.mean(b<1-k))
c0=C[np.argmax([lp(c) for c in C])]
for nm,m in(('deep',tocc(*c0[:4])),('shallow',c0[1])):
    q=m+np.arange(-6,6,.01);y=mag(q,c0,c0[7]);print(nm,'depth V %.3f length %.2f d'%(y.max(),(y>1e-4).sum()*.01),'flat %.2f'%((y>y.max()*.98).sum()*.01))
    k0=near(tn);qq=(tn-m+c0[0]/2)%c0[0]-c0[0]/2;cy=np.round((tn-m)/c0[0]);s=abs(qq)<3.2;print(nm,'nights by cycle',{int(a):int(((cy==a)&s&(mn>.07)).sum()) for a in sorted(set(cy[s]))})
for j in(6,7):print('deep',cal((tp+j*P).mean()),round((tp+j*P).std(),2),'shallow',cal((tc+j*P).mean()),round((tc+j*P).std(),2))
# nights in eclipse centre must be faint: other periods
def bad(per):
    o=0
    for m in(tp.mean(),tc.mean()):q=(tn-m+per/2)%per-per/2;o+=((abs(q)<1.8)&(mn<.06)).sum()
    return o
print('normal nights inside eclipses at P/n',{n:int(bad(x[0]/n)) for n in range(1,8)})
# ASAS-3 as blind test
A=pd.read_csv('asas_clean.csv');ta,da=A.mjd.values,A.dm.values;s=np.array(A.groupby('ds').dm.transform(lambda v:1.4826*np.median(abs(v-v.median()))));
def la(shift):
    y=x.copy();
    i=c0.copy();i[1]+=shift;m=mag(ta,i,i[7]);L=lambda z:np.log(.93*np.exp(-z*z/2)+.07*np.exp(-z*z/18)/3).sum();return L((da-m)/s)-L(da/s)
r0=la(0);sh=rng.uniform(12,445,1000);v=np.array([la(q) for q in sh]);print('ASAS-3 gain at real phase %.1f; moved: 97.5%% %.1f max %.1f, as good %d of 1000'%(r0,np.percentile(v,97.5),v.max(),(v>=r0).sum()))
for nm,m in(('deep',tocc(*c0[:4])),('shallow',c0[1])):
    q=(ta-m+c0[0]/2)%c0[0]-c0[0]/2;z=abs(q)<3.3;print('ASAS-3',nm,[(cal(a)[:10],round(float(b),2),round(float(d),2),round(float(f),2)) for a,b,d,f in zip(ta[z],q[z],da[z],mag(ta[z],c0,c0[7]))],'site noise %.2f'%np.median(s))
# velocities
f=lambda z:(vv-vel(tv,*c0[:4],z[0],z[1]))/np.hypot(ev,4.5);z=least_squares(f,[15,-35]);c=least_squares(lambda q:(vv-q[0])/np.hypot(ev,4.5),[-35]);print('vel K,g',z.x.round(1),'chi2',(2*z.cost).round(1),'constant',(2*c.cost).round(1));sw=[2*least_squares(lambda q:(rng.permutation(vv)*0+pv-vel(tv,*c0[:4],q[0],q[1]))/np.hypot(ev,4.5),[5,-35]).cost for pv in(rng.permutation(vv) for _ in range(1000))];print('shuffled as good',np.sum(np.array(sw)<=2*z.cost));print([(round(float(a),3),round(float(b),1)) for a,b in sorted(zip(((tv-tp.mean())/x[0])%1,vv))])
# scale
n=3000;AV=rng.normal(2.3,.3,n);V=13.156-AV+2.5*np.log10(1+FV);KK=8.352+.04-.11*AV+2.5*np.log10(1+FV*.9);cc=V-KK;S_=2.656+1.483*cc-.044*cc**2;R1=10**((S_-V)/5)*rng.normal(1,.03,n)*1649*rng.normal(1,.03,n)/9.301;a=R1/ra;M=(a/4.2083/P**(2/3))**3;print('R1',bp(R1),'R2',bp(R1*k),'Mtot',bp(M),'K1+K2',bp(2*np.pi*a*6.957e5/P/86400/np.sqrt(1-e*e)))
