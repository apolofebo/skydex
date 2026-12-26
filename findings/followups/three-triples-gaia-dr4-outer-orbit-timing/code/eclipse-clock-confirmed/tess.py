"""Eclipse-clock readings from TESS cutouts: one harmonic template per star, one time shift per sector (and per chunk)."""
import numpy as np,glob,re,sys,pandas as pd,json
from scipy.optimize import least_squares
C=pd.concat([pd.read_csv(d+'/catalog.csv') for d in('three-triples','three-more-triples')]).set_index('tic')
E=pd.concat([pd.read_csv(d+'/eclipse_times.csv') for d in('three-triples','three-more-triples')])
def lc(tic,k,ap=1.5):
    a=np.load(f'{tic}/s{k}.npz');t,F,q=a['t'],a['F'],a['q'];g=np.isfinite(t)&(q==0)&(np.nansum(F,(1,2))!=0)&(t>0);t,F=t[g],F[g]
    m=np.nanmedian(F,0);y,x=np.indices(m.shape);r=np.hypot(x-7,y-7);A=r<=ap;B=(m<np.percentile(m,30))&(r>3);b=np.nanmedian(F[:,B],1);f=np.nansum(F[:,A],1)-b*A.sum()
    ok=np.isfinite(f)&(abs(b-np.median(b))<8*1.4826*np.median(abs(b-np.median(b)))+30);t,f=t[ok],f[ok]
    dt=np.median(np.diff(t));n=max(1,round(1/144/dt))          # average to 10 minutes
    if n>1:
        g=np.floor(t/(n*dt)).astype(int);u,i,c=np.unique(g,return_inverse=True,return_counts=True);t=np.bincount(i,t)/c;f=np.bincount(i,f)/c;t,f=t[c>=n/2],f[c>=n/2]
    return t,f/np.median(f),max(dt,n*dt)
def design(t,P,H):
    a=2*np.pi*np.outer(t/P,np.arange(1,H+1));return np.cos(a),np.sin(a)
def smear(P,H,d):return np.sinc(np.arange(1,H+1)*d/P)
def trend(t,w=3.):
    """slow baseline: straight line in every stretch of <=w days (split at gaps)"""
    g=np.r_[0,np.cumsum(np.diff(t)>.5)];c=[]
    for k in np.unique(g):
        i=g==k;a,b=t[i].min(),t[i].max();n=max(1,round((b-a)/w))
        for j in range(n):
            q=i&(t>=a+(b-a)*j/n)&((t<a+(b-a)*(j+1)/n)|(j==n-1))
            if q.sum()>3:c+=[q*1.,q*(t-t[q].mean())]
    return np.array(c).T
def template(tic,ks,H=16,sh=None):
    """harmonics from sectors ks, each already shifted by sh[k]"""
    P=C.loc[tic].eclipse_period_d;R=[];Y=[]
    for k in ks:
        t,f,d=lc(tic,k);c,s=design(t-T0[tic]-(sh or{}).get(k,0),PI[tic],H);w=smear(P,H,d);B=np.hstack([c*w,s*w]);T=trend(t)
        Q,_=np.linalg.qr(T);B=B-Q@(Q.T@B);y=f-Q@(Q.T@f);z=(sh or{}).get(('a',k),1.);R.append(B*z);Y.append(y)
    B=np.vstack(R);y=np.concatenate(Y);w=np.ones(len(y))
    for _ in range(8):
        q=np.linalg.lstsq(B*w[:,None],y*w,rcond=None)[0];r=y-B@q;s=1.4826*np.median(abs(r));w=(abs(r)<4*s)*1.
    return q
