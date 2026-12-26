"""Steady swing (cone) fitted to the depth history with emcee; steady light of a third star is free or fixed."""
import numpy as np,emcee,json,sys
import cone
from cone import rho,x99,x00,depth,pl
YP=np.array([p[0] for p in pl]);DP=np.array([p[1] for p in pl]);EP=np.array([p[2] for p in pl]);YQ=np.array([1973.,2002.,2005.4,2008.5]);YT=np.array([2019.3,2021.3,2023.35])
def ci(p,y):return p[:,0:1]*p[:,1:2]+np.sqrt((1-p[:,0:1]**2)*(1-p[:,1:2]**2))*np.cos(p[:,3:4]+2*np.pi*(y[None,:]-2026.13)*np.exp(-p[:,2:3]))
def make(L0=None,sf=.0,use=slice(None),lo=20,hi=5000):
    def lp(p):
        ct,ca,lg,ph,L,f=p.T;bad=(abs(ct)>=1)|(abs(ca)>=1)|(lg<np.log(lo))|(lg>np.log(hi))|(abs(ph)>np.pi)|(L<0)|(L>.75)|(f<.5)|(f>1.5);q=np.clip(p,[-.9999,-.9999,1,-9,0,.5],[.9999,.9999,9,9,.75,1.5]);l=q[:,4];r=rho(l)
        c=np.zeros(len(p));k=ci(q,np.array([2026.06,2026.13,2026.54]));c+=((r-abs(k[:,0])-x99(l))/.0015)**2+((r-abs(k[:,1])-x00(l))/.0015)**2+((depth(k[:,2],l)-.056*.87)/.012)**2
        a=r[:,None]-abs(ci(q,YT));c+=(np.clip(a-.001,0,None)/.0007).__pow__(2).sum(1)
        for y in YQ:c+=(depth(ci(q,np.array([y]))[:,0],l)/.01)**2
        for y,m,s in list(zip(YP,DP,EP))[use]:c+=((q[:,5]*depth(ci(q,np.array([y]))[:,0],l)-m)/s)**2
        c+=((f-1)/max(sf,1e-3))**2
        if L0:c+=((L-L0[0])/L0[1])**2
        return np.where(bad,-np.inf,-c/2)
    return lp
def go(lp,L=None,n=3000,W=200,seed=1):
    g=np.random.default_rng(seed);N=1500000;best=[];P=[]
    for _ in range(4):
        l=g.uniform(0,.72,N) if L is None else np.clip(g.normal(*L,N),0,.74);ct,ca=g.uniform(-1,1,(2,N));lg=np.log(g.uniform(60,400,N));u=(g.choice([-1,1],N)*(rho(l)-x00(l))-ct*ca)/np.sqrt((1-ct**2)*(1-ca**2));ok=abs(u)<1
        p=np.c_[ct,ca,lg,np.arccos(np.clip(u,-1,1))*g.choice([-1,1],N),l,np.ones(N)][ok];v=lp(p);k=np.argsort(-v)[:W];P.append(p[k]);best.append(v[k])
    P=np.concatenate(P);v=np.concatenate(best);x=P[np.argsort(-v)[:W]];x=x+g.normal(0,1e-4,x.shape)
    s=emcee.EnsembleSampler(W,6,lp,vectorize=True,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.2)]);s.random_state=np.random.RandomState(seed).get_state();s.run_mcmc(x,n);f=s.get_chain(discard=n//2,flat=True);return f,s.get_log_prob().max(),s
q=lambda x,p=(2.5,16,50,84,97.5):np.percentile(x,p)
def show(nm,f,m):
    r=np.degrees(np.sqrt((1-f[:,0]**2)*(1-f[:,1]**2))*abs(np.sin(f[:,3]))*2*np.pi*np.exp(-f[:,2]));y=np.array([2027.1,2030.,2035.,2040.,2050.]);C=ci(f,y);D=np.array([depth(C[:,j],f[:,4]) for j in range(5)])
    yy=np.arange(2026.13,2150,.5);k=np.random.default_rng(0).choice(len(f),800);e=abs(ci(f[k],yy))>rho(f[k,4])[:,None];end=np.where(e.any(1),yy[e.argmax(1)],2150)
    print(nm,'chi2 %.1f'%(-2*m),'cycle',q(np.exp(f[:,2])).round(0),'L3',q(f[:,4]).round(2),'scale',q(f[:,5]).round(2),'deg/yr',q(r).round(2),'end',q(end).round(0),flush=True)
    for j in range(5):print('    ',y[j],q(D[j]).round(3))
    return dict(chi2=-2*m,cycle=q(np.exp(f[:,2])).tolist(),L3=q(f[:,4]).tolist(),scale=q(f[:,5]).tolist(),rate=q(r).tolist(),end=q(end).tolist(),depth={str(a):q(b).tolist() for a,b in zip(y,D)})
if __name__=='__main__':
    R={}
    for nm,kw,L in(('third light free',{},None),('third light free, plate scale +-15%',dict(sf=.15),None),('no third light',dict(L0=(0.005,.005)),(.005,.004)),('no third light, plate scale +-15%',dict(L0=(0.005,.005),sf=.15),(.005,.004)),('third light 0.55+-0.08 from the wave, scale +-15%',dict(L0=(.55,.08),sf=.15),(.55,.08))):
        f,m,s=go(make(**kw),L);R[nm]=show(nm,f,m);np.save('mc_%d.npy'%len(R),f[::50])
    json.dump(R,open('mc.json','w'),indent=1)
