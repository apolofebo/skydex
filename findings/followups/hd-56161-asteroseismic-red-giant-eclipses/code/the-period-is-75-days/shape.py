"""Eclipse shape in each TESS sector, Gaia and Hipparcos against that shape, and the second line against the giant."""
import numpy as np,pandas as pd,json,warnings;warnings.filterwarnings('ignore')
from scipy.optimize import least_squares
from tess import lc
from orb2 import *
rng=np.random.default_rng(2)
def trap(t,c,w,g,d):
    x=abs(t-c);return -d*np.clip((w/2-x)/((w-g)/2+1e-6),0,1)
C={33:2207.92542,88:3701.64078,108:4299.08287};out={}
for s,c in C.items():
    q=lc(s);T,F,bg=q[:3];k=(abs(T-c)<2.5)&np.isfinite(F);T=T[k];F=F[k]/np.median(F[k&True] if 0 else F[k])
    o=abs(T-c)>.5;F=F/np.median(F[o])
    def fun(p,y=F):x=T-c;return (1+p[4]*x+p[5]*x*x+p[6]+trap(T,*p[:4])-y)
    p0=[c,.85,.2,.048,0,0,0];z=least_squares(fun,p0,x_scale=[.01,.05,.1,.005,.001,.001,.001],loss='soft_l1',f_scale=.001);r=z.fun;sd=1.4826*np.median(abs(r-np.median(r)))
    r=fun(z.x);n=max(1,int(round(.3/np.median(np.diff(T)))));B=[]
    for _ in range(100):
        # shift the left-over wiggles round: keeps the star's own oscillations
        y=F+r-np.roll(r,rng.integers(n,len(r)-n)) ;y=(F+r)-np.roll(r,rng.integers(n,len(r)-n))
        B.append(least_squares(lambda p:fun(p,y),z.x,x_scale=[.01,.05,.1,.005,.001,.001,.001],loss='soft_l1',f_scale=.001).x)
    e=np.std(B,0);print(s,len(T),'t0 %.4f±%.4f T14 %.2f±%.2f h T23 %.2f±%.2f h depth %.3f±%.3f%% rms %.2e'%(z.x[0],e[0],z.x[1]*24,e[1]*24,z.x[2]*24,e[2]*24,z.x[3]*100,e[3]*100,sd));out[s]=[z.x[:4].tolist(),e[:4].tolist()]
json.dump(out,open('shape.json','w'))
w,g,d=np.mean([out[s][0][1:4] for s in out],0)
G=pd.read_csv('gphot.csv');G['bt']=G.t+2455197.5-2457000;m=G.m.median()
k=abs(G.bt-1610.7)<.2;gt=G.bt[k].values;gy=(G.m[k]-m).values
cs=np.arange(1610,1611.5,.002);x2=[(((-2.5*np.log10(1+trap(gt,c,w,g,d)))-gy)**2/.003**2).sum() for c in cs];i=np.argsort(x2)[:1];print('Gaia eclipse centre',cs[i],min(x2),'range',cs[np.array(x2)<min(x2)+4][[0,-1]],'expected',2207.925-8*74.68)
# faint Gaia points
q=G.assign(dm=G.m-m,er=1.086*G.e/G.f);print(q[q.dm>.015][['bt','dm','er','n']].round(4).to_string());print('rest scatter',1.4826*np.median(abs(q.dm)))
h=pd.read_csv('hip.csv');a=h.columns;print(a.tolist());y=h[a[1]]-np.median(h[a[1]]);print('hip n',len(h),'scatter',1.4826*np.median(abs(y)),'n>.025',(y>.025).sum())
print(h[y>.02].to_string())
# period scan with Hipparcos+Gaia+TESS dips: which long-run periods work
hx=h[a[0]].values-17000
# second line
f=fin(np.array(json.load(open('final.json'))['orbit']));A=lambda y:np.linalg.lstsq(np.c_[f,np.ones(52)],y,rcond=None)
c,rs,*_=A(v2);print('v2 = %.2f x giant orbit + %.1f'%(c[0],c[1]),'chi',rs);sh=[A(rng.permutation(v2))[0][0] for _ in range(5000)];print('shuffled slope sd %.2f'%np.std(sh))