def shift(tic,k,q,rng=None,ap=1.5,g0=0.):
    H=len(q)//2;P=PI[tic];t,f,d=lc(tic,k,ap)
    if rng:i=(t>=rng[0])&(t<rng[1]);t,f=t[i],f[i]
    if len(t)<40:return None
    w=smear(P,H,d);T=trend(t);Q,_=np.linalg.qr(T);y=f-Q@(Q.T@f)
    def mod(x):c,s=design(t-T0[tic]-x[0],P,H);m=(c*w)@q[:H]+(s*w)@q[H:];return x[1]*(m-Q@(Q.T@m))
    W=np.ones(len(t));best=None
    for a in g0+np.arange(-.03,.031,.01):
        r=least_squares(lambda x:y-mod(x),[a,1.],x_scale=[.002,.1],loss='soft_l1',f_scale=.003)
        if best is None or r.cost<best.cost:best=r
    x=best.x
    for _ in range(3):
        r=y-mod(x);s=1.4826*np.median(abs(r-np.median(r)));W=(abs(r)<4*s)*1.;o=least_squares(lambda x:(y-mod(x))*W/s,x,x_scale=[.002,.1]);x=o.x
    J=np.linalg.inv(o.jac.T@o.jac);return x[0],J[0,0]**.5,x[1],t.mean(),s,len(t)
def tmid(tic,q):
    """time of primary minimum of the template relative to T0 (centre of the deepest dip)"""
    H=len(q)//2;P=PI[tic];x=np.linspace(-P/2,P/2,20001);c,s=design(x,P,H);m=c@q[:H]+s@q[H:];i=m.argmin()
    lv=m.min()+.5*(np.median(m)-m.min());a=i
    while m[a]<lv:a-=1
    b=i
    while m[b%len(m)]<lv:b+=1
    return (x[a]+x[b%len(m)])/2,m.min(),x[a]-x[b%len(m)]
PI,T0={},{}
for tic in C.index:
    e=E[(E.tic==tic)&(E.eclipse_type=='primary')];P=C.loc[tic].eclipse_period_d;t=e.time_btjd.values;n=np.round((t-t[0])/P);a=np.polyfit(n,t,1);PI[tic],T0[tic]=a
    e2=np.round((t-a[1])/a[0]);PI[tic],T0[tic]=np.polyfit(e2,t,1)
if __name__=='__main__':
    O=[]
    for tic in C.index:
        S=sorted(int(re.findall(r's(\d+)\.npz',f)[0]) for f in glob.glob(f'{tic}/s*.npz'));sh={}
        for it in range(4):
            q=template(tic,S,sh=sh);R={k:shift(tic,k,q,g0=sh.get(k,0)) for k in S}
            for k in S:sh[k]=R[k][0];sh['a',k]=R[k][2]
        tm,dp,_=tmid(tic,q);e=E[(E.tic==tic)&(E.eclipse_type=='primary')]
        print(tic,'P %.7f T0 %.5f'%(PI[tic],T0[tic]),'dip %.4f mid %.5f'%(dp,tm))
        for k in S:
            x=R[k];t,f,d=lc(tic,k);i=(e.time_btjd>t[0]-1)&(e.time_btjd<t[-1]+1);v=e[i].time_btjd.values;oc=(v-T0[tic]+PI[tic]/2)%PI[tic]-PI[tic]/2
            h=[shift(tic,k,q,(a,b),g0=x[0]) for a,b in zip(np.linspace(t[0],t[-1]+1e-6,5)[:-1],np.linspace(t[0],t[-1]+1e-6,5)[1:])];h=[y for y in h if y];hs=np.array([y[0] for y in h])
            x2=shift(tic,k,q,ap=2.3,g0=x[0]);se=max(x[1],np.std(hs,ddof=1)/len(hs)**.5)
            O.append(dict(tic=tic,sector=k,btjd=x[3],oc_min=(x[0]+tm)*1440,err=se*1440,ferr=x[1]*1440,scale=x[2],rms=x[4],wide=(x2[0]+tm)*1440,entry=oc.mean()*1440 if len(v) else np.nan,n_entry=len(v)));o=O[-1]
            print('  S%d %.1f oc %.2f+-%.2f (formal %.2f) wide %.2f scale %.3f rms %.4f | entry %.2f n=%d | quarters'%(k,x[3],o['oc_min'],o['err'],o['ferr'],o['wide'],x[2],x[4],o['entry'],len(v)),((hs+tm)*1440).round(1),flush=True)
    pd.DataFrame(O).to_csv('tess_times.csv',index=False)
