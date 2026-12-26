"""TESS difference photometry: is the transit there at the three predicted times? Same template at control times in the same sectors."""
import numpy as np,json
from scipy.optimize import least_squares
from tesspix import scene,img
from orbit import model,N,REF,TT,P0
RA,DE=30.56648946,60.69071063;p=np.array(json.load(open('orbit.json'))['best'])
P=P0+p[0]*1e-3;tc=TT+38*P0+p[1]-2457000
tt=np.linspace(-1.6,1.6,641);sec=tc+.5*P+2*p[5]/np.pi*P;T=1-model(p,'rp',tt+sec+2457000-REF)/p[13+5];T/=T.max();print('template: half-depth width',(T>.5).sum()*.005,'d')
tm=lambda u:np.interp(u,tt,T,left=0,right=0);out=[];O={}
for s in(18,58,85):
    t,F,X,Y,R,i0,G=scene('b',s,RA,DE);bg=np.median(F,(1,2));yy,xx=np.mgrid[:15,:15]
    b=np.floor(t/(1/12.));U=np.unique(b);n0=np.median(np.unique(b,return_counts=True)[1]);U=[u for u in U if (b==u).sum()>.5*n0];Z=np.array([np.median(F[b==u],0) if False else F[b==u].mean(0) for u in U]);tb=np.array([t[b==u].mean() for u in U]);bb=np.median(Z,(1,2))
    k=bb<600;Z,tb,bb=Z[k],tb[k],bb[k];med=np.median(Z[bb<np.percentile(bb,85)],0)
    O_=med-np.percentile(med,10);kk=[j for j in range(len(R)) if R[j]>.02 and -2<X[j]<17 and -2<Y[j]<17];w0=np.hypot(xx-7,yy-7)<5
    f=lambda q:((q[0]*sum(R[j]*img(X[j]+q[2],Y[j]+q[3],q[1]) for j in kk)+q[4]+q[5]*(xx-7)+q[6]*(yy-7)-med)/np.sqrt(np.maximum(med,20)))[w0]
    q=least_squares(f,[50,.7,0,0,np.percentile(med,10),0,0],bounds=([1,.4,-1,-1,-1e4,-1e3,-1e3],[1e4,1.2,1,1,1e5,1e3,1e3])).x;print(s,'flux e/s %.1f sigma %.2f shift %.2f %.2f'%tuple(q[:4]))
    w=np.hypot(xx-X[i0],yy-Y[i0])<3.2;gy,gx=np.gradient(med)
    j14=[j for j in range(len(R)) if j!=i0 and R[j]>.5 and np.hypot(X[j]-X[i0],Y[j]-Y[i0])<1][0]
    n=int(round((tb.mean()-sec)/P));c=sec+n*P
    def series(js):
        M=np.stack([img(X[j]+q[2],Y[j]+q[3],q[1]) for j in js]+[np.ones((15,15)),(xx-7)/7,(yy-7)/7,gx,gy],-1)[w];return np.linalg.lstsq(M,(Z-med)[:,w].T,rcond=None)[0]
    f1=series([i0])[0];f2=series([j14])[0];both=series([i0,j14])
    def dip(y,cc):
        u=tb-cc;m=abs(u)<2.6
        if (m&(abs(u)<.7)).sum()<12 or (m&(u<-.95)).sum()<3 or (m&(u>.95)).sum()<3:return None
        A=np.stack([-tm(u[m]),np.ones(m.sum()),u[m]],1);yy_=y[m];wt=np.ones(m.sum())
        for _ in range(5):
            x=np.linalg.lstsq(A*wt[:,None],yy_*wt,rcond=None)[0];r=yy_-A@x;sd=1.4826*np.median(abs(r));wt=1/np.sqrt(1+(r/(2*sd))**2)
        return x[0],sd*np.sqrt(np.linalg.inv(A.T@A)[0,0]),r.std()
    e=dip(f1,c);ctl=[(cc,dip(f1,cc)) for cc in np.arange(tb[0],tb[-1],.25) if abs(cc-c)>1.7];ctl=[(a,x[0]) for a,x in ctl if x]
    print('  n',n+.5,'centre',round(c,2),'dip e/s',e,'as neighbour',dip(f2,c),'jointly',dip(both[0],c),dip(both[1],c));v=np.array([x for _,x in ctl]);print('  controls',len(v),'std',v.std().round(2),'max',v.max().round(2),'share',e[0]/q[0] if e else None)
    O[s]=dict(n=n+.5,centre=c,flux=q[0],dip=e,controls=ctl);out+=[(s,a-c,y,y/q[0]) for a,y in zip(tb,f1)]
np.savetxt('tess.csv',np.array(out),'%.5g',',',header='sector,days,flux_eps,fraction',comments='');json.dump(O,open('tess.json','w'),indent=1,default=float)
