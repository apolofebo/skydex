import pandas as pd,numpy as np
from scipy.optimize import least_squares
from astropy.time import Time
def L(i,a,b): d=pd.read_pickle(f'zp/bed_{i}.pkl'); d=d[(d.n==0)&(d.mjd>a)&(d.mjd<b)].copy(); d['eF']=np.hypot(d.eF*1.17,3); return d
def tr(t,t1,t2,t3,t4): return np.interp(t,[t1,t2,t3,t4],[1,0,0,1])
def fit(i,a,b,p0,art,n=60):
    d=L(i,a,b); t=d.mjd.values; g=(d.b=='g').values
    def m(p):
        ko=p[:-6]; q=p[-6:]  # Pegel g,r; Rest g,r; Steigung g,r
        t1,t2,t3,t4=(ko if art=='voll' else [ko[0],ko[0]+abs(ko[1]),9e4,9e4+1] if art=='ein' else [0,1,ko[0]-abs(ko[1]),ko[0]])
        s=tr(t,t1,t2,t3,t4); A=np.where(g,q[0],q[1])*(1+np.where(g,q[4],q[5])*(t-t.mean())/100); R=np.where(g,q[2],q[3]); return R+(A-R)*s
    f=lambda p,F,e:(m(p)-F)/e; x0=list(p0)+[90,90,0,0,0,0]; F,e=d.F.values,d.eF.values
    best=min((least_squares(f,list(np.array(p0)+np.array(v))+x0[-6:],args=(F,e),loss='soft_l1',x_scale=[5]*len(p0)+[10,10,5,5,.1,.1]) for v in np.random.default_rng(2).normal(0,6,(12,len(p0)))),key=lambda r:r.cost); rng=np.random.default_rng(1); B=[]
    for _ in range(n): k=rng.integers(0,len(F),len(F)); 
    M=m(best.x); r=F-M; B=[least_squares(f,best.x,args=(M+rng.permutation(r),e),loss='soft_l1',x_scale=[5]*len(p0)+[10,10,5,5,.1,.1]).x for _ in range(n)]
    print(i,art,'n',len(F),[f'{v:.1f}±{s:.1f}' for v,s in zip(best.x,np.std(B,0))]); return best.x
a=0 #('E2107d',60120,60470,[60222,60246,60308,60320],'voll')



fit('E2408d',60880,61076,[61015,30],'ein'); fit('E0045',60480,60860,[60560,60585,60700,60780],'voll')
d=L('E2107d',61100,61400); print(d[['b','mjd','F','eF','k']].round(1).to_string()); z=L('E2107d',60925,61076); print(z.groupby('b').F.describe().round(1))
