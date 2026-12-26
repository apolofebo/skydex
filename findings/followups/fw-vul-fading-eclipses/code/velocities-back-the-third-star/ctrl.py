"""Controls for the velocity test. Statistic: gain in ln likelihood of Gaia's own swing (9.58 km/s, both signs) over no swing; nothing about the swing is fitted."""
import numpy as np,json
from vel import *
from multiprocessing import Pool
O=out(tj);R=json.load(open('vel.json'));use0=np.ones(len(y),bool);use1=abs(S)>.35
def g(y,O,use,a,xs):return min(minimize(lambda p:nll(np.r_[p[:3],a,p[3:]],y,S,e,O,use),x,method='Nelder-Mead',options=dict(maxiter=1500,xatol=.02,fatol=.01)).fun for x in xs)
XS=[np.r_[0,85,105,2,0],np.r_[-10,77,113,2.3,0],np.r_[-10,100,90,2.3,0]]
def stat(y,O,use):n=g(y,O,use,0,XS);return n-g(y,O,use,K3,XS),n-g(y,O,use,-K3,XS)
def sim(a):
    seed,amp=a;r=np.random.default_rng(seed);x=np.array(R['away from the eclipses']['none' if amp==0 else 'free'][1]);x=x if len(x)==6 else np.r_[x[:3],0,x[3:]];s=np.hypot(e,np.exp(x[4]));one=r.random(len(y))<1/(1+np.exp(-x[5]));z=x[0]+amp*K3*O+np.where(one,-x[1],x[2])*S+r.normal(0,s);k=r.random(len(y))<.03;z[k]=r.uniform(-200,200,k.sum());return stat(z,O,use1)
def phase(d):return stat(y,out(tj,tp=T3+d*P3),use1)
def boot(seed):
    r=np.random.default_rng(seed);i=r.integers(0,len(y),len(y));f=min((minimize(lambda p:nll(p,y[i],S[i],e[i],O[i],use1[i]),x,method='Nelder-Mead',options=dict(maxiter=2500)) for x in(np.array(R['away from the eclipses']['free'][1]),np.r_[-5,95,95,0,2,0])),key=lambda q:q.fun);return f.x.tolist()
if __name__=='__main__':
    Q={}
    print('real: all',np.round(stat(y,O,use0),2),'away from eclipses',np.round(stat(y,O,use1),2))
    with Pool(9) as p:
        for nm,A in(('no swing',0),('planted +',1),('planted -',-1)):
            z=np.array(p.map(sim,[(i,A) for i in range(300)]));Q[nm]=z.tolist();print(nm,'gain of +: 5,50,95%%',np.percentile(z[:,0],[5,50,95]).round(1),'gain of -:',np.percentile(z[:,1],[5,50,95]).round(1),'+ minus -:',np.percentile(z[:,0]-z[:,1],[5,50,95]).round(1),flush=True)
        D=np.arange(.05,1,.05);z=np.array(p.map(phase,D));Q['phase']=[D.tolist(),z.tolist()];print('orbit shifted in time: gain of +',[(round(d,2),round(a,1)) for d,a in zip(D,z[:,0])])
        b=np.array(p.map(boot,range(300)));Q['boot']=np.percentile(b,[16,50,84],axis=0).tolist();print('resampled visits (mean K1 K2 swing)',np.round(Q['boot'],1).tolist())
    r=np.array(Q['no swing']);x=stat(y,O,use1);print('share of no-swing cases with + gain at least as high',np.mean(r[:,0]>=x[0]),'with + minus - as high',np.mean(r[:,0]-r[:,1]>=x[0]-x[1]));json.dump(Q,open('ctrl.json','w'))
