"""One pair of round stars, fixed sizes, slowly changing tilt: can it explain every depth and width in TESS and ZTF at once? Tilt is free in each TESS sector and each ZTF season."""
import numpy as np,pandas as pd,json
from scipy.optimize import least_squares
P=4.97319159;C=(.4442,.7466)
tn,tw=np.polynomial.legendre.leggauss(24)
def loss(z,k,u1,u2=.2):
    """light hidden from a disc of radius 1 by a dark disc of radius k at distance z; nodes follow the hidden region"""
    z=np.abs(z);lo=np.clip(np.abs(z-k),0,1);hi=np.clip(z+k,0,1);F=lambda r:(lambda m:np.pi*((1-u1-u2)*r*r+(u1+2*u2)*2/3*(1-m**3)-u2/2*(1-m**4)))(np.sqrt(np.clip(1-r*r,0,1)))
    c0=np.where(k>z,F(np.minimum(np.maximum(k-z,0),1)),0);h=((hi-lo)/2)[:,None];th=tn*np.pi/2;r=((hi+lo)/2)[:,None]+h*np.sin(th);c=(r*r+(z*z)[:,None]-k*k)/(2*r*np.maximum(z,1e-9)[:,None]);a=np.arccos(np.clip(c,-1,1));m=np.sqrt(np.clip(1-r*r,0,1))
    return (c0+np.where(hi>lo,(2*a*r*(1-u1*(1-m)-u2*(1-m)**2)*h*np.cos(th)*np.pi/2*tw).sum(1),0))/(np.pi*(1-u1/3-u2/6))
def light(x,h,p,cosi,b):   # x days from mid-eclipse; h=0 primary (star 1 hidden)
    s,k,ec,es=p[:4];r1=s/(1+k);r2=s-r1;e2=ec*ec+es*es;sg=1 if h==0 else -1;d=(1-e2)/(1+sg*es);v=2*np.pi/P*(1+sg*es)/np.sqrt(1-e2)   # distance and sideways speed (in a) at conjunction
    z=np.sqrt((d*cosi)**2+(v*x)**2);J=p[4+b];L2=J*k*k;return 1-(loss(z/r1,k,U[b])/(1+L2) if h==0 else L2*loss(z/r2,1/k,U[b])/(1+L2))
U=(.35,.3,.22)   # g, r, TESS edge darkening for hot stars
year=lambda t:2000+(t+2457000-2451545)/365.25
def load():
    d=pd.read_csv('tess.csv');ev=pd.read_csv('events.csv');T=[]
    for (s,h),q in ev.groupby(['sector','second']):
        X=[];Y=[]
        for _,r in q.iterrows():
            w=d[(d.sector==s)&(d.cycle==r.cycle)&(d.second==h)];x=w.btjd.values-r.btjd;o=abs(x)>.17;co=np.polyfit(x[o],w.change.values[o],2);X.append(x);Y.append(w.change.values-np.polyval(co,x))
        X=np.concatenate(X);Y=np.concatenate(Y);bn=np.floor(X/.008);xx=[];yy=[];ee=[]
        for u in np.unique(bn):
            k=bn==u
            if abs(X[k].mean())<.2:xx.append(X[k].mean());yy.append(np.median(Y[k]) if k.sum()>4 else Y[k].mean());ee.append(max(np.std(Y[k])/k.sum()**.5 if k.sum()>3 else 9,.0015 if k.sum()>3 else .003) if k.sum()>3 else .003)
        T.append(dict(s=int(s),h=int(h),t=q.btjd.mean(),x=np.array(xx),y=np.array(yy),e=np.array(ee),ex=1/48 if s<20 else 1/144))
    Z=[]
    for b,n in enumerate(('g','r')):
        z=pd.read_csv(f'ztf_{n}.csv');z=z[z.catflags==0];t=z.hjd.values-2457000;f=10**(-.4*(z.mag-z.groupby('oid').mag.transform('median'))).values;ph=t/P;yr=np.floor(year(t))
        inn=[abs((ph-c+.5)%1-.5)*P for c in C];out=(inn[0]>.22)&(inn[1]>.2)
        for o in np.unique(z.oid):
            for y in np.unique(yr):
                k=(z.oid.values==o)&(yr==y)
                if (k&out).sum()>4:f[k]/=np.median(f[k&out])
                else:f[k]=np.nan
        sd=1.4826*np.nanmedian(abs(f[out]-1))
        for h in(0,1):
            x=((ph-C[h]+.5)%1-.5)*P;w=(abs(x)<.17)&np.isfinite(f)
            for y in np.unique(yr[w]):
                k=w&(yr==y)
                if k.sum()>=3:Z.append(dict(b=b,h=h,yr=int(y),t=t[k].mean(),x=x[k],y=f[k],e=np.full(k.sum(),sd)))
    return T,Z
