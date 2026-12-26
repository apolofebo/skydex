"""Dip shape with the host known: size of the companion, its light, and (through normal-star tables) the speed the host should have. No velocities used.
python shape.py single | twin"""
import numpy as np,pandas as pd,json,sys,emcee,requests,os
from multiprocessing import Pool
from scipy.optimize import least_squares
from loss import loss
P0,T0,G=3.0270769,3581.9188,2942.2062;A=np.loadtxt('lc.csv',delimiter=',',skiprows=1);CAD={7:.5,34:1/6,61:200/3600,88:200/3600,99:200/3600};ev=[]
for half in(0,.5):
    for m in range(-900,300):
        c=T0+(m+half)*P0;k=abs(A[:,0]-c)<.3
        if k.sum()<5:continue
        s=int(A[k,3][0]);t,f=A[k,0],A[k,1];n0=max(1,round(1/6/CAD[s]));
        if n0>1:b=np.floor(t*144);_,i=np.unique(b,return_inverse=True);n=np.bincount(i);t=np.bincount(i,t)/n;f=np.bincount(i,f)/n;sd=A[k,2][0]/np.sqrt(n)
        else:sd=np.full(len(t),A[k,2][0])
        x=abs(t-c)*24;o=x>1.4
        if (x<1).sum()*max(CAD[s],1/6)<1.2 or (o&(t>c)).sum()<3 or (o&(t<c)).sum()<3:continue
        B=np.stack([np.ones(len(t)),(t-c)*4],1);co=np.linalg.lstsq(B[o]/sd[o,None],f[o]/sd[o],rcond=None)[0];q=max(1,np.std((f[o]-B[o]@co)/sd[o])*np.sqrt(o.sum()/(o.sum()-2)));h=CAD[s]/48;off=(np.array([-2/3,0,2/3])*h if CAD[s]>.4 else np.array([0.]));ev.append((half,m,t,f,sd*q,B,off))
def model(p,half,x):   # p: dT dP k b lnrho u1 J
    P=P0+p[1];ar=(G*np.exp(p[4])*P*P/(4*np.pi**2))**(1/3);z=np.hypot(p[3],2*np.pi*ar/P*x)
    return p[6]*loss(z,p[2],0.,0.) if half else loss(z,p[2],p[5])
def res(p):
    o=[]
    for h,m,t,f,s,B,off in ev:
        x=t-T0-p[0]-(m+h)*(P0+p[1]);y=1-np.mean([model(p,h,x+u) for u in off],0);W=B/s[:,None];co=np.linalg.lstsq(W*y[:,None],f/s,rcond=None)[0];o.append(f/s-W@co*y)
    return np.concatenate(o)
PRI=(-1.08,.12)
def lnp(p):
    if not .05<p[2]<1.2 or not 0<=p[3]<1+p[2] or not 0<p[5]<.8 or not -.3<p[6]<1.2 or abs(p[0])>.05 or abs(p[1])>3e-4:return -np.inf
    return -.5*(((p[4]-PRI[0])/PRI[1])**2+((p[5]-.27)/.08)**2+(res(p)**2).sum())
pc=lambda q:np.percentile(q,[2.5,16,50,84,97.5]).tolist()
def bhac():
    if not os.path.exists('bhac.csv'):
        t=requests.get('http://perso.ens-lyon.fr/isabelle.baraffe/BHAC15dir/BHAC15_iso.2mass',timeout=60).text.split('\n');s=[j for j,x in enumerate(t) if 't (Gyr)' in x and '5.0000' in x][-1];T=[]
        for x in t[s+1:]:
            v=x.split()
            if v and v[0].startswith('!') and 'Gyr' in x:break
            try:T.append([float(a) for a in v[:5]])
            except ValueError:pass
        np.savetxt('bhac.csv',[r for r in T if len(r)==5],'%.5g',',',header='mass,teff,logL,logg,radius',comments='')
    return np.loadtxt('bhac.csv',delimiter=',',skiprows=1)
if __name__=='__main__':
    print('dips',sum(e[0]==0 for e in ev),'half-way windows',sum(e[0]>0 for e in ev),'points',sum(len(e[2]) for e in ev));best=None
    for k in(.13,.2,.4,.8):
        r=least_squares(lambda p:np.r_[res(p),(p[4]-PRI[0])/PRI[1],(p[5]-.27)/.08],[0,0,k,.95+.5*k,-1.08,.27,.05],x_scale=[1e-3,1e-6,.05,.05,.1,.1,.05],bounds=([-.05,-3e-4,.05,0,-4,0,-.3],[.05,3e-4,1.2,2.2,2,.8,1.2]));print('start k',k,'misfit',round(2*r.cost,2),r.x.round(4),flush=True)
        if best is None or r.cost<best.cost:best=r
    rng=np.random.default_rng(2);x=best.x+rng.normal(size=(32,7))*np.array([5e-4,3e-6,.02,.02,.05,.04,.02])
    with Pool(10) as q:
        S=emcee.EnsembleSampler(32,7,lnp,pool=q,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.StretchMove(),.3)]);S.run_mcmc(x,6000)
    c=S.get_chain(discard=1500,thin=15,flat=True);print('tau',S.get_autocorr_time(quiet=True).round(0));np.savetxt('chain.csv',c,'%.6g',',',header='dT,dP,k,b,lnrho,u1,J',comments='')
    O={n:pc(c[:,i]) for i,n in enumerate(['dT','dP','k','b','lnrho','u1','J'])};O['misfit']=2*best.cost;O['points']=sum(len(e[2]) for e in ev);print({k:np.round(v,5).tolist() for k,v in O.items()});json.dump(O,open('shape.json','w'),indent=1)
