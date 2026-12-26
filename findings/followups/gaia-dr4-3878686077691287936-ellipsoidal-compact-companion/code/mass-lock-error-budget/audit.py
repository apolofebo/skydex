"""TIC 377169173: orbit from the Gaia visit velocities, TESS brightness wave per sector, Doppler boosting, and a search for eclipses. Run after get.py."""
import numpy as np,json
from scipy.optimize import least_squares
rng=np.random.default_rng(4);O={};OFF=2455197.5-2457000   # Gaia time -> BTJD
R=np.array([[float(a) for a in l.split(',')[:3]] for l in open('rv.csv').read().splitlines()[1:] if l.endswith('True')]);t,v,e=R.T;e=np.hypot(e,.5);tm=t.mean()
def circ(p,t):return p[3]-p[2]*np.sin(2*np.pi*(t-tm-p[1])/p[0])     # p[1]: companion in front (velocity falling through the mean)
P=np.arange(.5,3,2e-5);c=[]
for q in P:
    a=2*np.pi*(t-tm)/q;X=np.c_[np.ones(len(t)),np.sin(a),np.cos(a)]/e[:,None];r=np.linalg.lstsq(X,v/e,rcond=None);c.append(r[1][0])
P0=P[np.argmin(c)];b=min((least_squares(lambda p:(circ(p,t)-v)/e,[P0,x*P0,140,0],x_scale=[1e-4,.05,5,5]) for x in(0,.25,.5,.75)),key=lambda r:r.cost if r.x[2]>0 else 1e9);j=0
for _ in range(30):
    z=v-circ(b.x,t);j=np.sqrt(max(0,j*j+(np.mean(z*z/(e*e+j*j))*len(t)/(len(t)-5)-1)*np.median(e*e+j*j)));b=least_squares(lambda p:(circ(p,t)-v)/np.hypot(e,j),b.x,x_scale=[1e-4,.05,5,5])
cov=np.linalg.inv(b.jac.T@b.jac);er=np.sqrt(np.diag(cov));Pb,ph0,K,g=b.x;T0=tm+ph0+OFF
O['orbit']=dict(P=Pb,P_err=er[0],K=K,K_err=er[2],T0_BTJD=T0,T0_err=er[1],jitter=j,n=len(t));print(O['orbit'])
eph=lambda E:np.sqrt(er[1]**2+(E*er[0])**2+2*E*cov[0,1])
SEC=(45,46,72,1751);D={}
for s in SEC:
    z=np.load(f's{s}.npz');tt=z['t'];bg=z['bg'];keep=bg<np.quantile(bg,.93);seg=np.cumsum(np.r_[0,np.diff(tt)>.3]);ok=np.zeros(len(tt),bool)
    for u in np.unique(seg):
        w=np.where(seg==u)[0]
        if tt[w[-1]]-tt[w[0]]>2:ok[w]=(tt[w]>tt[w[0]]+.25)&(tt[w]<tt[w[-1]]-.1)
    keep&=ok;D[s]={k:z[k][keep] for k in('t','psf','ap1_6','ap2_3')};D[s]['seg']=seg[keep]
def harm(s,key,nh=3,trend=2.2,shift=0.):
    """harmonics of the orbit plus one cubic per ~2.2-d stretch of slow trend (piecewise-linear knots), fluxes in mmag-like units"""
    d=D[s];x,y=d['t'],d[key]/np.median(d[key]);h=2*np.pi*(x-T0-shift)/Pb;C=[f(n*h) for n in range(1,nh+1) for f in(np.cos,np.sin)]
    for u in np.unique(d['seg']):
        w=d['seg']==u;k=np.linspace(x[w].min(),x[w].max(),max(2,int(np.ptp(x[w])/trend)+1))
        for i in range(len(k)):q=np.zeros(len(k));q[i]=1;C.append(np.where(w,np.interp(x,k,q),0))
    A=np.array(C).T;g=np.ones(len(x),bool)
    for _ in range(5):p=np.linalg.lstsq(A[g],y[g],rcond=None)[0];r=y-A@p;g=abs(r)<4*1.4826*np.median(abs(r[g]))
    return p[:2*nh],r,g,x,y,A,p
O['sectors']={}
for s in SEC:
    row={}
    for key in('psf','ap1_6','ap2_3'):
        p,r,g,x,*_=harm(s,key);row[key]=dict(cos1=1e3*p[0],sin1=1e3*p[1],cos2=1e3*p[2],sin2=1e3*p[3],amp2=1e3*np.hypot(p[2],p[3]),cos3=1e3*p[4],sin3=1e3*p[5],rms=1e3*np.std(r[g]))
    E=round((x.mean()-T0)/Pb);row['phase_err']=eph(E)/Pb;row['n']=len(x);O['sectors'][s]=row;q=row['ap1_6'];print(s,len(x),'phase err %.4f'%row['phase_err'],{k:round(a,2) for k,a in q.items()},'| amp2 psf/ap2.3 %.2f %.2f'%(row['psf']['amp2'],row['ap2_3']['amp2']))