SEC=[14,15,41,55,75,81,82];YR=list(range(2018,2026))
# parameters: s,k,ecosw,esinw,Jg,Jr,Jt | tilt per sector (7) | tilt per ZTF year (8) | TESS depth scale per sector (7)
def res(p,T,Z,tie=.03):
    o=[]
    for q in T:
        j=SEC.index(q['s']);off=np.linspace(-.4,.4,5)*q['ex'];m=np.mean([light(q['x']+u,q['h'],p,p[7+j],2) for u in off],0);o.append((q['y']-p[22+j]*(m-1))/q['e']/2)
    for q in Z:o.append((q['y']-light(q['x'],q['h'],p,p[14+YR.index(q['yr'])],q['b']))/q['e'])
    return np.concatenate(o+[(p[22:]-1)/tie,[(p[2]-.5*np.pi*(-.1976+0)/1.)*0]])
def dphase(ec,es):   # exact spacing of the two eclipses
    e=np.hypot(ec,es);w=np.arctan2(es,ec);M=lambda f:(lambda E:E-e*np.sin(E))(2*np.arctan2((1-e)**.5*np.sin(f/2),(1+e)**.5*np.cos(f/2)));return ((M(-np.pi/2-w)-M(np.pi/2-w))/2/np.pi)%1
if __name__=='__main__':
    T,Z=load();print('TESS curves',len(T),'ZTF groups',len(Z),sum(len(q['x']) for q in Z))
    f=lambda p:np.r_[res(p,T,Z),(dphase(p[2],p[3])-.3024)/.0002];best=None
    for k in(.7,.85,1.,1.2):
        for es in(-.1,0,.15):
            p0=np.r_[.25,k,-.31,es,.8,.8,.8,np.linspace(.07,.15,7),np.linspace(.07,.16,8),np.ones(7)];lo=np.r_[.05,.3,-.6,-.6,.1,.1,.1,np.zeros(15),np.full(7,.7)];hi=np.r_[.6,3,0,.6,3,3,3,np.full(15,.4),np.full(7,1.3)]
            r=least_squares(f,p0,bounds=(lo,hi),loss='soft_l1',f_scale=2.5,x_scale=np.r_[.01,.05,.01,.02,.05,.05,.05,np.full(15,.01),np.full(7,.02)]);print(k,es,round(2*r.cost,1),r.x[:7].round(4),flush=True)
            if best is None or r.cost<best.cost:best=r
    p=best.x;n=len(best.fun);cv=np.linalg.pinv(best.jac.T@best.jac)*max(1,2*best.cost/(n-29));er=np.sqrt(np.diag(cv));print('n',n,'misfit',2*best.cost);print('pars',p[:7].round(4),er[:7].round(4));tT=[np.mean([q['t'] for q in T if q['s']==s]) for s in SEC];tZ=[np.mean([q['t'] for q in Z if q['yr']==y]) for y in YR]
    i=np.degrees(np.arccos(p[7:22]));ei=np.degrees(er[7:22]);
    for nm,t,a,b in zip(['S%d'%s for s in SEC]+YR,tT+tZ,i,ei):print(nm,'%.2f tilt %.2f+-%.2f'%(year(t),a,b))
    print('scales',p[22:].round(3));m=res(p,T,Z)
    json.dump(dict(p=p.tolist(),err=er.tolist(),t=tT+tZ,tilt=i.tolist(),tilt_err=ei.tolist(),misfit=2*best.cost,n=n,cov=cv[:22,:22].tolist()),open('tilt.json','w'),indent=1)
