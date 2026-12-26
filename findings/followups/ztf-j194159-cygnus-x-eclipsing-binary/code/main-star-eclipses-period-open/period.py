"""One minimum or two per orbit? Depth, width and time of the two sets of dips, in each band, with controls."""
import numpy as np,pandas as pd,json
from scipy.optimize import least_squares
d=pd.read_csv('phot.csv');d=d[(d.rerr<.12)&(d.rel>.3)&(d.rel<1.4)&(d.field==686)&(d.fwhm<4.5)];d['t']=d.bjd-2457000;O={};P0,T0=2.06999,58198.6065+.5-57000
def prof(x,w,s):x=np.abs(x);return np.exp(-(x/w)**s)
def mod(p,q):
    # p: T0,P,wA,wB,shape,dB | per band depthA,depthB,level,ellip | drift
    P=P0+p[1]*1e-5;x=((q.t.values-T0-p[0])/P+.5)%1-.5;x2=((q.t.values-T0-p[0]-p[5]*P)/P)%1-.5;y=np.zeros(len(q))
    for i,b in enumerate('rg'):
        k=(q.band==b).values;a=p[6+4*i:10+4*i];y[k]=a[2]*(1+a[3]*np.cos(4*np.pi*x[k]))*(1-a[0]*prof(x[k],p[2],p[4])-a[1]*prof(x2[k],p[3],p[4]))
    return y
p0=np.array([0,0,.022,.022,2.,0,.2,.2,1,0,.2,.2,1,0]);xs=np.array([.003,1,.003,.003,.4,.002,.02,.02,.005,.005,.02,.02,.005,.005])
def fit(q,p=p0,fix=()):
    J=[i for i in range(len(p)) if i not in fix];fl=q.band.map(dict(r=.018,g=.022)).values;e=np.hypot(q.rerr,fl).values
    def f(z):
        y=p.copy();y[J]=z
        if 'same' in fix:y[7],y[11],y[3],y[5]=y[6],y[10],y[2],0
        return (q.rel.values-mod(y,q))/e
    r=least_squares(f,p[J],x_scale=xs[J],loss='soft_l1',f_scale=2);y=p.copy();y[J]=r.x
    if 'same' in fix:y[7],y[11],y[3],y[5]=y[6],y[10],y[2],0
    C=np.linalg.pinv(r.jac.T@r.jac);E=np.zeros((len(p),)*2);E[np.ix_(J,J)]=C;return 2*r.cost,y,E
if __name__=='__main__':
    c,y,C=fit(d);c1,y1,_=fit(d,fix=('same',3,5,7,11));N='T0 P wA wB shape shiftB rA rB rlev rell gA gB glev gell'.split();s=C.diagonal()**.5;k=max(1,c/len(d))**.5
    for n,a,b in zip(N,y,s*k):print(n,round(a,5),round(b,5))
    print('points',len(d),'two kinds',c,'one kind',c1,'gain',c1-c)
    df=lambda i,j:(y[i]-y[j],(C[i,i]+C[j,j]-2*C[i,j])**.5*k);print('r diff',df(6,7),'g diff',df(10,11),'width diff',df(2,3),'shift',y[5],s[5]*k)
    ratio=lambda i:(1-y[6+i])/(1-y[10+i]);print('colour change in dips g-r (mag): A',2.5*np.log10((1-y[6])/(1-y[10])),'B',2.5*np.log10((1-y[7])/(1-y[11])))
    # control: labels of the cycles (even/odd) shuffled
    rng=np.random.default_rng(4);P1=(P0+y[1]*1e-5)/2;n=np.round((d.t-T0-y[0])/P1).astype(int);G=[]
    u=np.unique(n)
    for _ in range(200):
        z=dict(zip(u,rng.permutation(u%2)));q=d.copy();q['t']=d.t-(n-2*np.floor(n/2))*P1+n.map(z)*P1;G.append(fit(q,y1,fix=('same',3,5,7,11))[0]-fit(q,y1)[0])
    G=np.array(G);print('shuffled gains: median %.1f max %.1f, share above real %.3f'%(np.median(G),G.max(),(G>=c1-c).mean()))
    O.update(eph=[T0+y[0],P0+y[1]*1e-5],eph_err=[s[0]*k,s[1]*k*1e-5],par=dict(zip(N,y)),err=dict(zip(N,s*k)),two=c,one=c1,n=len(d),shuffled=G.tolist(),diff_r=df(6,7),diff_g=df(10,11),diff_w=df(2,3));json.dump(O,open('period.json','w'),indent=1,default=float)
