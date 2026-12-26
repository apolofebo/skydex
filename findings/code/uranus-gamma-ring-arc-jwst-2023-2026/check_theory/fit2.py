from core import *
rng=np.random.default_rng(3)
print('h check',[round(float(-1*S1*j*3.38*h(80/(3.38**2*j))),4) for j in (4,9,19,49)])
def best(P,K,keys,TT,out): L=np.array([ll(P,K,t,out) for t in TT]); return L
for m0,m1 in ((1,50),(1,20),(21,50),(1,10),(11,20),(21,35),(36,50),(51,60)):
    keys=keys_(m0,m1); P,s=phases(keys); TT=[law(keys,x) for x in SG]
    res=[]
    for fl in (10,20,30,40,50):
        K=conc(s,fl)
        for out in (.02,.1,.3,.5): L=best(P,K,keys,TT,out); res.append((L.max(),fl,out,SG[L.argmax()]))
    b=max(res); fl,out=b[1:3]; K=conc(s,fl); L=best(P,K,keys,TT,out); c=SG[L>L.max()-2]
    rnd=[]; 
    for _ in range(200): rnd.append(best(rng.uniform(-np.pi,np.pi,P.shape),K,keys,TT,out).max())
    m,k=arr(keys); X=np.arange(-1.7,1.7,.01)
    rad=np.array([ll(P,K,-S1*(m+k)*x,out) for x in X]); off=np.array([ll(P,K,k*S1*(m+k)*x,out) for x in X])
    # simulated data from law
    sim=[]
    for _ in range(60):
        kk=conc(s,fl); t=1/np.sqrt(np.maximum(kk,1e-3)); Q=np.radians(np.multiply.outer(law(keys,SG[L.argmax()]),T5))+rng.vonmises(0,np.maximum(kk,1e-4)); bad=rng.random(len(Q))<out; Q[bad]=rng.uniform(-np.pi,np.pi,(bad.sum(),5)); LL=best(Q,K,keys,TT,out); sim.append((LL.max(),SG[LL.argmax()]))
    sim=np.array(sim)
    print(m0,m1,len(keys),'best floor %d out %.2f Sigma %.0f (%.0f-%.0f) L %.1f'%(fl,out,SG[L.argmax()],c.min(),c.max(),L.max()),'random max mean %.1f sd %.1f max %.1f'%(np.mean(rnd),np.std(rnd),max(rnd)),'frozen %.1f radius %.1f@%.2f offset %.1f@%.2f'%(ll(P,K,0*m,out),rad.max(),X[rad.argmax()],off.max(),X[off.argmax()]),'sim L %.1f+-%.1f Sig %.1f+-%.1f'%(sim[:,0].mean(),sim[:,0].std(),sim[:,1].mean(),sim[:,1].std()),'S by floor(out .1)',[(r[1],int(r[3]),round(r[0],1)) for r in res if r[2]==.1],flush=True)
