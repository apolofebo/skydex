"""Three checks: (1) is the second eclipse as deep as the shape of the first one demands; (2) the same dip at control phases; (3) TESS timing of the second eclipse."""
import numpy as np,json,orbit as o
from scipy.optimize import least_squares
from multiprocessing import Pool
D=o.load();c0,p=o.fit(D);O={};HB={b:0 for b in o.B}
def m2(q,b,t):  # q[19] scales the second eclipse only
    P=o.P0+q[0]*1e-3;tc=o.TT-o.REF+38*o.P0+q[1];x=((t-tc)/P+.25)%1-.25;m=o.model(q[:19],b,t);n=q[13+o.B.index(b)];return np.where(x>.25,n-(n-m)*q[19],m)
r2=lambda q:np.concatenate([(D[b][1]-m2(q,b,D[b][0]))/D[b][2] for b in o.B])
lo,hi,sc=np.r_[o.lo,-5],np.r_[o.hi,5],np.r_[o.sc,.1]
best=None
for A0 in(.7,1.,1.4):
    for ci in(.01,.035):
        q=np.r_[p,A0];q[4]=ci;r=least_squares(lambda y:r2(q+y*sc),np.zeros(20),loss='soft_l1',f_scale=2.,bounds=((lo-q)/sc,(hi-q)/sc))
        if best is None or r.cost<best[0]:C=np.linalg.pinv(r.jac.T@r.jac);best=(r.cost,q+r.x*sc,np.sqrt(np.diag(C))*sc)
print('free scale of second eclipse',best[1][19],'+-',best[2][19],'gain',2*(c0-best[0]),'k from first eclipse alone',best[1][3],best[2][3]);O['scale_second']=(best[1][19],best[2][19]);O['k_first_only']=(best[1][3],best[2][3])
q=np.r_[p,0.];r=least_squares(lambda y:r2(np.r_[p+y*o.sc,0.]),np.zeros(19),loss='soft_l1',f_scale=2.,bounds=((o.lo-p)/o.sc,(o.hi-p)/o.sc));O['gain_second']=2*(r.cost-c0);print('gain of having a second eclipse',O['gain_second'])
# depth of the same dip at control phases, per band, all data
import pandas as pd
z=pd.read_csv('b_ztf.csv');z=z[z.catflags==0].copy();z['f']=10**(-.4*(z.mag-z.groupby('oid').mag.transform('median')));g=pd.read_csv('b_gaia.csv');P=o.P0+p[0]*1e-3;tc=o.TT+38*o.P0+p[1];S={b:(z[z.filtercode==b].hjd.values,z[z.filtercode==b].f.values) for b in o.B[:3]}
for b in o.B[3:]:k=g[b+'_flux']>0;S[b]=(g.g_obs_time.values[k]+2455197.5,(g[b+'_flux']/g[b+'_flux'].median()).values[k])
s0=.5+2*p[5]/np.pi
tt=np.linspace(-1.6,1.6,321);T={b:1-o.model(p,b,tt+tc+s0*P-o.REF)/p[13+i] for i,b in enumerate(o.B)}
def depth(b,c):
    t,f=S[b];u=(((t-tc)/P-c+.5)%1-.5)*P;x=abs(((t-tc)/P+.5)%1-.5)*P;m=(abs(u)<4)&(x>1.1);u,f=u[m],f[m];t0=T[b]/T[b].max();A=np.stack([-np.interp(u,tt,t0,left=0,right=0),np.ones(len(u))],1);w=np.ones(len(u))
    if (A[:,0]<-.5).sum()<3:return np.nan,np.nan
    for _ in range(8):y=np.linalg.lstsq(A*w[:,None],f*w,rcond=None)[0];r=f-A@y;sd=1.4826*np.median(abs(r));w=1/np.sqrt(1+(r/(2*sd))**2)
    return y[0],sd*np.sqrt(np.linalg.inv(A.T@A)[0,0])
C=np.r_[np.arange(.07,.44,.01),np.arange(.56,.935,.01)];R=[]
for b in o.B:
    a=depth(b,s0);v=np.array([depth(b,c)[0] for c in C]);O[b]=dict(depth=a,predicted=T[b].max(),control_std=np.nanstd(v),control_max=np.nanmax(v),n=int(np.isfinite(v).sum()),controls=v.tolist());print(b,'depth %.3f+-%.3f'%a,'model %.3f'%T[b].max(),'controls std %.3f max %.3f'%(np.nanstd(v),np.nanmax(v)))
O['phase']=s0;O['C']=C.tolist();json.dump(O,open('cross.json','w'),indent=1,default=float)