Q={k:np.array([O['sectors'][s]['ap1_6'][k] for s in SEC]) for k in('cos1','sin1','cos2','sin2')};O['mean']={k:(a.mean(),a.std(ddof=1)/len(a)**.5) for k,a in Q.items()};print('mean of sectors',{k:np.round(a,2) for k,a in O['mean'].items()})
# Doppler boosting: companion in front at phase 0, star approaching after it?  v = -K sin(phase): approaching (brighter) at +0.25 -> +sin1
x_=14388/.79/6619;O['boost_expected_ppt']=1e3*x_*np.exp(x_)/(np.exp(x_)-1)*K/299792.458;print('boosting expected (sin1, ppt)',O['boost_expected_ppt'])
# ---- eclipse search: local smooth curve (cubic) + trapezoid in windows of +/-0.17 in phase, all orbits
HM={}
def resid(s,key):
    """light with the fitted wave and slow trend divided out; the fit sees no eclipse term, and injections go in afterwards, so the loss is checked separately"""
    if (s,key) not in HM:
        p,r,g,x,y,A,q=harm(s,key,4,1.1);HM[s,key]=(x,y/(A@q))
    return HM[s,key]
def ecl(ph,key='ap1_6',T14=.07,inj=0.,ret=False):
    """T14 in phase units"""
    out=[]
    for s in SEC:
        x,y=resid(s,key)
        for E in range(int((x[0]-T0)/Pb)-1,int((x[-1]-T0)/Pb)+2):
            u=(x-T0)/Pb-E-ph;w=abs(u)<.16;tr=np.clip((T14/2-abs(u))/(.15*T14),0,1)
            if (w&(tr>0)).sum()<.75*T14*Pb/np.median(np.diff(x)) or min((w&(u<-T14/2)).sum(),(w&(u>T14/2)).sum())<.6*(.16-T14/2)*Pb/np.median(np.diff(x)):continue
            yy=y[w]*(1-inj*tr[w]);A=np.c_[np.ones(w.sum()),u[w],u[w]**2,u[w]**3,-tr[w]];g=np.ones(w.sum(),bool)
            for _ in range(3):p=np.linalg.lstsq(A[g],yy[g],rcond=None)[0];r=yy-A@p;g=abs(r)<4.5*1.4826*np.median(abs(r[g]))
            c=np.linalg.inv(A[g].T@A[g]);out.append((s,E,p[4]/p[0],np.std(r[g])*c[4,4]**.5))
    a=np.array(out)
    if ret:return a
    med=np.median(a[:,2]);sd=1.4826*np.median(abs(a[:,2]-med));k=abs(a[:,2]-med)<4*sd;return a[k,2].mean(),a[k,2].std(ddof=1)/k.sum()**.5,int(k.sum())
O['eclipse']={}
for T14 in(.07,.05,.033):
    G=np.arange(0,1,.02);C=np.array([ecl(p,T14=T14)[:2] for p in G]);h=(abs(G-.5)>.09)&(G>.09)&(G<.91);a,b=ecl(.5,T14=T14),ecl(0.,T14=T14);i=ecl(.5,T14=T14,inj=.002)
    O['eclipse'][str(T14)]=dict(hours=T14*Pb*24,companion_behind=(1e6*a[0],1e6*a[1],a[2]),companion_in_front=(1e6*b[0],1e6*b[1],b[2]),controls_scatter=1e6*C[h,0].std(),controls_mean=1e6*C[h,0].mean(),controls_max=1e6*abs(C[h,0]).max(),n_controls=int(h.sum()),injected_2000ppm=1e6*(i[0]-a[0]),curve=[(round(float(p),2),1e6*c[0]) for p,c in zip(G,C)]);print(T14,{k:(np.round(z,0) if k!='curve' else '') for k,z in O['eclipse'][str(T14)].items()})
    for key in('psf','ap2_3'):print('   ',key,np.round(1e6*np.array(ecl(.5,key,T14)[:2])),np.round(1e6*np.array(ecl(0.,key,T14)[:2])))
# full-chain injection: an eclipse put in before the wave is fitted
import copy;keepD,D0=HM.copy(),copy.deepcopy(D);HM.clear()
for s in SEC:
    u=((D[s]['t']-T0)/Pb)%1-.5;tr=np.clip((.07/2-abs(u))/(.15*.07),0,1)
    D[s]['ap1_6']=D[s]['ap1_6']*(1-.002*tr)
f=ecl(.5)[0]*1e6;HM.clear();HM.update(keepD);O['eclipse']['full_chain_injection_2000ppm_recovered']=f-O['eclipse']['0.07']['companion_behind'][0];print('full-chain injection of 2000 ppm recovers',O['eclipse']['full_chain_injection_2000ppm_recovered'])
json.dump(O,open('results.json','w'),indent=1,default=float)
