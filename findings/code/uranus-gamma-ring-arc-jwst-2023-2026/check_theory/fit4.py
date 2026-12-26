from core import *
from scipy.optimize import minimize
rng=np.random.default_rng(6); FL,OUT=30,.3
def setup(m0,m1,ks=(-1,1),fl=FL): keys=keys_(m0,m1,ks); P,s=phases(keys); return keys,P,conc(s,fl)
print('--- hold-outs, W=3.38, x0=0; train picks Sigma (law) / offset / radius / frozen; test = weighted mean cos of residual and its z')
def pred(P,K,dw,tr,te):
    R=P-np.radians(np.multiply.outer(dw,T5)); z=(K[:,tr]*np.exp(1j*R[:,tr])).sum(1); r=np.cos(R[:,te]-np.angle(z)[:,None]); A=np.abs(z)/(1+np.abs(z)); w=K[:,te]*A[:,None]; return (w*r).sum()/w.sum(),(w*r).sum()/np.sqrt((w**2).sum()/2)
nm=['f23','f24','v1','Oct25','f140']; X=np.arange(-1.5,1.5,.02)
for m0,m1 in ((1,50),(1,20),(21,50)):
    keys,P,K=setup(m0,m1); m,k=arr(keys); j=m+k
    for tr,te in (([2,3,4],[0]),([2,3,4],[1]),([2,3,4],[0,1]),([0,1,2],[3]),([0,1,2],[3,4]),([0,1,3,4],[2]),([0,1,2,3],[4]),([0,1,2,4],[3])):
        o=[]
        for lab,par,f in (('law',SG,lambda x:law(keys,x)),('offset',X[X>0],lambda x:k*S1*j*x),('radius',X,lambda x:-S1*j*x),('frozen',[0],lambda x:0.*j)):
            L=[ll(P,K,f(x),OUT,use=tr) for x in par]; i=int(np.argmax(L)); o.append('%s %.2f: %.2f (%.1f)'%((lab,par[i])+pred(P,K,f(par[i]),tr,te)))
        o.append('law80 %.2f (%.1f)'%pred(P,K,law(keys,80.),tr,te)); print(m0,m1,'train',[nm[q] for q in tr],'test',[nm[q] for q in te],' | '.join(o),flush=True)
print('--- bootstrap waves')
for m0,m1 in ((1,50),(1,20),(21,50)):
    keys,P,K=setup(m0,m1); M=np.array([ll(P,K,law(keys,s),OUT,per=True) for s in SG]); b=[SG[M[:,rng.integers(0,M.shape[1],M.shape[1])].sum(1).argmax()] for _ in range(1000)]; print(m0,m1,np.round(np.percentile(b,(2.5,16,50,84,97.5))))
    mm,kk=arr(keys); print('   leave out blocks of 5 m:',[int(SG[M[:,~((mm>=a)&(mm<a+5))].sum(1).argmax()]) for a in range(m0,m1,5)],' odd/even m',[int(SG[M[:,mm%2==q].sum(1).argmax()]) for q in(1,0)])
    print('   sign-swapped families: max',round(max(ll(P,K,-law(keys,s),OUT) for s in SG),1),' law max',round(M.sum(1).max(),1),' m shuffled within family:',end=' ')
    sh=[]
    for _ in range(60):
        pm=np.arange(len(keys))
        for q in (-1,1): I=np.flatnonzero(kk==q); pm[I]=rng.permutation(I)
        sh.append(max(ll(P[pm],K[pm],law(keys,s),OUT) for s in SG[::2]))
    print('%.1f+-%.1f max %.1f'%(np.mean(sh),np.std(sh),max(sh)),flush=True)
print('--- per-date longitude/clock offsets (deg) as nuisance; error-model variants')
keys,P,K=setup(1,50); m,k=arr(keys)
def g(p,S): Q=P-np.radians(np.c_[m*p[0],m*p[1],0*m,m*p[2],m*p[3]]); return max(ll(Q,K,law(keys,s),OUT) for s in S)
S=np.arange(40,140,4.); r=minimize(lambda p:-g(p,S)+.5*np.sum((p/1.)**2),np.zeros(4),method='Nelder-Mead',options=dict(initial_simplex=np.vstack([np.zeros(4),.4*np.eye(4)]),maxfev=200)); Q=P-np.radians(np.c_[m*r.x[0],m*r.x[1],0*m,m*r.x[2],m*r.x[3]]); L=[ll(Q,K,law(keys,s),OUT) for s in SG]; print('offsets',np.round(r.x,2),'L',max(L),'Sigma',SG[int(np.argmax(L))])
for nmv,inf in (('no inflation',np.ones(6)),('x2',INF*2),('suggested',INF)):
    P2,s2=phases(keys,infl=inf)
    for fl in (15,30,45): L=[ll(P2,conc(s2,fl),law(keys,s),OUT) for s in SG]; print(nmv,fl,round(max(L),1),round(SG[int(np.argmax(L))]),end=' | ')
print()
for a,b in ((1,30),(1,40),(3,50),(7,50),(1,60),(1,80)):
    try: kk=keys_(a,b); P2,s2=phases(kk); L=[ll(P2,conc(s2,30),law(kk,s),OUT) for s in SG]; print((a,b),len(kk),round(max(L),1),round(SG[int(np.argmax(L))]),end=' | ')
    except Exception as e: print(e)
print()
