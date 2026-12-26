"""Entry's own measure at every phase; model comparison at fixed noise; transit shape; mass from the tide; brightness needed for 685 ppm."""
import numpy as np,json,batman,emcee
from astropy.io import fits
from waves import P,T0,T14,W,dip,prep,phase,L
O={}
# 1. the entry's measure (1.5-day running biweight on raw flux, sectors 61 and 88; mean flux in a window minus the median elsewhere)
def bi(t,y,win=1.5,c=5.):
    o=np.empty(len(t))
    for i in range(len(t)):
        a,b=np.searchsorted(t,[t[i]-win/2,t[i]+win/2]);z=y[a:b];m=np.median(z)
        for _ in range(4):
            s=np.median(abs(z-m))+1e-12;u=(z-m)/c/s;w=(1-u*u)**2*(abs(u)<1);m=(w*z).sum()/w.sum()
        o[i]=m
    return o
def raw(s):
    d=fits.open(f'q{s}.fits')[1].data;t,f=d['TIME'].astype(float),d['SAP_FLUX'].astype(float);g=np.isfinite(t)&np.isfinite(f)&((d['QUALITY']&(1|2|4|8|16|32|128|2048|4096|16384))==0);return t[g],f[g]/np.median(f[g])
T,Y,S=[],[],[]
for s in(61,88):
    t,y=raw(s);k=np.ones(len(t),bool);seg=np.cumsum(np.r_[0,np.diff(t)>.5]);o=np.ones(len(t))
    for g in np.unique(seg):o[seg==g]=bi(t[seg==g],y[seg==g])
    y=y/o;m=1.4826*np.median(abs(y-1));q=(y<1+4*m)&(y>1-.02);T+=list(t[q]);Y+=list(y[q]);S+=[s]*q.sum()
T,Y,S=map(np.array,(T,Y,S));ph=phase(T);tr=abs((ph+.5)%1-.5)*P<.75*T14;R=[]
for c in np.arange(.1,.901,.01):
    i=abs((ph-c+.5)%1-.5)*P<=.45*T14;o=~tr&~i;R.append((c,1e6*(np.median(Y[o])-Y[i&~tr].mean())))
R=np.array(R);np.savetxt('entry_measure.csv',R,'%.3f',',',header='phase,depth_ppm',comments='');v=lambda c:float(np.interp(c,R[:,0],R[:,1]))
O['entry_measure']=dict(at_0563=v(.563),at_05=v(.5),at_025=v(.25),at_075=v(.75),deepest_phase=float(R[R[:,1].argmax(),0]),deepest=float(R[:,1].max()));print(O)
# 2. fixed mask and noise
Z=prep([8,34,61,88]);X={k:0 for k in('nothing','dip at 0.563','dip at 0.5','tide only','all four waves')};n=0;M={'nothing':[],'dip at 0.563':[lambda p:dip(p,.563)],'dip at 0.5':[lambda p:dip(p,.5)],'tide only':[W[3]],'all four waves':W}
for s,t,y,B,k in Z:
    A=np.c_[np.stack([c(phase(t)) for c in W],1),B];k=k.copy()
    for _ in range(5):
        q=np.linalg.lstsq(A[k],y[k],rcond=None)[0];r=y-A@q;sg=1.4826*np.median(abs(r[k]));k&=abs(r)<4*sg
    sg=r[k].std();n+=k.sum()
    M_=M
    for nm,cs in M.items():
        a=np.c_[tuple([c(phase(t))[:,None] for c in cs]+[B])];q=np.linalg.lstsq(a[k],y[k],rcond=None)[0];X[nm]+=float((((y-a@q)[k])**2).sum()/sg**2)
O['chi2_fixed']=dict(X,n=int(n));print(O['chi2_fixed'])   # each sector has its own wave heights here
# 3. transit shape, waves removed
w=json.load(open('waves.json'))['wave_3.0_all'];c=[w[a]*1e-6 for a in('sin1','cos1','sin2','cos2')];x=[];z=[]
for s in(61,88):
    t,y=raw(s);y=y/(1+sum(a*f(phase(t)) for a,f in zip(c,W)))
    for e in range(int((t[0]-T0)/P)-1,int((t[-1]-T0)/P)+2):
        u=t-T0-e*P;k=abs(u)<.3;o=k&(abs(u)>.085)
        if min((o&(u<0)).sum(),(o&(u>0)).sum())<50 or (k&~o).sum()<50:continue
        p=np.polyfit(u[o],y[o],2);x+=list(u[k]);z+=list(y[k]/np.polyval(p,u[k]))
