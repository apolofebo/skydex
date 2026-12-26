"""(b) family separation by phase motion, envelopes, shifts between dates"""
import sys,pickle; from an import *; tag=sys.argv[1]; static=len(sys.argv)>2 and sys.argv[2]=='E'; TH=np.radians(np.arange(360.)); rng=np.random.default_rng(1)
Z={}
for s in SETS:
    D=load(tag,s); sc=1. if s!='F140M' else .15; x,C=glob_fit(D,static,scale=sc); nb=2+static
    chol=np.linalg.cholesky(C); smp=(chol@rng.standard_normal((len(C),200))).T.reshape(200,3,nb,NN)
    for i,r in enumerate((1,2,3)):
        ap,am=fam(x[i]); np_,nm=fam(smp[:,i]); Z[s,NAMES[r]]=dict(p=ap,m=am,np=np_,nm=nm,E=four(x[i][2]) if static else None)
pickle.dump(Z,open(O+'a2_%s%s.pkl'%(tag,'E' if static else ''),'wb'))
def env(a,ms): return np.abs(field(a,ms,TH))**2
def cen(p): z=p@np.exp(1j*TH)/p.sum(); return np.degrees(np.angle(z))%360,abs(z)
for lo,hi in ((21,60),(26,60),(21,40),(41,60)):
    ms=np.arange(lo,hi+1); print('#### m',lo,hi)
    for ring in ('gamma','delta','eta'):
        for s in SETS:
            for k,nk in (('p','np'),('m','nm')):
                q=Z[s,ring]; p=env(q[k],ms); nz=env(q[nk],ms).mean(0); c,R=cen(p-nz)
                # chance: phases of the waves shuffled
                sh=np.array([cen(env(q[k]*np.exp(2j*np.pi*rng.random(90)),ms))[1] for _ in range(2000)]); jk=[]
                bl=np.array_split(ms,8); 
                for b in bl: jk.append(np.exp(1j*np.radians(cen(env(q[k],np.setdiff1d(ms,b)))[0])))
                jk=np.degrees(np.angle(np.array(jk)*np.exp(-1j*np.radians(c)))); je=np.sqrt(7/8*np.sum((jk-jk.mean())**2))
                if ring=='gamma' or (lo,hi)==(21,60): print('%-6s %-6s k=%s rms %.1f noise %.1f  centroid %.0f+-%.0f R %.2f  chance R p=%.4f  in 135-255: %.2f'%(ring,s,'+1' if k=='p' else '-1',(p.mean()/2)**.5,(nz.mean()/2)**.5,c,je,R,(sh>=R).mean(),(p-nz)[135:255].sum()/(p-nz).sum()),(p-nz).reshape(12,30).mean(1).round(0)/2)
