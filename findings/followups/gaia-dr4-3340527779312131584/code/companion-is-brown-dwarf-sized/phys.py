"""Eclipse model fitted to ZTF, Gaia G and TESS together: sizes, tilt, share of returned light."""
import numpy as np,pandas as pd,json,sys,emcee
from model import *
from fold import load,P,T0
from multiprocessing import Pool
USE=sys.argv[1] if len(sys.argv)>1 else 'all';TAG=sys.argv[3] if len(sys.argv)>3 else USE;UU=float(sys.argv[4]) if len(sys.argv)>4 else .25;AL=float(sys.argv[5]) if len(sys.argv)>5 else 1.25
p=pd.read_csv('par.csv');p=p[(p.outlier_flag==0)];S=[43,44,45,71,72,98];D=[]
for b,j in(('ZTF_zg',0),('ZTF_zr',1),('Gaia_G',2)):
    q=p[p.band==b];f=10**(-.4*(q.mag.values-q.mag.median()));D.append(dict(n=b,j=j,ph=((q.bjd_tdb.values-2457000-T0)/P),f=f,e=q.mag_err.values*.921*f,w=30/86400/P if 'ZTF' in b else 40/86400/P))
for s in S:
    t,r,sd,ex=load(s,'psfraw');n=60;x=(t-T0)/P%1;b=(x*n).astype(int);c=np.bincount(b,minlength=n);D.append(dict(n=f'T{s}',j=3,ph=(np.arange(n)+.5)/n,f=np.bincount(b,r,n)/c/27,e=sd/27/np.sqrt(c),w=(ex**2+(P/n)**2)**.5/P))
if USE=='tess':D=D[3:]
if USE=='notess':D=D[:3]
NM=['r1','r2','cosi','q','Ag','Ar','AG','AT','t0','jit']+[f't{s}' for s in S]
def lin(m,f,e):   # f = a + b m
    A=np.stack([np.ones_like(m),m],1)/e[:,None];y=f/e;H=A.T@A;x=np.linalg.solve(H,A.T@y);return x,((y-A@x)**2).sum()+np.log(np.linalg.det(H))
def lp(v,full=False,u=None,alpha=None):
    u=UU if u is None else u;alpha=AL if alpha is None else alpha
    r1,r2,ci,q=v[:4];Am=v[4:8]
    if not(.15<r1<.6 and .03<r2<.4 and 0<=ci<.8 and .005<q<1 and (np.array(Am)>0).all() and (np.array(Am)<.6).all() and 0<v[9]<.05 and r2<eggl(q) and r1<eggl(1/q) and (abs(v[8:9])<.03).all() and (abs(v[10:])<.05).all()):return -np.inf
    inc=np.degrees(np.arccos(ci));l=0;C={};O=[]
    for k,d in enumerate(D):
        j=d['j'];c=C.get(j)
        if c is None:c=C[j]=curve(r1,r2,inc,Am[j],q,u,alpha)
        if j<3:
            m=at(d['ph']-v[8],c,d['w']);e=np.hypot(d['e'],v[9]);b=(d['f']*m/e**2).sum()/(m*m/e**2).sum();x2=(((d['f']-b*m)/e)**2).sum();l-=.5*x2+np.log(e).sum();O.append((d['n'],x2,len(m),b))
        else:
            m=at(d['ph']-v[10+S.index(int(d['n'][1:]))],c,d['w']);x,x2=lin(m-m.mean(),d['f'],d['e']);
            sc=x[1];l-=.5*x2+.5*((sc-1)/.1)**2;O.append((d['n'],((d['f']-x[0]-sc*(m-m.mean()))**2/d['e']**2).sum(),len(m),sc))
    return (l,O) if full else l
if __name__=='__main__':
    rng=np.random.default_rng(3);v0=np.array([.38,.18,.27,.15,.1,.1,.1,.12,0,.01]+[-.005]*6);sg=np.array([.02,.01,.03,.04,.01,.01,.01,.01,.001,.002]+[.001]*6);best=None
    x=[]
    while len(x)<48:
        a=v0+sg*rng.normal(size=16)
        if np.isfinite(lp(a)):x.append(a)
    with Pool(3) as pool:
        e=emcee.EnsembleSampler(48,16,lp,pool=pool,moves=[(emcee.moves.DEMove(),.8),(emcee.moves.DESnookerMove(),.2)]);e.run_mcmc(np.array(x),7000 if len(sys.argv)<3 else int(sys.argv[2]))
    c=e.get_chain(discard=2500 if len(sys.argv)<3 else int(sys.argv[2])//2,flat=True);L=e.get_log_prob(discard=2500 if len(sys.argv)<3 else int(sys.argv[2])//2,flat=True);np.save(f'chain_{TAG}.npy',c[::20]);b=c[L.argmax()];l,O=lp(b,True)
    print(USE,'best',dict(zip(NM,b.round(4))),round(l,1));print([(o[0],round(o[1],1),o[2],round(float(o[3]),3)) for o in O])
    M=np.random.default_rng(1).normal(.47,.03,len(c)).clip(.3,.6);a=(6.674e-8*1.989e33*M*(1+c[:,3])*(P*86400)**2/4/np.pi**2)**(1/3)/6.957e10
    R={**{n:c[:,i] for i,n in enumerate(NM)},'inc':np.degrees(np.arccos(c[:,2])),'k':c[:,1]/c[:,0],'R1':c[:,0]*a,'R2':c[:,1]*a,'logg':np.log10(27400*M/(c[:,0]*a)**2),'fill2':c[:,1]/eggl(c[:,3]),'M2':c[:,3]*M}
    Q={n:np.percentile(v,[2.5,16,50,84,97.5]).round(4).tolist() for n,v in R.items()}
    for n in Q:print(n,Q[n])
    try:print('steps/tau',len(e.get_chain())/e.get_autocorr_time(quiet=True).max())
    except Exception:pass
    json.dump(dict(best=b.tolist(),q=Q,fit=[[o[0],float(o[1]),o[2],float(o[3])] for o in O]),open(f'phys_{TAG}.json','w'),indent=1)
