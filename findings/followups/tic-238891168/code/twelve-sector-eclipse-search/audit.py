"""TIC 238891168: independent eclipse search in all twelve TESS sectors, allowed-period scan with the measured eclipse
shapes, next-eclipse windows, and undiluted depths from a Gaia scene model. Run: python3 audit.py"""
from tesspix import *
from scipy.ndimage import median_filter
from scipy.optimize import curve_fit
from scipy.stats import norm
import datetime as dtm, json
TIC='238891168';RA,DEC=40.376281,-77.331787
def load(s):
    h=cutout(TIC,s,RA,DEC);d=h[1].data;w=WCS(h[2].header)
    x,y=w.all_world2pix(RA,DEC,0);t=d['TIME'];F=d['FLUX'].astype(float);q=d['QUALITY']
    return t,F,q,float(x),float(y)
def lc(s,r=1.6):
    t,F,q,x,y=load(s);yy,xx=np.mgrid[:F.shape[1],:F.shape[2]];R=np.hypot(xx-x,yy-y)
    med=np.nanmedian(F,0);ap=R<r;bgm=(R>3.5)&(med<np.nanpercentile(med,40))
    bg=np.nanmedian(F[:,bgm],1);f=np.nansum(F[:,ap],1)-bg*ap.sum()
    ok=np.isfinite(t)&np.isfinite(f)&(np.nansum(F[:,ap],1)!=0);t,f,q,bg=t[ok],f[ok],q[ok],bg[ok]
    ref=np.median(f[q==0]);dt=np.median(np.diff(t));k=int(1.5/dt)|1
    tr=median_filter(f,k,mode='nearest');return t,f/tr,q,bg,ref,(x,y)
for s in [1,2,13,27,28,66,67,68,93,94,95,96]:
    t,f,q,bg,ref,xy=lc(s);n=30/1440
    b=np.floor(t/n);u=np.unique(b);good=q==0
    T=[];Y=[];N=[];Q=[]
    for k in u:
        m=b==k;T.append(t[m].mean());Y.append(np.median(f[m]));N.append(m.sum());Q.append(good[m].mean())
    T,Y,Q=map(np.array,(T,Y,Q));sd=1.4826*np.median(abs(Y-np.median(Y)))
    g=np.diff(t);gi=np.where(g>.3)[0]
    # runs of >=4 consecutive 30-min bins (2h) below -8%
    lo=Y<0.92;runs=[];i=0
    while i<len(lo):
        if lo[i]:
            j=i
            while j+1<len(lo) and lo[j+1]:j+=1
            if j-i>=3:runs.append((round(T[i],2),round(T[j],2),round(1-Y[i:j+1].min(),3),round(Q[i:j+1].mean(),2)))
            i=j
        i+=1
    print(f'S{s} x,y=({xy[0]:.1f},{xy[1]:.1f}) flux={ref:.0f} span {t[0]:.2f}-{t[-1]:.2f} sd30={sd*100:.2f}% gaps',[(round(t[a],2),round(t[a+1],2)) for a in gi],'dips>8%:',runs)

L={s:lc(s) for s in [1,2,13,27,28,66,67,68,93,94,95,96]}
# trapezoid
def trap(t,t0,d,T,tau):
    x=abs(t-t0);return 1-d*np.clip((T/2-x)/tau,0,1)
fit={}
for s,c in ((13,1673.125),(68,3172.444)):
    t,f,q,*_=L[s];m=(abs(t-c)<.4)&(q==0)
    p,cv=curve_fit(trap,t[m],f[m]/np.median(f[m][abs(t[m]-c)>.15]),[c,.3,.17,.06]);fit[s]=p
    print('S',s,'t0 %.4f+-%.4f depth %.3f+-%.3f T14 %.2fh ingress %.2fh'%(p[0],cv[0,0]**.5,p[1],cv[1,1]**.5,p[2]*24,p[3]*24))
# period scan with template: chi2(eclipse)-chi2(flat) at each predicted epoch, all data inc. flagged-but-sane
tt=np.concatenate([L[s][0] for s in L]);ff=np.concatenate([L[s][1] for s in L]);qq=np.concatenate([L[s][2] for s in L])
sg=np.concatenate([np.full(len(L[s][0]),1.4826*np.median(abs(L[s][1]-np.median(L[s][1])))) for s in L])
ok=(qq==0);tt,ff,sg=tt[ok],ff[ok],sg[ok];o=np.argsort(tt);tt,ff,sg=tt[o],ff[o],sg[o]
sg=np.hypot(sg,.01)
def scan(P,sect=None):
    worst=0;who=None
    for s,p in fit.items():
        for k in range(int(np.floor((1325-p[0])/P)),int(np.ceil((3934-p[0])/P))+1):
            if k==0:continue
            c=p[0]+k*P;i,j=np.searchsorted(tt,[c-.12,c+.12])
            if j-i<3:continue
            x=tt[i:j];mod=trap(x,c,p[1],p[2],p[3]);g=sg[i:j]
            d=np.sum(((ff[i:j]-mod)/g)**2-((ff[i:j]-1)/g)**2)
            if d>worst:worst,who=d,(s,k,round(c,2))
    return worst,who
