from core import *
from scipy.optimize import minimize
rng=np.random.default_rng(5); FL,OUT=30,.3
def setup(m0,m1,ks=(-1,1),fl=FL): keys=keys_(m0,m1,ks); P,s=phases(keys); return keys,P,conc(s,fl)
print('--- Sigma, W, x0 maps')
S2=np.exp(np.arange(np.log(6),np.log(1500),.05)); WW=np.array([2.2,2.6,3.0,3.38,3.8,4.2,4.8,5.6,6.5]); X0=np.arange(-.4,.41,.05)
for m0,m1,ks in ((1,50,(-1,1)),(1,20,(-1,1)),(21,50,(-1,1)),(1,50,(-1,)),(1,50,(1,))):
    keys,P,K=setup(m0,m1,ks); A=np.array([[[ll(P,K,law(keys,s,w,x),OUT) for x in X0] for s in S2] for w in WW]); b=A.max()
    print(m0,m1,ks,'global best %.1f'%b,'x0 profile',' '.join('%.2f:%.1f'%(x,a-b) for x,a in zip(X0,A.max((0,1)))))
    for w,a in zip(WW,A):
        i=np.unravel_index(a.argmax(),a.shape); p=a.max(1); c=S2[p>p.max()-2]; print('   W %.2f best %.1f Sigma %.0f (%.0f-%.0f) x0 %.2f  mass %.2e kg ; x0=0: Sigma %.0f %.1f'%(w,a.max()-b,S2[i[0]],c.min(),c.max(),X0[i[1]],2*np.pi*47626.17*w*S2[i[0]]*1e7,S2[a[:,8].argmax()],a[:,8].max()-b))
print('--- profiles at W=3.38'); keys,P,K=setup(1,50)
for pr in ('uni','ell','par','U'):
  for w in (3.0,3.38,3.8,4.4,5.):
    L=np.array([ll(P,K,law(keys,s,w,0.,pr),OUT) for s in S2]); print(pr,w,'Sigma %.0f L %.1f'%(S2[L.argmax()],L.max()),end=' | ')
  print()
print('--- free curve xeff(j) nodes j=1,8,16,28,40,51 (offset toward own edge, km), separate for families')
nd=np.array([1,8,16,28,40,51.])
for ks in ((-1,1),(-1,),(1,)):
    keys,P,K=setup(1,50,ks); m,k=arr(keys); j=m+k; f=lambda p:-ll(P,K,k*S1*j*np.interp(j,nd,p),OUT); bb=None
    for t in range(150):
        p0=rng.uniform(0,1.4,6); 
        if t%2: p0=np.sort(p0)
        r=minimize(f,p0,method='Nelder-Mead',options=dict(maxfev=900,xatol=.003,fatol=.05))
        if bb is None or r.fun<bb.fun: bb=r
    Ls=np.array([ll(P,K,law(keys,s),OUT) for s in SG]); print(ks,'free curve L %.1f'%-bb.fun,np.round(bb.x,2),'law best %.1f at %.0f'%(Ls.max(),SG[Ls.argmax()]),'law xeff',np.round(3.38*h(SG[Ls.argmax()]/(3.38**2*nd)),2),flush=True)
