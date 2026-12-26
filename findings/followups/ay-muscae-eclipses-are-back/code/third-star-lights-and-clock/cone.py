"""Steady swing of the orbit (cone) against the depth history: which cycle lengths fit, and what comes next."""
import numpy as np,json,pandas as pd,sys
from ecl import dim
J=json.load(open('lc3.json'));T=np.array([j for j in J if j[0]==1.]);LS=T[:,1]   # k=1 rows: L3, cost, rho, sb, overlap99, overlap100
rho=lambda L:np.interp(L,LS,T[:,3]);x99=lambda L:np.interp(L,LS,T[:,5]);x00=lambda L:np.interp(L,LS,T[:,6])
C=np.linspace(0,.35,141);RR=np.linspace(.2,.32,25)
G=np.array([[np.mean([dim(np.zeros(1),c,r,1.,.7)[0],dim(np.full(1,.5),c,r,1.,.7)[0]]) for c in C] for r in RR])   # mean of both depths, no third light
def depth(ci,L):
    r=rho(L);a=np.clip((r-.2)/.005,0,23.999);b=np.clip(abs(ci)/.0025,0,139.999);i,j=a.astype(int),b.astype(int);u,w=a-i,b-j
    g=(1-u)*(1-w)*G[i,j]+u*(1-w)*G[i+1,j]+(1-u)*w*G[i,j+1]+u*w*G[i+1,j+1];return np.where(abs(ci)<r,-2.5*np.log10(1-(1-L)*g),0)
h=pd.read_csv('../../../../code/ay-muscae-eclipses-are-back/depth_per_era.csv',comment='#');h=h[h.source=='Harvard plates'];pl=[]
for _,z in h.iterrows():
    w1,w2=z.eclipse1_err**-2,z.eclipse2_err**-2;pl.append((z.mid_year,(w1*z.eclipse1_mag+w2*z.eclipse2_mag)/(w1+w2),np.hypot((w1+w2)**-.5,.03)))
def run(N=4_000_000,L0=.55,sL=.07,seed=0,omit=None,lo=20,hi=5000,quiet=True):
    g=np.random.default_rng(seed);L=np.clip(g.normal(L0,sL,N),0,.69) if sL else np.full(N,L0);ct=g.uniform(-1,1,N);ca=g.uniform(-1,1,N);per=np.exp(g.uniform(np.log(lo),np.log(hi),N));sg=1.
    st,sa=np.sqrt(1-ct**2),np.sqrt(1-ca**2);c0=rho(L)-x00(L)+g.normal(0,.0015,N);u=(c0-ct*ca)/(st*sa);ok=abs(u)<1;L,ct,ca,per,st,sa,c0,u=(q[ok] for q in(L,ct,ca,per,st,sa,c0,u));ph=np.arccos(u)*g.choice([-1,1],len(u))   # phase in 2026.13
    ci=lambda y:ct*ca+st*sa*np.cos(ph+2*np.pi*(y-2026.13)/per);rate=-st*sa*np.sin(ph)*2*np.pi/per
    lw=-np.log(np.abs(rate));r=rho(L)
    c=np.zeros(len(L))
    if quiet:
        for y in(2019.3,2021.3,2023.35):c+=np.where(abs(ci(y))<r-.001,1e3,0)
    c+=((ci(2026.06)-(r-x99(L)))-(c0-(r-x00(L))))**2/.0015**2
    c+=((depth(ci(2026.54),L)-.056*.87)/.012)**2
    for y,m,s in((1973.,0,.01),(2002.,0,.01),(2005.4,0,.01),(2008.5,0,.01)):c+=((depth(ci(y),L)-m)/s)**2
    for i,(y,m,s) in enumerate(pl):
        if omit!=i:c+=((depth(ci(y),L)-m)/s)**2
    W=lw-c/2;W-=W.max();w=np.exp(W);k=g.choice(len(w),20000,p=w/w.sum());return dict(per=per[k],ct=ct[k],ca=ca[k],L=L[k],rate=rate[k],ph=ph[k],chi=c[k],neff=w.sum()**2/(w**2).sum(),ev=np.log(np.exp(-c/2+lw-lw.max()).mean()+1e-300),cmin=c.min())
def ci_of(o,y):return o['ct']*o['ca']+np.sqrt((1-o['ct']**2)*(1-o['ca']**2))*np.cos(o['ph']+2*np.pi*(y-2026.13)/o['per'])
if __name__=='__main__':
    print('plates',np.round(pl,3).tolist());R={}
    for L0,sL in((.55,.07),(0,0),(.3,0),(.45,0),(.65,0)):
        o=run(L0=L0,sL=sL);q=lambda x:np.percentile(x,[2.5,16,50,84,97.5]);im=np.degrees(np.arccos(abs(o['ca'])))
        print('L3',L0,'best chi2 %.1f neff %.0f'%(o['cmin'],o['neff']),'cycle yr',q(o['per']).round(0),'deg/yr now',q(np.degrees(abs(o['rate'])/.98)).round(2),'cone half angle',np.degrees(np.arccos(abs(o['ca']))).mean().round(0),q(im).round(0),flush=True)
        for y in(2027.1,2030,2035,2040,2050):print('   depth',y,q(depth(ci_of(o,y),o['L'])).round(3))
        R[f'{L0}']={k:np.asarray(v)[:2000].round(4).tolist() if np.ndim(v) else float(v) for k,v in o.items()}
    json.dump(R,open('cone.json','w'))
