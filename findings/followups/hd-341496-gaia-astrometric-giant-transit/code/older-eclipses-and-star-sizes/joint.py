"""Joint fit: Gaia velocities, TESS transit, Gaia brightness (transit and eclipse), optionally ASAS and the Gaia inclination."""
import numpy as np,pandas as pd,batman,emcee,sys,json
from scipy.optimize import least_squares
from tess import lc
G_=6.674e-11;Ms=1.98841e30;Rs=6.957e8
d=pd.read_csv('rv.csv');d=d[d.valid.astype(str).str.lower()=='true'];tv=d.t.values;vv=d.v.values;ev=d.e.values
if tv.min()>1500 and tv.max()<4200:tv=tv+2455197.5-2457000   # Gaia days since 2010
t,f,b=lc(80,3);k=(t>3480.3)&(t<3484.2);t,f=t[k],f[k];B=np.arange(3480.3,3484.2,.08);j=np.digitize(t,B);tt=np.array([t[j==i].mean() for i in set(j)]);ft=np.array([np.median(f[j==i]) for i in set(j)]);o=np.argsort(tt);tt,ft=tt[o],ft[o]/ft.max()
g=pd.read_csv('gphot.csv');g=g[g.f.notna()&(g.e/g.f<.002)];tg=g.t.values+2455197.5-2457000;mg=g.f.values/np.median(g.f)
R=[]
for l in open('asas.txt'):
    if l.startswith('#dataset'):ds=l
    if l[0]=='#' or not l.strip():continue
    x=l.split()
    if x[11] in'AB':R.append((float(x[0])-7000,float(x[5]),ds))
ta=np.array([r[0] for r in R]);ma=np.array([r[1] for r in R]);dd=np.array([r[2] for r in R])
for q in set(dd):ma[dd==q]-=np.median(ma[dd==q])
SA=1.4826*np.median(abs(ma));gd=abs(ma)<6*SA;ta,ma=ta[gd],ma[gd]
def kep(M,e):
    M=np.mod(M,2*np.pi);E=M+e*np.sin(M)
    for _ in range(30):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def tper(P,tc,e,w):
    F=np.pi/2-w;E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(F/2));return tc-P*(E-e*np.sin(E))/2/np.pi
def tocc(P,tc,e,w):
    F=1.5*np.pi-w;E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(F/2));return (tper(P,tc,e,w)+P*(E-e*np.sin(E))/2/np.pi)
def vel(t,P,tc,e,w,K,g):E=kep(2*np.pi*(t-tper(P,tc,e,w))/P,e);F=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return g+K*(np.cos(F+w)+e*np.cos(w))
def light(t,P,tc,e,w,b,ra,k,F,u):
    """ra=R1/a, b=impact at transit; F=companion light/giant light"""
    c=b*ra*(1+e*np.sin(w))/(1-e*e)
    if c>=1:return np.ones(len(t))
    p=batman.TransitParams();p.t0=tc;p.per=P;p.rp=k;p.a=1/ra;p.inc=np.degrees(np.arccos(c));p.ecc=e;p.w=np.degrees(w);p.u=u;p.limb_dark='quadratic';p.fp=F;p.t_secondary=tocc(P,tc,e,w)
    q=(t-tc+P/2)%P-P/2;q2=(t-p.t_secondary+P/2)%P-P/2;y=np.ones(len(t));n=abs(q)<4
    if n.any():y[n]=(batman.TransitModel(p,t[n]).light_curve(p)+F)/(1+F)
    n=abs(q2)<4
    if n.any():
        # companion's disc hidden by the giant, uniform disc
        E=kep(2*np.pi*(t[n]-tper(P,tc,e,w))/P,e);v=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));r=(1-e*np.cos(E))/ra;s=r*np.sqrt(1-(np.sin(v+w)*np.sin(np.arccos(c)))**2)
        def cov(x):
            if x>=1+k:return 0.
            if x<=1-k:return 1.
            A=k*k*np.arccos((x*x+k*k-1)/2/x/k)+np.arccos((x*x+1-k*k)/2/x)-.5*np.sqrt((-x+k+1)*(x+k-1)*(x-k+1)*(x+k+1));return A/np.pi/k/k
        y[n]=(1+F*(1-np.array([cov(x) for x in s])))/(1+F)
    return y
