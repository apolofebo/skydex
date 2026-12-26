"""Speeds of both stars of ELG-13 from Gaia's single-line velocities. Each visit measured star 1, star 2 or a blend of the two.
The orbit shape is fixed by the eclipses; unknown: K1, K2, system velocity, and how often each case happens."""
import numpy as np,pandas as pd,json,emcee
from multiprocessing import Pool
J=json.load(open('times.json'));B=json.load(open('shape.json'))['best'];h0,k0=B[3],B[4]
d=pd.read_csv('rv.csv');t0=d.t.values+2455197.5-2457000;v0,e0=d.v.values,d.e.values
def unit(t,P,TA,h,k):   # velocity of star 1 for K = 1 (star 1 eclipsed at TA)
    e=np.hypot(h,k);w=np.arctan2(k,h);f=np.pi/2-w;Q=2*np.arctan2((1-e)**.5*np.sin(f/2),(1+e)**.5*np.cos(f/2));M=2*np.pi*(t-TA)/P+Q-e*np.sin(Q);M=(M+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(30):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    f=2*np.arctan2((1+e)**.5*np.sin(E/2),(1-e)**.5*np.cos(E/2));return np.cos(w+f)+h
g=lambda x,s:np.exp(-.5*(x/s)**2)/s/2.5066
def like(p,u,v,e):
    """K1,K2,gamma, w_blend (at small separation), v_c (separation in km/s at which lines split), jitter, blend scatter, share of star 2 when split"""
    K1,K2,gm,vc,j,jb,s2=p;a,b=gm+K1*u,gm-K2*u;sep=abs(a-b);bl=1/(1+np.exp((sep-vc)/5.));s=np.hypot(e,j);sb=np.hypot(e,jb);m=.46*a+.54*b      # light shares from the eclipses
    return np.log(.97*(bl*g(v-m,sb)+(1-bl)*((1-s2)*g(v-a,s)+s2*g(v-b,s)))+.03/200).sum()
def lp(p,u,v,e,same):
    K1,K2,gm,vc,j,jb,s2=p
    if same:K2=K1;p=np.r_[K1,K1,p[2:]]
    if not(0<=K1<120 and 0<=K2<120 and -50<gm<80 and 5<vc<90 and .1<j<25 and .1<jb<25 and .1<s2<.9):return -np.inf
    return like(p,u,v,e)-np.log(j+2)-np.log(jb+2)
def fast(u,v,e,Ks=np.arange(0,100,2.)):
    """best likelihood for K1 = K2 = K, over a small grid of the others; used for control clocks"""
    o=[]
    for K in Ks:o.append(max(like((K,K,gm,vc,j,jb,.5),u,v,e) for gm in(14,17,20) for vc in(30,45) for j in(3,7) for jb in(5,9)))
    return np.array(o)
def ctl(a):
    P,T=a;return fast(unit(t0,P,T,h0,k0),v0,e0,np.arange(0,100,4.)).max()
if __name__=='__main__':
    P,TA=J['P'],J['TA'];u=unit(t0,P,TA,h0,k0);O={};Ks=np.arange(0,100,2.);L=fast(u,v0,e0,Ks);print('true clock: lnL by K',np.round(L-L[0],1),'best K',Ks[L.argmax()]);O['lnL_gain']=float(L.max()-L[0]);O['bestK']=float(Ks[L.argmax()])
    rng=np.random.default_rng(1);C=[(P,TA+x) for x in rng.uniform(3,P-3,100)]+[(P*x,TA+rng.uniform(0,P)) for x in rng.uniform(.6,1.7,200)]
    with Pool(8) as pool:
        c=np.array(pool.map(ctl,C))-L[0];O['controls']=dict(shifted_max=c[:100].max(),period_max=c[100:].max(),share_ge=float((c>=O['lnL_gain']).mean()),sorted_top=np.sort(c)[-8:].tolist());print('controls',O['controls'])
        for nm,same in(('equal speeds',True),('free',False)):
            S=emcee.EnsembleSampler(40,7,lp,args=(u,v0,e0,same),pool=pool);x=np.array([35,35,17,35,4,6,.5])+rng.normal(size=(40,7))*[3,3,1,4,.5,.5,.05];S.run_mcmc(x,6000);ch=S.get_chain(discard=2000,thin=20,flat=True);ch=ch.copy()
            if same:ch[:,1]=ch[:,0]
            O[nm]={n:np.percentile(ch[:,i],[2.5,16,50,84,97.5]).tolist() for i,n in enumerate(('K1','K2','gamma','v_split','jitter','blend_scatter','share2'))};ec=np.hypot(h0,k0);f=1.036149e-7*(1-ec**2)**1.5*P;K=ch[:,0]+ch[:,1];M1,M2=f*K**2*ch[:,1],f*K**2*ch[:,0];a=.0197644*K*P*np.sqrt(1-ec*ec);q=lambda x:np.percentile(x,[2.5,16,50,84,97.5]).tolist();s,ra=B[0],B[1];O[nm].update(M1=q(M1),M2=q(M2),Mtot=q(M1+M2),R1=q(a*s/(1+ra)),R2=q(a*s*ra/(1+ra)),Ksum=q(K))
            for a_,b_ in O[nm].items():print(nm,a_,np.round(b_,3))
    # injection: 78 made-up velocities with the same times and errors, true K given
    I=[]
    pj=O['equal speeds']
    for Kt in(20,35,50):
        r=[]
        for _ in range(12):
            a,b=17+Kt*u,17-Kt*u;sp=abs(a-b);bl=rng.random(78)<1/(1+np.exp((sp-pj['v_split'][2])/5));y=np.where(bl,.46*a+.54*b+rng.normal(size=78)*np.hypot(e0,pj['blend_scatter'][2]),np.where(rng.random(78)<.5,a,b)+rng.normal(size=78)*np.hypot(e0,pj['jitter'][2]));l=fast(u,y,e0);r.append(Ks[l.argmax()])
        I.append((Kt,float(np.mean(r)),float(np.std(r))))
    O['injection']=I;print('injection',I);json.dump(O,open('weigh.json','w'),indent=1,default=float)