def windows(lo,hi,step=.002,th=25):
    Ps=np.arange(lo,hi,step);a=np.array([scan(P)[0]<th for P in Ps]);w=[];i=0
    while i<len(a):
        if a[i]:
            j=i
            while j+1<len(a) and a[j+1]:j+=1
            w.append((round(Ps[i],3),round(Ps[j],3)));i=j
        i+=1
    return w,a.mean()

w,_=windows(145,160);print('allowed periods, 145-160 d:',w)
wf,_=windows(152.70,152.86,.0005);lo,hi=wf[0];print('fine window %.4f-%.4f d'%(lo,hi))
prob={}
for nm,m,sd in (('DR3',152.361,.453),('DR4',152.953,.242)):
    prob[nm]=norm.cdf(hi,m,sd)-norm.cdf(lo,m,sd);print(f'share of the Gaia {nm} period distribution inside the window: {prob[nm]:.3f}')
iso=lambda b:(dtm.datetime(1970,1,1)+dtm.timedelta(days=float(b)+2457000-2440587.5)).strftime('%Y-%m-%d %H:%M')
for s,k in ((68,8),(13,19),(68,9),(13,20)):
    c=fit[s][0];print('eclipse like sector',s,'k',k,iso(c+k*lo),'to',iso(c+k*hi),'UTC (mid-eclipse)')
G=gaia(TIC,RA,DEC)
G['T']=Tm(np.array(G['g'],float),np.array(np.ma.filled(G['bp_rp'],np.nan),float))
G['sep']=np.hypot((G['ra']-RA)*np.cos(np.radians(DEC)),G['dec']-DEC)*3600;G.sort('sep')
print(G['source_id','sep','g','bp_rp','T'][:3])
R=10**(-.4*(G['T']-G['T'][0]));print('neighbour/target TESS flux at 12": %.3f'%R[1])
for s in (13,68):
    t,F,q,x0,y0=load(s);h=cutout(TIC,s,RA,DEC);w=WCS(h[2].header)
    dt=t-2015.5*0; yr=(t.mean()+2457000-2457389)/365.25
    ra=G['ra']+np.ma.filled(G['pmra'],0)*yr/3.6e6/np.cos(np.radians(DEC));de=G['dec']+np.ma.filled(G['pmdec'],0)*yr/3.6e6
    X,Y=w.all_world2pix(ra,de,0);c,d,T14,tau=fit[s]
    core=(abs(t-c)<.03)&(q==0);oot=(abs(t-c)>.15)&(abs(t-c)<.5)&(q==0)
    O=F[oot].mean(0);D=O-F[core].mean(0);keep=(R>.004)
    yy,xx=np.mgrid[:15,:15];wn=np.hypot(xx-x0,yy-y0)<4.5
    def sc(p):
        A,B,sg,dx,dy,b,bx,by=p
        m=b+bx*(xx-7)+by*(yy-7)
        for k in np.where(keep)[0]:
            fl=A*R[k] if k!=1 else B*A*R[1]
            m=m+fl*img(X[k]+dx,Y[k]+dy,sg)
        return m
    r=least_squares(lambda p:((sc(p)-O)[wn]),[400,1,.8,0,0,np.median(O),0,0]);p=r.x
    J=np.linalg.inv(r.jac.T@r.jac)*(r.fun**2).sum()/(wn.sum()-8)
    print(f'S{s} target flux {p[0]:.0f}+-{J[0,0]**.5:.0f} e/s; neighbour scale vs Gaia {p[1]:.2f}+-{J[1,1]**.5:.2f}; sigma {p[2]:.2f}px shift {p[3]:.2f},{p[4]:.2f} rms {np.std(r.fun):.1f}')
    for nm,B in (('free',None),('Gaia-fixed',1)):
        if B: 
            rr=least_squares(lambda u:((sc([u[0],1,*u[1:]])-O)[wn]),[400,.8,0,0,np.median(O),0,0]).x;A,sg,dx,dy=rr[:4]
        else: A,sg,dx,dy=p[0],p[2],p[3],p[4]
        q2=least_squares(lambda u:((u[0]*img(X[0]+dx+u[1],Y[0]+dy+u[2],sg)+u[3]-D)[wn]),[100,0,0,0]);
        Jc=np.linalg.inv(q2.jac.T@q2.jac)*(q2.fun**2).sum()/(wn.sum()-4)
        off=np.hypot(X[1]-X[0],Y[1]-Y[0])
        print('  ',nm,'dip flux %.0f+-%.0f -> undiluted depth %.3f; dip offset (%.2f,%.2f)+-%.2f px, neighbour is %.2f px away at (%.2f,%.2f)'%(q2.x[0],Jc[0,0]**.5,q2.x[0]/A,q2.x[1],q2.x[2],Jc[1,1]**.5,off,X[1]-X[0],Y[1]-Y[0]))

json.dump(dict(fit={k:list(map(float,v)) for k,v in fit.items()},window=[float(lo),float(hi)],gaia_share=prob),open('results.json','w'),indent=1,default=float)
rows=[]
for s in (13,68,93,94,95,96):
    t,f,q,bg,*_=L[s];m=(q==0)&(bg<np.quantile(bg,.93));T,Y,n=binn(t[m],f[m],1/24.);rows+=[f'{s},{a:.4f},{b:.4f}' for a,b,k in zip(T,Y,n) if k>=2]
open('hourly_flux.csv','w').write('sector,btjd,relative_flux\n'+'\n'.join(rows)+'\n')
