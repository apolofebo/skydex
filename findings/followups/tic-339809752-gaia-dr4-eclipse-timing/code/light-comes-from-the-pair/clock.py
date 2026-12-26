"""TIC 339809752: eclipse clock from ASAS-SN alone, then all surveys on one time axis (ASAS-3, ASAS-SN, Gaia, TESS)."""
import numpy as np,pandas as pd,json,sys
from scipy.optimize import minimize
P0=1.30493999;PO,TP,EO,WO=1488.2948,1342.938,.15343,np.radians(141.206);A0=6.580438*PO*86400*(1-EO**2)**.5/(2*np.pi*299792.458)/60;H=16
def shp(t,P=PO,Tp=TP,e=EO,w=WO):
    M=np.mod(2*np.pi*(t-Tp)/P+np.pi,2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(30):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    v=2*np.arctan2((1+e)**.5*np.sin(E/2),(1-e)**.5*np.cos(E/2));return (1-e*e)/(1+e*np.cos(v))*np.sin(v+w)
def load():
    import os
    if os.path.exists('asassn.csv'):d=pd.read_csv('asassn.csv');z=d.set.astype(str)
    else:
        d=pd.read_csv('v3.csv',comment='#');d=d[(d.detected==1)&(d.quality==0)&(d.mag<20)].copy();d['set']=pd.factorize(d.camera+d.field.astype(str)+d.band+d.curve.astype(str))[0];d['t']=(d.bjd-2457000).round(5);d['mag']=d.mag.round(4);d=d[['t','mag','set','band']]
        d=d[d.groupby('set').mag.transform('size')>40];d.to_csv('asassn.csv',index=False);z=d.set.astype(str)
    d['z']=z+'_'+(d.t//365.25).astype(int).astype(str);d=d[d.groupby('z').mag.transform('size')>15];d['m']=d.mag-d.groupby('z').mag.transform('median');d['s']=d.groupby('set').m.transform(lambda v:1.4826*np.median(abs(v-np.median(v))));return d[(d.s<.15)&(abs(d.m)<1.2)]
class K:
    def __init__(o):
        d=load();o.t=d.t.values;o.m=d.m.values;o.z=pd.factorize(d.z)[0];o.s=d.s.values;o.w=np.ones(len(d));o.U=((o.t-2000)/1000)**2
        for _ in range(3):
            x=o.run(1,0)[0];r=o.fit(x[0],x[1]*shp(o.t))[1];o.s=np.maximum(pd.Series(r).groupby(o.z).transform(lambda v:1.4826*np.median(abs(v))).values,.006);o.w=(abs(r)<4*o.s)*1.
    def fit(o,dp,D):
        a=2*np.pi*np.outer((o.t-D/1440)/(P0+dp*1e-6),np.arange(1,H+1));B=np.hstack([np.cos(a),np.sin(a)]);W=o.w/o.s;n=o.z.max()+1;sw=np.bincount(o.z,W**2,n)+1e-9;B=B-np.array([np.bincount(o.z,W**2*c,n)/sw for c in B.T]).T[o.z];y=o.m-(np.bincount(o.z,W**2*o.m,n)/sw)[o.z];q=np.linalg.lstsq(B*W[:,None],y*W,rcond=None)[0];r=y-B@q;return ((r*W)**2).sum(),r,q
    def run(o,size,bend,S=None,x0=None):
        S=shp(o.t) if S is None else S;g=lambda x:o.fit(x[0],(x[1] if size else 0)*S+(x[-1] if bend else 0)*o.U)[0];b=None
        p0=min((o.fit(p,-A0*S if size else 0*S)[0],p) for p in np.arange(-24,25,2))[1]
        for a in((-A0,A0) if size else(0,)):
            s=[p0]+([a] if size else[])+([0.] if bend else[]);n=len(s);r=minimize(g,s,method='Nelder-Mead',options=dict(initial_simplex=np.vstack([s,np.array(s)+np.eye(n)*3]),xatol=.02,fatol=.05,maxiter=400))
            if b is None or r.fun<b[1]:b=(r.x,r.fun,g)
        return b
    def err(o,b,i,h=2.):
        c=b[1]/o.w.sum();v=[minimize(lambda y:b[2](np.insert(y,i,b[0][i]+s)),np.delete(b[0],i),method='Nelder-Mead',options=dict(xatol=.02,fatol=.05)).fun for s in(-h,h)];return h*(2*c/max(sum(v)-2*b[1],.01))**.5
if __name__=='__main__':
    k=K();r0,r1,r2,r3=k.run(0,0),k.run(1,0),k.run(0,1),k.run(1,1);c=r1[1]/k.w.sum()
    print('n',int(k.w.sum()),k.t.min(),k.t.max(),'depth scale s',np.median(k.s),'Gaia size %.1f +- %.1f'%(A0,A0*2.057/6.580))
    print('drops from steady: Gaia curve %.0f, bend %.0f, both %.0f'%tuple((r0[1]-r[1])/c for r in(r1,r2,r3)));print('size %.1f+-%.1f; with bend %.1f+-%.1f, bend %.2f+-%.2f'%(r1[0][1],k.err(r1,1),r3[0][1],k.err(r3,1),r3[0][2],k.err(r3,2)),'P %.7f'%(P0+r1[0][0]*1e-6))
    F=np.arange(.05,1,.05);mv=np.array([(r0[1]-k.run(1,0,shp(k.t,Tp=TP+f*PO))[1])/c for f in F]);print('moved phases',mv.round(),'as good',(mv>=(r0[1]-r1[1])/c).sum())
    S=[]
    for p in np.exp(np.linspace(np.log(400),np.log(5000),30)):
        a,b=np.cos(2*np.pi*k.t/p),np.sin(2*np.pi*k.t/p);q=min((minimize(lambda x:k.fit(x[0],x[1]*a+x[2]*b)[0],[r1[0][0],*s],method='Nelder-Mead',options=dict(initial_simplex=np.array([[r1[0][0],*s]]*4)+np.vstack([0*np.eye(3)[0],np.eye(3)*[1.5,3,3]]),xatol=.05,fatol=.1,maxiter=200)) for s in((5,0),(-5,0))),key=lambda r:r.fun);S.append((p,(r0[1]-q.fun)/c,np.hypot(*q.x[1:])))
    S.sort(key=lambda a:-a[1]);print('free round wave',np.round(S[:7],1).tolist())
