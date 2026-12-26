"""envelope position of both families at six dates with errors (noise + leaving out waves), straight-line drift"""
from arc24 import *
ep=['f23','f24','v1','f162','v2','f140']; INF=dict(f23=1.5,f24=1.3,v1=1,f162=1.3,v2=1.6,f140=1.3); t=np.array([T[s]-T['v1'] for s in ep]); rng=np.random.default_rng(5)
for lo,hi in ((21,60),(21,40),(41,60),(12,60)):
    ms=np.arange(lo,hi+1); sl=[]
    for k in (1,-1):
        Z={s:amps(s,k,ms) for s in ep}; w1=sum(np.sqrt(env(Z[s][0],ms)) for s in ('v1','v2'))  # reference: visit 1 only below
        E1=env(Z['v1'][0],ms); L=[];Er=[];C=[]
        for s in ep:
            if s=='v1': L.append(0.);Er.append(1e-3);C.append(1.);continue
            z,e=Z[s]; d,c,_=lag(E1,env(z,ms)); b=[]
            for _ in range(200):
                q=rng.random(len(ms))<.5; zz=np.where(q,z,0); z1=np.where(q,Z['v1'][0],0); n=(rng.standard_normal(len(ms))+1j*rng.standard_normal(len(ms)))*e*INF[s]; b.append(lag(env(z1,ms),env(zz+n*q,ms))[0])
            b=np.array(b); L.append(d);C.append(c);Er.append(max(4.,(np.percentile(b,84)-np.percentile(b,16))/2/np.sqrt(2)))
        L=np.array(L);Er=np.array(Er); u=np.array([i for i in range(6) if i!=2]); a=(t[u]*L[u]/Er[u]**2).sum()/(t[u]**2/Er[u]**2).sum(); sa=1/np.sqrt((t[u]**2/Er[u]**2).sum()); ch=(((L[u]-a*t[u])/Er[u])**2).sum(); sl.append((a*365.25,sa*365.25)); print('m %d-%d k=%+d'%(lo,hi,k),' '.join('%s %+.0f±%.0f (r %.2f)'%(s,l,e,c) for s,l,e,c in zip(ep,L,Er,C)),'| drift %.1f ± %.1f deg/yr, chi2 %.1f/4'%(a*365.25,sa*365.25,ch))
    print('   difference of the two families %.1f ± %.1f deg/yr'%(sl[0][0]-sl[1][0],np.hypot(sl[0][1],sl[1][1])))
