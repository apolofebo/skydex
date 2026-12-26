"""Eclipse shapes (K2, TESS) fitted together with the Gaia velocity orbit: inclination, companion radius and surface brightness."""
import numpy as np,json,emcee
from astropy.io import fits
P,E0=3.236933,2457431.5514;MS,RS,G=1.98841e33,6.957e10,6.674e-8;K,sK=65.2,.8;rng=np.random.default_rng(1);out={}
def load():
    L={}
    for s in('0042','0043','0070'):
        d=fits.open(f'q{s}.fits')[1].data;f=d['SAP_FLUX'].astype(float);t=d['TIME'].astype(float)+2457000-E0;g=np.isfinite(f)&np.isfinite(t)&((d['QUALITY']&(1|2|4|8|16|32|128|2048|4096|16384))==0);L['T'+s]=(t[g],f[g]/np.median(f[g]))
    d=fits.open('k2.fits')[1].data;f=d['PDCSAP_FLUX'].astype(float);t=d['TIME'].astype(float)+2454833-E0;g=np.isfinite(f)&np.isfinite(t)&((d['SAP_QUALITY']&~(16384|524288))==0);L['K2']=(t[g],f[g]/np.median(f[g]));return L
def folded(L,keys,ph,exc=.075,hw=.3,bw=.0105):
    X=[];Y=[];N=[];n=0
    for k in keys:
        t,f=L[k]
        for c in range(int(t.min()/P)-1,int(t.max()/P)+2):
            x=t-(c+ph)*P;w=abs(x)<hw;x,y=x[w],f[w];o=abs(x)>exc;dt=np.median(np.diff(t))
            if min((o&(x<0)).sum(),(o&(x>0)).sum())<.6*(hw-exc)/dt or (~o).sum()<.75*2*exc/dt:continue
            for _ in range(3):
                p=np.polyfit(x[o],y[o],2);r=y-np.polyval(p,x);s=1.4826*np.median(abs(r[o]));o&=abs(r)<4*s
            q=y/np.polyval(p,x)
            X+=list(x);Y+=list(q);N+=[n]*len(x);n+=1
    X,Y,N=map(np.array,(X,Y,N));b=np.arange(-.147,.1471,bw);R=[]
    for c in b:
        w=abs(X-c)<bw/2
        if w.sum()<4:continue
        m=np.median(Y[w]);R.append((X[w].mean(),np.mean(Y[w][abs(Y[w]-m)<5*1.4826*np.median(abs(Y[w]-m))+1e-9]),Y[w].std(ddof=1)/w.sum()**.5))
    return np.array(R),n
mu,wg=np.polynomial.legendre.leggauss(40);rr=(mu+1)/2;wg=wg/2
tn,tw=np.polynomial.legendre.leggauss(24)
def loss(z,k,u1,u2=.2):
    """light hidden from a disc of radius 1 by a dark disc of radius k at distance z; nodes follow the hidden region"""
    z=np.abs(z);lo=np.clip(np.abs(z-k),0,1);hi=np.clip(z+k,0,1);F=lambda r:(lambda m:np.pi*((1-u1-u2)*r*r+(u1+2*u2)*2/3*(1-m**3)-u2/2*(1-m**4)))(np.sqrt(np.clip(1-r*r,0,1)))
    c0=np.where(k>z,F(np.minimum(np.maximum(k-z,0),1)),0);h=((hi-lo)/2)[:,None];th=tn*np.pi/2;r=((hi+lo)/2)[:,None]+h*np.sin(th);c=(r*r+(z*z)[:,None]-k*k)/(2*r*np.maximum(z,1e-9)[:,None]);a=np.arccos(np.clip(c,-1,1));m=np.sqrt(np.clip(1-r*r,0,1))
    return (c0+np.where(hi>lo,(2*a*r*(1-u1*(1-m)-u2*(1-m)**2)*h*np.cos(th)*np.pi/2*tw).sum(1),0))/(np.pi*(1-u1/3-u2/6))
def model(x,exp,k,b,aR,J,u,uc,second):
    q=(x[:,None]+exp*np.linspace(-.42,.42,7)[None]).ravel();ci=b/aR;th=2*np.pi*q/P;z=aR*np.sqrt(np.sin(th)**2+(ci*np.cos(th))**2);lum=J*k*k
    l=(lum*loss(z/k,1/k,*uc) if second else loss(z,k,*u))/(1+lum);return 1-l.reshape(len(x),-1).mean(1)
