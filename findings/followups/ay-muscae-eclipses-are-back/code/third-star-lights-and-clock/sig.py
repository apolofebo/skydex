"""Is the 178-day wave in Gaia's positions real? Shuffled left-overs, and the same for the velocities, between 130 and 350 days."""
import numpy as np,json
from search import *
PW=1/np.arange(1/350,1/130,1/1900/8);acc=1
B=base(t,acc);b=np.linalg.lstsq(B*wp[:,None],d[:,3]*wp,rcond=None)[0];fit=B@b;res=d[:,3]-fit
grp=np.r_[0,np.cumsum(np.diff(d[:,0])>.6)];ng=grp.max()+1;print('groups of transits',ng)
o,_=curves(PW,acc=acc);i=o[:,1].argmax();k=(o[:,0]+o[:,1]).argmax();real=(o[:,1].max(),o[:,0].max(),(o[:,0]+o[:,1]).max());print('positions best %.1f d gain %.1f size %.3f mas; velocities best %.1f d gain %.1f; both %.1f d gain %.1f'%(PW[i],o[i,1],o[i,4],PW[o[:,0].argmax()],o[:,0].max(),PW[k],real[2]))
g=np.random.default_rng(5);R=[]
gm=np.array([res[grp==j].mean() for j in range(ng)]);inn=res-gm[grp]
for _ in range(300):
    pg=gm[g.permutation(ng)][grp]*g.choice([-1,1],ng)[grp]+inn;j=g.permutation(24);w0=wv.copy()
    import search;search.wv=1/e[j];q,_=curves(PW,v=v[j],ypos=fit+pg,acc=acc);R.append((q[:,1].max(),q[:,0].max(),(q[:,0]+q[:,1]).max()));search.wv=w0
R=np.array(R);print('shuffles as good: positions %.3f velocities %.3f both %.3f'%tuple((R>=np.array(real)).mean(0)),np.percentile(R,[50,95,99],0).round(1).tolist())
# planted wobble: which size would have been seen?
for A in(.03,.05,.08,.12,.2):
    s=[]
    for _ in range(60):
        p=g.uniform(130,350);f=g.uniform(0,2*np.pi);c=g.uniform(-1,1);O=g.uniform(0,2*np.pi);X=2*np.pi*d[:,0]/p+f;x,y=A*np.cos(X),A*c*np.sin(X);pg=gm[g.permutation(ng)][grp]*g.choice([-1,1],ng)[grp]+inn
        yy=fit+pg+(x*np.cos(O)-y*np.sin(O))*np.sin(d[:,1])+(x*np.sin(O)+y*np.cos(O))*np.cos(d[:,1]);s.append(curves(PW,ypos=yy,acc=acc)[0][:,1].max())
    print('planted %.2f mas: above the real gain in %.2f, above the 99%% line in %.2f'%(A,np.mean(np.array(s)>real[0]),np.mean(np.array(s)>np.percentile(R[:,0],99))))
