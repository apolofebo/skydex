"""Step 2: one model for all eclipses and all Gaia velocities. Sidereal period (mean over a full turn of the axis, so slightly longer than the present time between main eclipses), one main-eclipse time, e, w and a steady turn of the long axis.
Each sector may have its own clock error (30 s) and its own share of stray light (0.5%)."""
import numpy as np,json,sys,pandas as pd,fit
from eb import *
from scipy.optimize import least_squares
P,T0=fit.P,fit.T0;TR=3000.   # w is quoted for BTJD 3000
v=pd.read_csv('rv.csv');v=v[v.valid].copy();v['b']=v.t+2455197.5-2457000
N='r1 r2 cosi ecosw esinw J u1 v1 L3 dT dP wdot K gamma'.split()+['clk5','clk32','clk98','clk110','sl5','sl32','sl98','sl110','jit0']
def tmid(p,n,k):
    """n-th main or second eclipse: phase angle f+w decides, so the sidereal period is the mean time between main eclipses"""
    e=np.hypot(p[3],p[4]);w0=np.arctan2(p[4],p[3]);i=np.arccos(p[2]);Ps=P+p[10];wd=p[11]*np.pi/180/365.25;Pa=Ps/(1-wd*Ps/2/np.pi)
    # periastron passages: strictly every Pa; first eclipse n=0 fixes the zero
    m=lambda w,k:Mof(conj(e,w,i,k),e)/2/np.pi
    w=lambda t:w0+wd*(t-TR)
    tp=T0+p[9]-Pa*m(w(T0),0);t=T0+n*Ps+(k*3.0)
    for _ in range(3):
        W=w(t);c=m(W,k)+W/2/np.pi;c0=m(w(T0),0)+w(T0)/2/np.pi   # M+w grows by one turn per sidereal period
        a=c-c0;a=a-np.round(a-(.46 if k else 0));t=tp+Pa*(m(w(T0),0))+(n+a)*Pa-(W-w(T0))/2/np.pi*Pa
    return t,W,e
def rv(p,t):
    e=np.hypot(p[3],p[4]);i=np.arccos(p[2]);wd=p[11]*np.pi/180/365.25;Ps=P+p[10];Pa=Ps/(1-wd*Ps/2/np.pi);w0=np.arctan2(p[4],p[3]);WT=w0+wd*(T0-TR)
    M=Mof(conj(e,WT,i,0),e)+2*np.pi*(t-T0-p[9])/Pa;E=kep(M,e);f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));w=w0+wd*(t-TR);return p[13]+p[12]*(np.cos(f+w)+e*np.cos(w))
def res(p,D,sd,V,use=(1,1),parts=False):
    r=[]
    for d in D:
        j=fit.S.index(d['s']);t,W,e=tmid(p,d['n'],d['k']);q=np.r_[p[:8],p[8]+p[18+j]];y=fit.shape(q,d,t+p[14+j]/86400,W,e);r.append((d['f']-fit.base(d,y))/sd[d['s']])
    rr=(V.v-rv(p,V.b.values)).values/np.hypot(V.e.values,1.0)
    if parts:return r,rr
    out=[]
    if use[0]:out+=r
    if use[1]:out.append(rr)
    return np.r_[np.concatenate(out),(p[6]-.30)/.1,(p[7]-.35)/.1,p[8]/.01,p[14:18]/30,p[18:22]/.005]
def solve(D,sd,V,x0,fix={},n=30):
    fr=[i for i in range(22) if N[i] not in fix];x=np.array(x0,float)
    for k,a in fix.items():x[N.index(k)]=a
    def g(q):y=x.copy();y[fr]=q;return res(y,D,sd,V)
    sc=np.array([.001,1e-4,.003,.001,.005,.02,.05,.05,.005,1e-4,1e-5,.01,.3,.3,10,10,10,10,.003,.003,.003,.003])[fr]
    h=sc*.02
    def jac(q):
        A=[]
        for i in range(len(fr)):
            a=q.copy();b=q.copy();a[i]+=h[i];b[i]-=h[i];A.append((g(a)-g(b))/2/h[i])
        return np.stack(A,1)
    q=least_squares(g,x[fr],jac=jac,x_scale=sc,max_nfev=n);y=x.copy();y[fr]=q.x;C=np.linalg.inv(q.jac.T@q.jac);er=np.zeros(22);er[fr]=np.sqrt(np.diag(C));return y,er,2*q.cost
X0=np.r_[.087,.0455,.049,-.0605,-.339,.45,.24,.35,0,0,0,.03,60.5,63,np.zeros(8)]
if __name__=='__main__':
    if len(sys.argv)>2:fit.U2=float(sys.argv[2])
    col=sys.argv[1] if len(sys.argv)>1 else 'ap2.3';D=fit.load(col);J=json.load(open('fit_ap2.3.json'));sd={int(k):a for k,a in J['noise'].items()}
    if col!='ap2.3':sd={s:np.median([1.05*np.median(abs(np.diff(d['f'])-np.median(np.diff(d['f'])))) for d in D if d['s']==s]) for s in fit.S}
    x,er,c=solve(D,sd,v,X0);r,rr=res(x,D,sd,v,parts=True);n=sum(map(len,r))
    print(col,'chi2 light %.0f for %d points; velocities %.1f for %d'%(sum((a**2).sum() for a in r),n,(rr**2).sum(),len(rr)))
    for a,b,e in zip(N,x,er):print('  ',a,'%.6f +- %.6f'%(b,e))
    e=np.hypot(x[3],x[4]);print('   e %.4f w %.2f i %.2f'%(e,np.degrees(np.arctan2(x[4],x[3]))%360,np.degrees(np.arccos(x[2]))),'P %.7f T0 %.5f'%(P+x[10],T0+x[9]))
    y,_,c0=solve(D,sd,v,x,{'wdot':0});print('no turning: chi2 worse by %.0f'%(c0-c),flush=True)
    json.dump(dict(x=x.tolist(),er=er.tolist(),names=N[:22],chi2=c,chi2_fixed=c0),open(f'joint_{col}{sys.argv[2] if len(sys.argv)>2 else str()}.json','w'))
