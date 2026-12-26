"""Do Gaia's own brightness measurements (2014-2020) show the eclipses at the times that each model predicts?"""
import numpy as np,pandas as pd
from clock import *
from predict import po
L=[lc(71),lc(72)];sh=[0,0]
for _ in range(4):q=template(L,1.5,sh);sh=[scan(l,q,1.5)[0]/1440 for l in L]
g=pd.read_csv('gphot.csv').dropna(subset=['t','f']);t=g.t.values+2455197.5-2457000;f=g.f.values/np.median(g.f);e=g.e.values/np.median(g.f)
z=np.mean([(orbit([l[0].mean()])[0]-steady([l[0].mean()])[0])[0]-s for l,s in zip(L,sh)])      # template zero -> entry clock
oc=lambda T,m:np.zeros(len(T)) if m is steady else (m(T)[0]-steady(T)[0]+P/2)%P-P/2
def tem(t,d):x=t-d+z;a=2*np.pi*np.outer((x-T0)/P,h);return np.c_[np.cos(a),np.sin(a)]@q
grp=np.r_[0,np.cumsum(np.diff(t)>1.0)]      # visits within a day share one level: the giant varies slowly
def test(d,s0=.0012):
    m=tem(t,d);w=1/np.hypot(e,s0);Y,M=f.copy(),m.copy()
    for k in np.unique(grp):i=grp==k;W=w[i]**2;Y[i]-=(W@Y[i])/W.sum();M[i]-=(W@M[i])/W.sum()
    A=(M*w**2)@Y/((M*w**2)@M);c0=((Y*w)**2).sum();c=(((Y-A*M)*w)**2).sum();return A,1/np.sqrt((M*w**2)@M),c0,c
if __name__=='__main__':
    print('visits',len(t),'groups',len(np.unique(grp)),'groups with >1 visit',(np.bincount(grp)>1).sum(),'days %.0f..%.0f'%(t.min(),t.max()))
    for n,m in(('steady',steady),('steady change',quad),('orbit',orbit)):
        d=oc(t,m);A,s,c0,c=test(d);print('%-14s depth against TESS %.2f +- %.2f, chi2 no eclipses %.1f, with %.1f (n %d), delays %.0f..%.0f min'%(n,A,s,c0,c,len(t)-len(np.unique(grp)),d.min()*1440,d.max()*1440))
    d=oc(t,orbit);X=np.arange(-P/2,P/2,.004);C=np.array([test(d+x)[::3] for x in X]);C=np.array([test(d+x) for x in X]);i=np.where(C[:,0]>0,C[:,3],1e9).argmin();print('free shift: best %.1f min chi2 %.1f depth %.2f; share of shifts at least as good as the orbit: %.3f'%(X[i]*1440,C[i,3],C[i,0],((C[:,3]<=test(d)[3])&(C[:,0]>0)).mean()))
