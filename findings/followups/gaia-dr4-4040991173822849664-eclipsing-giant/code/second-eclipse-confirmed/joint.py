"""Joint fit of both eclipses (ASAS-SN V and g, Gaia G) and the Gaia velocities. Star 1 = larger star, in front at the deep eclipse."""
import numpy as np,pandas as pd,batman,emcee,sys
from scipy.optimize import least_squares
def kep(M,e):
    M=np.mod(M,2*np.pi);E=M+e*np.sin(M)
    for _ in range(30):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def off(P,e,w,x):F=x-w;E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(F/2));return P*(E-e*np.sin(E))/2/np.pi
def tper(P,tc,e,w):return tc-off(P,e,w,np.pi/2)
def tocc(P,tc,e,w):return tper(P,tc,e,w)+off(P,e,w,1.5*np.pi)
def vel(t,P,tc,e,w,K,g):E=kep(2*np.pi*(t-tper(P,tc,e,w))/P,e);F=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return g+K*(np.cos(F+w)+e*np.cos(w))
def light(t,P,tc,e,w,b,ra,k,F,u=(.6,.15)):
    c=b*ra*(1+e*np.sin(w))/(1-e*e)
    if c>=1:return np.ones(len(t))
    p=batman.TransitParams();p.t0=tc;p.per=P;p.rp=k;p.a=1/ra;p.inc=np.degrees(np.arccos(c));p.ecc=e;p.w=np.degrees(w);p.u=list(u);p.limb_dark='quadratic'
    y=np.ones(len(t));q=(t-tc+P/2)%P-P/2;n=abs(q)<10
    if n.any():y[n]=(batman.TransitModel(p,t[n],max_err=5).light_curve(p)+F)/(1+F)
    q=(t-tocc(P,tc,e,w)+P/2)%P-P/2;n=abs(q)<10
    if n.any():
        E=kep(2*np.pi*(t[n]-tper(P,tc,e,w))/P,e);v=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));x=(1-e*np.cos(E))/ra*np.sqrt(1-(np.sin(v+w)*np.sqrt(1-c*c))**2);lo,hi=abs(1-k),1+k
        C=np.where(x>=hi,0.,min(1,1/k/k));m=(x<hi)&(x>lo);z=x[m];C[m]=(k*k*np.arccos((z*z+k*k-1)/2/z/k)+np.arccos((z*z+1-k*k)/2/z)-.5*np.sqrt((-z+k+1)*(z+k-1)*(z-k+1)*(z+k+1)))/np.pi/k/k;y[n]=(1+F*(1-C))/(1+F)
    return y
b=pd.read_csv('nights.csv');tn,mn,bn,nn=b.t.values,b.dm.values,b.band.values,b.n.values
g=pd.read_csv('gphot.csv');g=g[g.m.notna()];tg=g.t.values+55197;mg=(g.m-g.m.median()).values
r=pd.read_csv('rv.csv');tv,vv,ev=r.t.values+55197,r.v.values,r.e.values
P0,T1=457.68,58966.2
near=lambda t:(abs((t-58769.7+P0/2)%P0-P0/2)<8)|(abs((t-T1+P0/2)%P0-P0/2)<8)
S={x:max(.012,1.4826*np.median(abs(mn[(bn==x)&~near(tn)]))) for x in 'Vg'};sn=np.array([S[x] for x in bn])*np.where(nn<3,1.6,1)
k=near(tn);TN,MN,BN,SN=tn[k],mn[k],bn[k],sn[k];k=near(tg);TG,MG=tg[k],mg[k]
N=['P','tc','e','w','b','ra','k','FV','Fg','FG','K','gam']
mag=lambda t,x,F:-2.5*np.log10(np.clip(light(t,*x[:7],F),1e-3,None))
def lp(x,rv=True):
    P,tc,e,w,bb,ra,kk,FV,Fg,FG,K,ga=x
    if not(0<=e<.8 and 0<=bb<1.8 and .01<ra<.2 and .1<kk<1.6 and min(FV,Fg,FG)>.02 and max(FV,Fg,FG)<5 and 450<P<465 and 0<K<60):return -1e99
    m=np.zeros(len(TN))
    for B,F in(('V',FV),('g',Fg)):q=BN==B;m[q]=mag(TN[q],x,F)
    z=(MN-m)/SN;L=np.log(.97*np.exp(-z*z/2)+.03*np.exp(-z*z/50)/5).sum();z=(MG-mag(TG,x,FG))/.006;L-=.5*(z@z)
    L-=np.log(e+.01)*0
    if rv:z=(vv-vel(tv,P,tc,e,w,K,ga))/np.hypot(ev,4.5);L-=.5*(z@z)
    return L
if __name__=='__main__':
    print('noise',S,len(TN),len(TG));rng=np.random.default_rng(1);X=[]
    for bb in(.2,.8):
        for kk in(.5,.7,1.):
            for w in(1.9,2.8,4.):
                X.append([457.68,T1,.12/abs(np.cos(w)),w,bb,.05,kk,.55,.55,.55,17,-35])
    from concurrent.futures import ProcessPoolExecutor
    from scipy.optimize import minimize
    X=np.array(X);sc=np.array([.05,.2,.05,.2,.1,.004,.08,.08,.08,.08,2,2]);W=48;p0=X[rng.integers(0,len(X),W)]+sc*rng.normal(size=(W,12))*.5;p0[:,2]=abs(p0[:,2]);p0[:,4]=abs(p0[:,4])
    n=int(sys.argv[1])
    with ProcessPoolExecutor(8) as pool:
        s=emcee.EnsembleSampler(W,12,lp,pool=pool,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.DESnookerMove(),.2),(emcee.moves.StretchMove(),.1)]);s.run_mcmc(p0,n)
        L=s.get_log_prob()[-1];q=s.get_chain()[-1][np.argsort(L)[-12:]];p0=q[rng.integers(0,12,W)]+sc*rng.normal(size=(W,12))*.05;s.reset();s.run_mcmc(p0,n)
    C=s.get_chain(discard=n//3,flat=True,thin=4);np.save('ch.npy',C);L=s.get_log_prob(discard=n//3,flat=True,thin=4);print('best',L.max(),dict(zip(N,C[L.argmax()].round(4))))
    for i,a in enumerate(N):print(a,np.percentile(C[:,i],[2.5,16,50,84,97.5]).round(4))
