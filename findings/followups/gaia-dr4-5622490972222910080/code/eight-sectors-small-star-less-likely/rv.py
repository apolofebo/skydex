"""Pull of the companion in the 39 Gaia visit velocities: phase fixed by the transits, unknown extra scatter. Controls: wrong phases. Then planet or red dwarf?"""
import pandas as pd,numpy as np,json
from scipy.stats import norm
F=json.load(open('fit.json'));P,T,k,ar,b=F['best'];d=pd.read_csv('rv.csv');t=d.t.values+2455197.5-2457000;v,e=d.v.values,d.e.values
K=np.arange(-60,60.1,.5);J=np.arange(0,40,1.)
def post(T0,v=v):
    s=-np.sin(2*np.pi*(t-T0)/P);L=np.zeros((len(K),len(J)))
    for j,x in enumerate(J):
        w=1/(e*e+x*x);S=w.sum()
        for i,q in enumerate(K):r=v-q*s;g=(w*r).sum()/S;L[i,j]=-.5*(w*(r-g)**2).sum()+.5*np.log(w).sum()-.5*np.log(S)
    p=np.exp(L-L.max()).sum(1);return p/p.sum()
p=post(T);c=np.cumsum(p);q=[float(np.interp(x,c,K)) for x in(.025,.16,.5,.84,.975)];pp=np.where(K>=0,p,0);cp=np.cumsum(pp)/pp.sum();up=[float(np.interp(x,cp,K)) for x in(.95,.997)]
ctl=np.array([(K*post(T+x)).sum() for x in np.linspace(.2,P-.2,40)]);sd=(q[3]-q[1])/2;print('K',np.round(q,1),'upper 95, 99.7 (K>0)',up,'wrong phases mean K sd',ctl.std())
def kms(m,M=1.70):return 28.4329*(m/ 9.5458e-4)*(M+m)**(-2/3)*(P/365.25)**(-1/3)/1e3
O=dict(K=q,upper=up,ctrl_sd=float(ctl.std()));print('mass for upper',[float(np.interp(u,[kms(m) for m in np.linspace(.01,1,500)],np.linspace(.01,1,500))) for u in up])
O['mass_upper']=[float(np.interp(u,[kms(m) for m in np.linspace(.01,1,500)],np.linspace(.01,1,500))) for u in up]
bh=pd.read_csv('bhac.csv');R=k*1.582;s=json.load(open('second_psf_1.2.json'));h,_=s['half'][:2];es=s['ctrl_sd'];print('radius %.3f Rsun = %.2f RJ'%(R,R*9.95),'second eclipse',h,es,'95%% below %.0f'%(h+1.645*es))
from mdwarf import B
m=float(np.interp(R,bh.radius,bh.mass));Tm=float(np.interp(m,bh.mass,bh.teff));O['dwarf']=dict(mass=m,teff=Tm,radius=R)
Teq=8000/ar**.5*(2/3)**.25
for Ts in(7650,8180):
    for lab,x in(('alone',Tm),('heated',(Tm**4+.7*Teq**4)**.25)):
        D=1e6*k*k*B(x)/B(Ts);z=(D-h)/es;kz=(kms(m)-0)/1;pk=np.interp(kms(m),K,p)/np.interp(0.1,K,p);ld=np.exp(-.5*z*z+.5*(h/es)**2);print('red dwarf',round(m,3),round(Tm),Ts,lab,'depth %.0f'%D,'sigma %.1f'%z,'K %.1f'%kms(m),'velocity odds planet:dwarf %.1f'%(1/pk),'light odds %.1f'%(1/ld),'both %.0f'%(1/pk/ld));O[f'{Ts}_{lab}']=dict(depth=D,sigma=z,K=kms(m),rv_odds=1/pk,light_odds=1/ld,both=1/pk/ld)
json.dump(O,open('rv.json','w'),indent=1,default=float)