x,z=np.array(x),np.array(z);b=np.arange(-.2,.2001,.005);B_=[]
for a in b:
    k=abs(x-a)<.0025;m=np.median(z[k]);q=z[k][abs(z[k]-m)<4*1.4826*np.median(abs(z[k]-m))];B_.append((x[k].mean(),q.mean(),q.std()/len(q)**.5))
B_=np.array(B_);pr=batman.TransitParams();pr.t0=0;pr.per=P;pr.ecc=0;pr.w=90;pr.limb_dark='quadratic';pr.fp=0
def mod(p):
    pr.t0,pr.rp,pr.a,pr.inc,pr.u=p[0],p[1],p[2],np.degrees(np.arccos(p[3]/p[2])),[p[4],.27];return batman.TransitModel(pr,B_[:,0],exp_time=.007,supersample_factor=5).light_curve(pr)
def lp(p):
    if not(abs(p[0])<.02 and .02<p[1]<.1 and 1.5<p[2]<12 and 0<=p[3]<1 and 0<p[4]<.7):return -np.inf
    return -.5*(((B_[:,1]-mod(p))/(B_[:,2]*SC))**2).sum()-.5*((p[4]-.22)/.08)**2
SC=1.;S_=emcee.EnsembleSampler(30,5,lp);p0=np.array([0,.056,4.,.5,.22]);S_.run_mcmc(p0+rngs*np.array([1e-3,1e-3,.1,.05,.02]) if (rngs:=np.random.default_rng(2).normal(size=(30,5))) is not None else 0,3000);f=S_.get_chain(discard=1000,flat=True);bp=f[S_.get_log_prob(discard=1000,flat=True).argmax()];c2=(((B_[:,1]-mod(bp))/B_[:,2])**2).mean();SC=max(1,c2**.5);S_=emcee.EnsembleSampler(30,5,lp);S_.run_mcmc(bp+.3*rngs*np.array([1e-3,1e-3,.1,.05,.02]),6000);f=S_.get_chain(discard=1500,thin=10,flat=True)
O['transit']={k:np.percentile(f[:,i],[2.5,16,50,84,97.5]).tolist() for i,k in enumerate(('t0','k','a_over_R','b','u1'))};O['transit']['chi2_red']=c2;print(O['transit'])
# 4. mass from the tide
rng=np.random.default_rng(5);N=100000;G,MS,RS=6.674e-8,1.98841e33,6.957e10;MJ=954.6e-6
M1=rng.normal(1.465,.08,N);R1=rng.normal(1.90,.06,N);amp=rng.normal(-w['cos2'],w['control_rms'][3],N)*1e-6;al=rng.normal(1.13,.11,N)
aR=(G*MS*M1*1.04*(P*86400)**2/4/np.pi**2)**(1/3)/RS/R1
for nm,ar in(('gaia_radius',aR),('transit_shape',rng.choice(f[:,2],N))):
    b=rng.choice(f[:,3],N);q=amp/(al*ar**-3.*(1-(b/ar)**2));O['tide_mass_MJ_'+nm]=np.percentile(q*M1/MJ,[2.5,16,50,84,97.5]).tolist();O['a_over_R_'+nm]=np.percentile(ar,[16,50,84]).tolist();print(nm,O['tide_mass_MJ_'+nm],O['a_over_R_'+nm])
# 5. brightness temperature
from scipy.optimize import brentq
l=np.linspace(600,1000,300);Bn=lambda T:(1/l**4/(np.exp(1.4388e7/l/T)-1)).sum();k2=.0558**2;Ts=6632
O['T_for_685ppm']=brentq(lambda T:k2*Bn(T)/Bn(Ts)-685e-6,1500,6000);Td=Ts*np.median(aR)**-.5*(2/3)**.25;O['hottest_dayside_K']=Td;O['its_depth_ppm']=1e6*k2*Bn(Td)/Bn(Ts)
xx=1.4388e7/800/Ts;O['expected_boosting_ppm']=1e6*xx*np.exp(xx)/(np.exp(xx)-1)*7.44/299792;print({k:O[k] for k in list(O)[-4:]})
json.dump(O,open('extra.json','w'),indent=1,default=float)