EXP=dict(T=600/86400,K=1800/86400);U2=dict(T=.28,K=.30);UC=dict(T=(.43,.24),K=(.60,.13))
if __name__=='__main__':
    L=load();D={}
    for b,keys in(('T',['T0042','T0043','T0070']),('K',['K2'])):
        for s in(0,1):
            D[b,s],n=folded(L,keys,.5*s);d=D[b,s];print(b,s,'events',n,'min flux',d[:,1].min(),'err',np.median(d[:,2]));out[f'{b}{s}']=dict(events=n,depth=1-d[:,1].min())
    def fit(p,ret=False):
        """R1, M1, k, b, J_T, J_K, u1_T, u1_K, dt_T, dt_K (min)"""
        R1,M1,k,b,JT,JK,uT,uK,dT,dK=p
        if not(.8<R1<3 and .7<M1<2 and .05<k<1 and 0<=b<1+k and 0<JT<1.5 and 0<JK<1.5 and 0<uT<.8 and 0<uK<.8):return (None if ret else -np.inf)
        fm=P*86400*(K*1e5)**3/2/np.pi/G/MS;M2=.7
        for _ in range(12):
            a=(G*MS*(M1+M2)*(P*86400)**2/4/np.pi**2)**(1/3)/RS;si=np.sqrt(max(1e-3,1-(b*R1/a)**2));M2=(fm*(M1+M2)**2)**(1/3)/si
        c=0;m={}
        for (bd,s),d in D.items():
            J,u,dt=(JT,uT,dT) if bd=='T' else (JK,uK,dK);y=model(d[:,0]-dt/1440,EXP[bd],k,b,a/R1,J,(u,U2[bd]),UC[bd],s);m[bd,s]=y;sg=np.hypot(d[:,2],FL[bd]);c+=(((d[:,1]-y)/sg)**2).sum()
        if ret:return dict(M2=M2,a=a,inc=np.degrees(np.arccos(b*R1/a)),R2=k*R1,chi2=c,n=sum(len(d) for d in D.values())),m
        return -.5*c+PR[0]*(-.5*((R1-1.87)/.09)**2)-.5*((M1-1.19)/.08)**2-.5*((uT-.24)/.08)**2-.5*((uK-.34)/.08)**2
    from scipy.optimize import minimize
    FL=dict(T=1e-4,K=2e-4);PR=[1.];p0=np.array([1.87,1.19,.36,1.12,.27,.2,.24,.34,0,0]);st=np.array([.05,.05,.02,.03,.03,.03,.05,.05,.5,.5])
    N='R1 M1 k b J_T J_K u_T u_K dt_T dt_K'.split()
    for nm,pr in(('radius prior',1.),('no radius prior',0.)):
        PR[0]=pr
        for it in range(3):
            r=min((minimize(lambda q:min(1e9,-2*fit(p0+q*st)),rng.normal(0,.7,10),method='Powell',options=dict(maxiter=30)) for _ in range(3)),key=lambda r:r.fun);pb=p0+r.x*st;i,m=fit(pb,True)
            pull={b:np.concatenate([(D[b,s][:,1]-m[b,s])/np.hypot(D[b,s][:,2],FL[b]) for s in(0,1)]) for b in 'TK'}
            z={b:(v**2).mean() for b,v in pull.items()};
            if max(z.values())<1.15:break
            for b in 'TK':
                if z[b]>1.1:FL[b]=np.hypot(FL[b],np.median(np.concatenate([D[b,s][:,2] for s in(0,1)])))*z[b]**.5
        print(nm,'best',dict(zip(N,np.round(pb,3))),{a:round(float(v),3) for a,v in i.items()},'red',z,'floor',FL)
        S=emcee.EnsembleSampler(40,10,fit);x=pb+.1*st*rng.normal(size=(40,10));S.run_mcmc(x,4000);c=S.get_chain(discard=1500,thin=25,flat=True);dv=[fit(p,True)[0] for p in c];q=lambda v:[float(a) for a in np.percentile(v,[2.5,16,50,84,97.5])]
        o={n:q(c[:,j]) for j,n in enumerate(N)};o.update({a:q([g[a] for g in dv]) for a in('M2','inc','R2','a')});o['best']=dict(zip(N,pb.tolist()));o['chi2']=i['chi2'];o['n']=i['n'];o['floor']=dict(FL);o['share_grazing']=float((c[:,3]>1-c[:,2]).mean());out[nm]=o
        for a,v in o.items():print('  ',a,np.round(v,3) if isinstance(v,list) else v)
        if pr:
            rows=[(b,s,24*d[0],100*d[1],100*np.hypot(d[2],FL[b]),100*y) for (b,s),dd in D.items() for d,y in zip(dd,m[b,s])]
            open('eclipse_fold.csv','w').write('data,second_eclipse,hours,flux_percent,err,model_percent\n'+'\n'.join(f'{"TESS" if r[0]=="T" else "K2"},{r[1]},{r[2]:.3f},{r[3]:.4f},{r[4]:.4f},{r[5]:.4f}' for r in rows))
    json.dump(out,open('eclipses.json','w'),indent=1,default=float)
