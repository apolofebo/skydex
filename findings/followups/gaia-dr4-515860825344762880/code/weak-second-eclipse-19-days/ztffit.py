"""Do odd and even eclipses differ in ZTF? Shared shape against separate time, depth and width; random relabelling as control."""
import pandas as pd,numpy as np,json
from scipy.optimize import least_squares
P0,T0=19.23413,2458652.03
z=pd.read_csv('ztf.csv');z=z[z.catflags==0].copy();z['f']=10**(-.4*(z.mag-z.groupby('oid').mag.transform('median')));z['s']=z.magerr*z.f*.921
z=z[z.filtercode.isin(['zg','zr'])];z['n']=np.round((z.hjd-T0)/P0).astype(int);z['x']=z.hjd-T0-z.n*P0;z=z[abs(z.x)<3].copy();gb=(z.filtercode=='zg').values.astype(int);n=z.n.values;x=z.x.values;f=z.f.values;s=np.hypot(z.s.values,np.where(gb==1,.05,.03))
def sh(u,w,q):return np.exp(-(abs(u/w))**q)
# base: dT,dP(1e-3 d),dr,dg,w,q ; extra for the odd family: time, r depth, g depth, log width
def res(p,fam,use):
    e=np.zeros(4);e[use]=p[6:];o=fam;c=p[0]+n*p[1]*1e-3+o*e[0];d=np.where(gb==1,p[3]+o*e[2],p[2]+o*e[1]);w=p[4]*np.exp(o*e[3]);return (1-d*sh(x-c,w,p[5])-f)/s
def fit(fam,use=()):
    use=list(use);p0=np.r_[[.03,0,.5,.55,.35,2.2],np.zeros(len(use))];r=least_squares(res,p0,args=(fam,use),loss='soft_l1',x_scale=np.r_[[.02,.5,.05,.05,.05,.3],np.array([.02,.05,.05,.1])[use]]);return r
O={};fam=(n%2).astype(float);a=fit(fam);b=fit(fam,(0,1,2,3));cov=np.linalg.inv(b.jac.T@b.jac)*2*b.cost/(len(x)-10);er=np.sqrt(np.diag(cov));ec=np.sqrt(np.diag(np.linalg.inv(a.jac.T@a.jac))*2*a.cost/(len(x)-6))
print('n',len(x),'cost shared',2*a.cost,'separate',2*b.cost,'gain',2*(a.cost-b.cost));print('shared',a.x.round(4),ec.round(4));print('odd minus even: time d, r depth, g depth, ln width',b.x[6:].round(4),er[6:].round(4))
O.update(n=len(x),gain=2*(a.cost-b.cost),shared=a.x.tolist(),shared_err=ec.tolist(),odd_minus_even=b.x[6:].tolist(),err=er[6:].tolist(),scale=2*a.cost/(len(x)-6),P=P0+a.x[1]*1e-3,P_err=ec[1]*1e-3,T0=T0+a.x[0],T0_err=ec[0])
q=abs(x)<.6;ne=len(set(n[q&(n%2==0)]));no=len(set(n[q&(n%2==1)]));O['events']=(ne,no);print('events',ne,no,'P',O['P'],O['P_err'])
rng=np.random.default_rng(3);N=np.unique(n);G=[];D=[]
for _ in range(300):
    m=dict(zip(N,rng.integers(0,2,len(N))));ff=np.array([m[k] for k in n],float);r=fit(ff,(0,1,2,3));G.append(2*(a.cost-r.cost));D.append(r.x[6:])
G=np.array(G);D=np.array(D);O['control']=dict(share_ge=float((G>=O['gain']).mean()),median=float(np.median(G)),p95=float(np.percentile(G,95)),scatter=(1.4826*np.median(abs(D-np.median(D,0)),0)).tolist());print(O['control'])
json.dump(O,open('ztffit.json','w'),indent=1,default=float)
