"""blind search for one pattern speed shared by several rings: visits 1, 2, F162M and F140M together. moon5.py real|SEED. false alarm level from random phases (one phase per wave and data set)"""
import sys; from ml import *
INF=dict(INFL,f162=(1.,.1)); EPO={'v1':0.,'f162':247.197,'v2':247.197,'f140':2461321.6055-2460708.568074}; I0=pickle.load(open('work/wC/fine_v1.pkl','rb'))['I0']
MASK=[('delta',2,-1),('delta',23,-1),('delta',44,-1),('delta',19,1),('delta',40,1),('delta',1,1),('delta',2,1),('epsilon',24,1),('epsilon',14,-1),('epsilon',12,1),('epsilon',26,-1),('epsilon',1,1),('epsilon',2,1),('epsilon',3,-1),('eta',3,-1),('gamma',6,-1),('gamma',3,-1),('gamma',1,1),('gamma',2,1),('epsilon',23,1),('epsilon',25,1),('epsilon',16,-1)]
WID=dict(zip(RN,[2.,2.5,2.5,7.5,8.,2.,3.38,4.98,2.,58.6])); USE=[r for r in RN if r!='lambda']; MM=60
def build(rng=None,mask=True):
    Z={}
    for e in EPO:
        raw={(r,k):np.array([ (pick(e,RN.index(r),m,k) or (np.nan,np.nan)) for m in range(2,MM+1)]) for r in USE for k in (-1,1)}
        for (r,k),q in raw.items():
            z=q[:,0]/I0[RN.index(r)]*100; s=abs(q[:,1])*INF[e][0]/I0[RN.index(r)]*100; ms=np.arange(2,MM+1)
            if r not in ('gamma','delta','epsilon'):
                g=raw['gamma',k][:,0]; u=(ms>=5)&np.isfinite(z)&np.isfinite(g); w=1/s**2
                for _ in range(5): c=(w[u]*np.conj(g[u])*z[u]).sum()/(w[u]*abs(g[u])**2).sum(); d=abs(z-c*g); w=1/(s**2+d**2+np.nanmedian(d[u])**2)
                z=np.where(np.isfinite(g),z-c*g,z)
            for i,m in enumerate(ms):
                nb=(abs(ms-m)<=8)&(ms!=m)&(ms>=4); f=np.nanmedian(abs(z[nb]))/1.1774; sg=max(np.hypot(f,0),s[i].real); 
                if m<5: sg=max(sg,abs(z[i]))                 # low m are not trusted
                if np.isfinite(z[i]) and not (mask and (r,m,k) in MASK): Z[e,r,int(m),k]=(z[i]*(np.exp(1j*rng.uniform(0,6.283)) if rng else 1),sg)
    return Z
def scan(Z,lo=560.,hi=1480.,step=.004,chunk=15.,dl=2.):
    lam=np.arange(0,360,dl); best=[]; T={}
    for r in USE:
        i=RN.index(r)
        for k in (-1,1):
            for m in range(2,MM+1):
                if ('v1',r,m,k) not in Z: continue
                wr0=(m*ND[i]+k*KP[i])/m; dns=150*(1.5*ND[i]/RA[i]*(m+k))/m; T[r,m,k]=(wr0,dns,i)
    for a in np.arange(lo,hi,chunk):
        ns=np.arange(a,min(a+chunk,hi),step); num=np.zeros((len(ns),len(lam)),'f4'); den=np.zeros(len(ns))
        for (r,m,k),(w0,dn,i) in T.items():
            s=slice(*np.searchsorted(ns,(w0-dn,w0+dn))); n=ns[s]
            if not len(n) or (n.mean()<ND[i])!=(k<0): continue
            da=m*(w0-n)/(1.5*ND[i]/RA[i]*(m+k)); D=abs(da); amp=100*.517/np.maximum(abs(D-29.),1.5)/58.6 if r=='epsilon' else (.1 if r=='eta' else 1.)*24.3/(WID[r]*np.hypot(D,.6)); amp=amp*np.where((da>0)==(k<0),-1.,1.)
            c=0
            for e in EPO:
                if (e,r,m,k) in Z: z,sg=Z[e,r,m,k]; c=c+z*np.exp(1j*np.radians((m*n*EPO[e])%360))/sg**2; den[s]+=amp**2/sg**2
            c=c*amp; E=np.radians(m*lam); num[s]+=(c.real[:,None]*np.cos(E)[None]-c.imag[:,None]*np.sin(E)[None]).astype('f4')
        o=num.argmax(1); mx=num[np.arange(len(ns)),o]; best.append(np.c_[ns,np.where(den>0,mx/np.sqrt(np.maximum(den,1e-9)),0),mx/np.maximum(den,1e-9),lam[o],den])
    return np.concatenate(best),T
def show(B,T,Z,N=8):
    seen=[]
    for q in np.argsort(-B[:,1]):
        if any(abs(B[q,0]-x)<1. for x in seen): continue
        seen.append(B[q,0]); ns=B[q,0]; mu=B[q,2]/47000.**2; L=[(r,m,k,m*(w0-ns)/(1.5*ND[i]/RA[i]*(m+k))) for (r,m,k),(w0,dn,i) in T.items() if abs(ns-w0)<dn and (ns<ND[i])==(k<0)]; L=sorted(L,key=lambda t:abs(t[3]))[:4]
        print('%9.3f S/N %.1f R %.0f km | '%(ns,B[q,1],(max(mu,1e-20)/4.825e-14)**(1/3.)),', '.join('%s %d%s %+.0f km (S/N v1 %.1f, f140 %.1f)'%(r,m,'-+'[int(k>0)],d,*[abs(Z[e,r,m,k][0])/Z[e,r,m,k][1] if (e,r,m,k) in Z else 0 for e in ('v1','f140')]) for r,m,k,d in L)); 
        if len(seen)>=N: break
if __name__=='__main__':
    import time; t=time.time(); a=sys.argv[1]
    if a in('real','unmasked'):
        Z=build(mask=a=='real'); B,T=scan(Z); np.save(X+'moon5_%s.npy'%a,B); print(a,'%.0f s'%(time.time()-t)); show(B,T,Z)
    else:
        for s in map(int,a.split(',')): Z=build(np.random.default_rng(s)); B,T=scan(Z); print('random',s,'max S/N %.2f; peaks above 6: %d'%(B[:,1].max(),len(set(np.round(B[B[:,1]>6,0])))),'%.0f s'%(time.time()-t),flush=True)
