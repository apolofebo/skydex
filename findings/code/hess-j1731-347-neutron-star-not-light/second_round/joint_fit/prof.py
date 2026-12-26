# prof.py: penalised profile likelihood of the mass
from main import *; from scipy.optimize import minimize
W14=np.delete(H0-L0,1)
def rlim(M):
    r=np.arange(6.,20.,.002); z,lg=zlg(M,r); k=(r>2.9*GM*M+.002)&(lg>13.7005)&(lg<14.8995); return r[k][0],r[k][-1]
def fitM(j,M,starts,nr=3):
    """lowest -2 ln P at mass M; starts: list of 14-vectors"""
    a,b=rlim(M); lo=np.delete(L0,1); hi=np.delete(H0,1); lo[1],hi[1]=a,b; w=hi-lo; h=2e-4; best=(None,np.inf); I=np.arange(13)
    def fg(u):
        X=np.repeat(u[None],27,0); X[1+2*I,I]+=h; X[2+2*I,I]-=h; X=np.clip(X,0,1); Y=lo+X*w; l=j.lp(np.insert(Y,1,M,axis=1)); l=np.where(np.isfinite(l),l,-1e5); return -2*l[0],-2*(l[1::2]-l[2::2])/(X[1+2*I,I]-X[2+2*I,I])
    for x in starts:
        u=np.clip((np.delete(x,1)-lo)/w,.0008,.9992)
        for r in range(nr):
            o=minimize(fg,u,jac=True,method='L-BFGS-B',bounds=[(.0003,.9997)]*13,options=dict(maxiter=200,ftol=1e-10)); d=np.abs(o.x-u).max(); u=np.clip(o.x,.0008,.9992)
            if d<1e-4: break
        if o.fun<best[1]: best=(np.insert(lo+o.x*w,1,M),o.fun)
    return best
def starts_from(ch,lp,M,n=2,dm=.06):
    k=np.where(abs(ch[:,1]-M)<dm)[0]
    if len(k)==0: k=np.argsort(abs(ch[:,1]-M))[:200]
    o=k[np.argsort(-lp[k])]; s=[ch[o[0]]]
    for i in o[1:]:   # further starts that differ in distance or dust
        if len(s)>=n: break
        if min(abs(ch[i,4]-q[4])+3*abs(ch[i,12]-q[12]) for q in s)>.35: s.append(ch[i])
    return s
def curve(j,ch,lp,grid,n=2):
    P=[fitM(j,M,starts_from(ch,lp,M,n)) for M in grid]
    for sweep in (range(1,len(grid)),range(len(grid)-2,-1,-1)):
        for i in sweep:
            k=i-1 if sweep.step>0 else i+1; b=fitM(j,grid[i],[P[k][0]],2)
            if b[1]<P[i][1]: P[i]=b
    return P
def ranges(g,c):
    f=np.linspace(g[0],g[-1],4001); from scipy.interpolate import PchipInterpolator as Pc; y=Pc(g,c)(f); m=y.min(); o=[float(f[y.argmin()])]
    for d in (1.,3.84): k=np.where(y-m<=d)[0]; o+=[float(f[k[0]]),float(f[k[-1]])]
    return o
if __name__=='__main__':
    import warnings; warnings.filterwarnings('ignore'); at=dict(c='carbatm',n='nsx')[sys.argv[1]]
    g=np.r_[.5,.6,.7,.77,.85,.95,1.05,1.15,1.25,1.35,1.4,1.5,1.6,1.75,1.9,2.05,2.2]
    for nm in sys.argv[2:]:
        t=time.time(); j=joint(nm,at); j.L0[1]=.3; ch=None
        o,ch,lp=run('x',j,n=3000,burn=800,seed=3,quiet=True,save=False); P=curve(j,ch,lp,g,int(os.environ.get('NST','2'))); c=np.array([p[1] for p in P]); r=ranges(g,c); L=lambda m:float(np.interp(m,g,c))
        d=dict(name=f'{sys.argv[1]}_{nm}'+os.environ.get('SUF',''),M=g.tolist(),m2lnP=(c-c.min()).round(2).tolist(),best=r[0],r68=r[1:3],r95=r[3:5],LR=round((L(.77)-L(1.4)),2),D=[round(float(p[0][4]),2) for p in P],R=[round(float(p[0][2]),1) for p in P],t=round(time.time()-t))
        print(d['name'],'best %.2f 68%% %.2f-%.2f 95%% %.2f-%.2f'%tuple(r),'-2lnL(.77)+2lnL(1.4)=%.2f -> L(1.4)/L(.77)=%.1f'%(d['LR'],np.exp(d['LR']/2)),'chain best',round(-2*lp.max()-c.min(),2),'t',d['t']); print('   ',dict(zip(g.tolist(),d['m2lnP'])),'D',d['D'],'R',d['R'],flush=True); open('prof.jsonl','a').write(json.dumps(d)+'\n')
