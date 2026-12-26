"""Joint fit: two TESS eclipses, 34 Gaia velocities, ZTF clock. No mass-radius relation is assumed.
Outputs the orbit, companion gravity (needs no stellar model), and masses for two choices of the bright star's mass."""
import numpy as np,pandas as pd,json,batman,emcee,sys
from ephem import X,Y,T0
P0=16.6546;E=json.load(open('ephem.json'));G,MS,RS=6.674e-8,1.98841e33,6.957e10;rng=np.random.default_rng(3)
d=pd.read_csv('rv.csv');tv=d.t.values+2455197.5-T0;v,ev=d.v.values,d.e.values
def kep(M,ec):
    M=(M+np.pi)%(2*np.pi)-np.pi;Q=M+ec*np.sin(M)
    for _ in range(25):Q=Q-(Q-ec*np.sin(Q)-M)/(1-ec*np.cos(Q))
    return 2*np.arctan2((1+ec)**.5*np.sin(Q/2),(1-ec)**.5*np.cos(Q/2))
def M0(ec,w):f=np.pi/2-w;Q=2*np.arctan2((1-ec)**.5*np.sin(f/2),(1+ec)**.5*np.cos(f/2));return Q-ec*np.sin(Q)
def rv(t,P,tc,K,g,h,k):ec=np.hypot(h,k);w=np.arctan2(k,h);return g+K*(np.cos(kep(2*np.pi*(t-tc)/P+M0(ec,w),ec)+w)+h)
def sec_phase(h,k):   # time of the second eclipse after the first, in cycles
    ec=np.hypot(h,k);w=np.arctan2(k,h);f=-np.pi/2-w;Q=2*np.arctan2((1-ec)**.5*np.sin(f/2),(1+ec)**.5*np.cos(f/2));return ((Q-ec*np.sin(Q)-M0(ec,w))/2/np.pi)%1
pr=batman.TransitParams();pr.limb_dark='quadratic';pr.fp=0;pr.t0=0
N=['dT','P','K','gamma','h','k','r','b','lnaR','u1','lnj']
SG=.0013
def lc(p,x):
    dT,P,K,g,h,k,r,b,la,u,_=p;ec=np.hypot(h,k);aR=np.exp(la);ci=b/aR*(1+k)/(1-ec*ec)      # k = e sin(omega) of the bright star, companion in front at f = 90 deg - omega
    if not 0<=ci<.3:return None
    pr.per,pr.rp,pr.a,pr.inc,pr.ecc,pr.w,pr.u=P,r,aR,np.degrees(np.arccos(ci)),ec,np.degrees(np.arctan2(k,h)),[u,.28];return batman.TransitModel(pr,x,exp_time=600/86400,supersample_factor=5).light_curve(pr)
def lp(p,rvon=True,lcon=True):
    dT,P,K,g,h,k,r,b,la,u,lj=p;ec=np.hypot(h,k)
    if ec>.85 or not(.1<r<.6 and 0<=b<1+r and 1<la<5 and 0<u<.9 and K>0 and -5<lj<2.5):return -np.inf
    L=-.5*((P-P0)/.00013)**2-.5*((u-.29)/.08)**2-.5*((dT)/.002)**2
    if lcon:
        for i in(0,1):
            m=lc(p,X[i]-dT-i*(P-16.65418))
            if m is None:return -np.inf
            L-=.5*(((Y[i]-m)/SG)**2).sum()
    if rvon:s2=ev**2+np.exp(2*lj);L-=.5*((v-rv(tv,P,dT,K,g,h,k))**2/s2+np.log(s2)).sum()
    return L-np.log(max(ec,1e-3))
# LAMOST velocities are kept out of the fit
if __name__=='__main__':
    p0=np.array([.0009,P0,21,-14,-.45,.27,.27,.4,np.log(31),.29,-1]);sc=np.array([2e-4,1e-4,.8,.5,.02,.03,.004,.1,.05,.05,.5])
    def run(rvon,lcon,n=9000):
        S=emcee.EnsembleSampler(44,11,lp,kwargs=dict(rvon=rvon,lcon=lcon),moves=[(emcee.moves.DEMove(),.8),(emcee.moves.DESnookerMove(),.2)]);x=p0+.4*sc*rng.normal(size=(44,11));S.run_mcmc(x,n);print('acc',S.acceptance_fraction.mean(),'tau',S.get_autocorr_time(quiet=True).max());c=S.get_chain(discard=n//3,thin=20,flat=True);return c,S.get_log_prob(discard=n//3,thin=20,flat=True)
    q=lambda x:[float(a) for a in np.percentile(x,[2.5,16,50,84,97.5])];O={}
    for nm,a in(('velocities_only',(True,False)),('joint',(True,True))):
        c,l=run(*a);h,k=c[:,4],c[:,5];ec=np.hypot(h,k);o={n:q(c[:,i]) for i,n in enumerate(N)};o['e']=q(ec);o['omega']=q(np.degrees(np.arctan2(k,h))%360);o['second_phase']=q(sec_phase(h,k));o['best']=c[l.argmax()].tolist()
        if nm=='joint':
            P=c[:,1]*86400;aR=np.exp(c[:,8]);si=np.sqrt(1-(c[:,7]/aR*(1+k)/(1-ec**2))**2);o['logg2']=q(np.log10(2*np.pi/P*np.sqrt(1-ec**2)*c[:,2]*1e5/(si*(c[:,6]/aR)**2)));o['aR']=q(aR);o['inc']=q(np.degrees(np.arcsin(si)))
            rho=3*np.pi/G/P**2*aR**3;o['rho1_x_1+q']=q(rho);f=P*(c[:,2]*1e5)**3*(1-ec**2)**1.5/2/np.pi/G/MS
            for t,(m,e) in dict(entry=(1.02,.06),metal_poor=(.85,.05)).items():
                M1=rng.normal(m,e,len(c));M2=.2*np.ones(len(c))
                for _ in range(40):M2=(f*(M1+M2)**2)**(1/3)/si
                R1=(3*(M1+M2)*MS/4/np.pi/rho)**(1/3)/RS;o[t]=dict(M1=(m,e),M2=q(M2),R1=q(R1),R2=q(R1*c[:,6]))
            b=o['best'];o['chi2_lc']=float(sum((((Y[i]-lc(b,X[i]-b[0]-i*(b[1]-16.65418)))/SG)**2).sum() for i in(0,1)));o['n_lc']=len(X[0])+len(X[1]);o['chi2_rv']=float((((v-rv(tv,b[1],b[0],*b[2:6]))/ev)**2).sum())
            np.savetxt('chain.csv',np.c_[c[::15],aR[::15]],'%.7g',',',header=','.join(N)+',aR',comments='')
        O[nm]=o
        for n,z in o.items():print(nm,n,np.round(z,4) if isinstance(z,list) else z)
    json.dump(O,open('joint.json','w'),indent=1)
