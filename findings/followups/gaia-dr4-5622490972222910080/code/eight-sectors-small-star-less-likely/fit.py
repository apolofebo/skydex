import numpy as np,json,emcee
from lc import *
from scipy.optimize import least_squares
O={}
def prep(raw,P,T):
    D=[];
    for s,t,f,sd in clean(raw,P,T):
        k=abs((t-T+P/2)%P-P/2)<.35;n=8 if s>40 else 1      # half-hour noise level: bins of eight 200-s points in the clean part
        q=f[~k];q=q[:len(q)//n*n].reshape(-1,n).mean(1);red=q.std()*np.sqrt(n);D.append((s,t[k],f[k],max(sd,red),1800 if s<30 else 200))
    return D
def fitall(D,free=(1,1,1,1,1),p0=(6.32655,1519.47,.105,10.5,.2)):
    def res(p):return np.concatenate([(f-model(t,*p,ex))/e for s,t,f,e,ex in D])
    r=least_squares(res,p0,x_scale=[1e-4,1e-3,1e-3,.5,.2],bounds=([6.3,1519,.01,2,0],[6.35,1520,.3,30,1.1]));return r,res
if __name__=='__main__':
    raw=load();D=prep(raw,P0,T0);print([(d[0],len(d[1]),round(d[3]*1e3,2)) for d in D]);r,res=fitall(D);print(r.x,2*r.cost,len(r.fun));P,T=r.x[:2]
    T+=round((2500-T)/P)*P if 0 else 0;D=prep(raw,P,T);r,res=fitall(D,p0=r.x)
    lp=lambda p:-np.inf if not(0<p[4]<1.1 and .02<p[2]<.3 and 2<p[3]<30) else -.5*(res(p)**2).sum()
    rng=np.random.default_rng(1);c=r.x+rng.normal(size=(24,5))*[2e-6,5e-4,5e-4,.2,.08];c[:,4]=abs(c[:,4]);S=emcee.EnsembleSampler(24,5,lp);S.run_mcmc(c,1200);x=S.get_chain(discard=400,flat=True)
    np.save('chain.npy',x[::5]);q=np.percentile(x,[16,50,84,2.5,97.5],axis=0);print(q);O=dict(best=r.x.tolist(),chi2=2*r.cost,n=len(r.fun),q=q.tolist())
    rho=3*np.pi*x[:,3]**3/(6.674e-8*(x[:,0]*86400)**2);O['rho']=np.percentile(rho,[2.5,16,50,84,97.5]).tolist();print('rho',O['rho'])
    # each transit: free depth with the shape fixed; odd/even; each sector
    b=r.x;E={}
    for s,t,f,e,ex in D:
        N=np.round((t-b[1])/b[0]);m=1-model(t,*b,ex)
        for n in np.unique(N):
            i=N==n
            if (m[i]>.005).sum()<(20 if s>40 else 4) or (m[i]==0).sum()<20*(s>40):continue
            A=np.c_[m[i],np.ones(i.sum())];C=np.linalg.inv(A.T@A)*e*e;a=C@A.T@(1-f[i])/e**2
            # timing
            g=np.linspace(-.03,.03,61);x2=[]
            for d in g:
                M=np.c_[1-model(t[i]-d,*b,ex),np.ones(i.sum())];x2.append((((1-f[i])-M@np.linalg.lstsq(M,1-f[i],rcond=None)[0])**2).sum()/e**2)
            x2=np.array(x2);j=x2.argmin();w=np.exp(-.5*(x2-x2.min()));mu=(w*g).sum()/w.sum();E[int(n)]=dict(sector=s,scale=a[0],err=C[0,0]**.5,dt_min=mu*1440,dt_err=((w*(g-mu)**2).sum()/w.sum())**.5*1440)
    d0=1e3*(1-model(np.array([b[1]]),*b,200)[0]);O['mid_depth_ppt']=d0
    for n in E:print(n,E[n]['sector'],'depth %.2f +- %.2f ppt'%(E[n]['scale']*d0,E[n]['err']*d0),'dt %.1f +- %.1f min'%(E[n]['dt_min'],E[n]['dt_err']))
    O['transits']=E;wm=lambda K:(lambda v,w:(d0*(v*w).sum()/w.sum(),d0*w.sum()**-.5))(np.array([E[n]['scale'] for n in K]),np.array([E[n]['err']**-2 for n in K]))
    O['odd']=wm([n for n in E if n%2]);O['even']=wm([n for n in E if n%2==0]);O['old']=wm([n for n in E if E[n]['sector']<100]);O['new']=wm([n for n in E if E[n]['sector']>100]);print({k:O[k] for k in('odd','even','old','new')},'mid',d0)
    json.dump(O,open('fit.json','w'),indent=1,default=float)