UT,UG,UV=[.42,.22],[.55,.20],[.68,.12]
N=['P','tc','e','w','K','g','b','ra','k','FT','FG','lj','c0','c1','c2']
def parts(x):
    P,tc,e,w,K,ga,b,ra,k,FT,FG,lj,c0,c1,c2=x;s=tt-3482.3
    return (vv-vel(tv,P,tc,e,w,K,ga))/np.hypot(ev,np.exp(lj)),(ft-light(tt,P,tc,e,w,b,ra,k,FT,UT)*(c0+c1*s+c2*s*s))/.0008,(mg-light(tg,P,tc,e,w,b,ra,k,FG,UG))/.0016
def lasas(x):
    m=-2.5*np.log10(light(ta,*x[:4],x[6],x[7],x[8],x[10]*1.12,UV));z=(ma-m)/SA;return np.log(.95*np.exp(-z*z/2)+.05*np.exp(-z*z/2/25)/5).sum()
def lp(x,mode='all'):
    P,tc,e,w,K,ga,b,ra,k,FT,FG,lj=x[:12]
    if not(0<e<.9 and 0<=b<1.3 and .005<ra<.1 and .02<k<.6 and 0<FT<.5 and 0<FG<.5 and -5<lj<2 and 262<P<265):return -np.inf
    r,a,h=parts(x);L=-.5*((FT/FG-.93)/.05)**2-.5*(r@r)-len(r)*0-np.log(np.hypot(ev,np.exp(lj))).sum()-.5*(a@a)
    h=h if 'nogaia' not in mode else h[:0];L+=np.log(.97*np.exp(-h*h/2)+.03*np.exp(-h*h/2/100)/10).sum()
    if 'asas' in mode:L+=lasas(x)
    return L
if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'base';rng=np.random.default_rng(4);print(len(tv),len(tt),len(tg),len(ta),'ASAS scatter %.4f'%SA)
    x0=np.array([263.55,3482.31,.3245,np.radians(55.7),19.4,-21.65,.3,.028,.147,.045,.042,-1.5,1.,0,0]);S=np.array([.03,.02,.002,.008,.06,.03,.2,.001,.003,.004,.002,.2,.001,.001,.001])
    z=least_squares(lambda x:np.concatenate([q if i<1 else np.clip(q,-6,6) for i,q in enumerate(parts(x))]+[[(x[9]/x[10]-.93)/.05]]),x0,x_scale=S,bounds=(x0-np.array([1,.5,.1,.3,3,2,.3,.015,.08,.044,.041,.01,.05,.05,.05]),x0+np.array([1,.5,.1,.3,3,2,.7,.03,.1,.1,.1,.01,.05,.05,.05])));print(dict(zip(N,z.x.round(4))));r,a,h=parts(z.x);print('RV rms',np.std(r*np.hypot(ev,np.exp(z.x[11]))),'tess rms',np.std(a)*.0008)
    W=40;p0=z.x+S*.3*rng.normal(size=(W,15));p0[:,6]=abs(p0[:,6]);s=emcee.EnsembleSampler(W,15,lp,args=(mode,),moves=[(emcee.moves.DEMove(),.8),(emcee.moves.DESnookerMove(),.2)]);s.run_mcmc(p0,int(sys.argv[2]) if len(sys.argv)>2 else 3000);C=s.get_chain(discard=s.iteration//3,flat=True,thin=5);np.save(f'ch_{mode}.npy',C)
    for i,n in enumerate(N):print(n,np.percentile(C[:,i],[16,50,84]).round(5))
    to=np.array([tocc(*c[:4]) for c in C[::20]]);P=C[::20,0];to-=np.round((to-1801)/P)*P;print('eclipse middle (Gaia one)',np.percentile(to,[2.5,50,97.5]).round(3),'data 1801.287');print('ASAS lnL model minus flat',np.percentile([lasas(c)-np.log(.95*np.exp(-(ma/SA)**2/2)+.05*np.exp(-(ma/SA)**2/50)/5).sum() for c in C[::60]],[2.5,50,97.5]))
