"""Eclipse clock from ASAS-SN, ASAS-3 and Gaia brightness alone (no TESS)."""
import numpy as np,pandas as pd,json,sys
from scipy.optimize import least_squares
from nights import nights
from orb import kep
R=json.load(open('recount_summary.json'));PO,TP,EO,WO=R['p_out_d'],R['tp_j20175']+936.875,R['e_out'],np.radians(R['omega_deg'])
def z(t,P=PO,T=TP,e=EO,w=WO):E=kep(2*np.pi*(t-T)/P,e);return (np.cos(E)-e)*np.sin(w)+np.sqrt(1-e*e)*np.sin(E)*np.cos(w)
def load():
    o=[]
    d=nights();m=d.dm.values;k=(m>-6*d.s)&(m<.2);o.append(pd.DataFrame(dict(t=d.mjd+2400000.5-2457000,m=m,s=d.s,src=0))[k])
    ds=-1;A=[]
    for l in open('asas.txt'):
        if l.startswith('#dataset'):ds+=1
        if l[0]=='#' or not l.strip():continue
        x=l.split()
        if x[11] in'AB':A.append((float(x[0])-7000,float(x[2]),ds))
    A=pd.DataFrame(A,columns=['t','m','ds']);A=A[A.m<20];A['m']-=A.groupby('ds').m.transform('median');s=1.4826*np.median(abs(A.m));A=A[(abs(A.m)<.2)];o.append(pd.DataFrame(dict(t=A.t,m=A.m,s=s,src=1)))
    g=pd.read_csv('gphot.csv');g=g[g.m.notna()];o.append(pd.DataFrame(dict(t=g.t+2455197.5-2457000,m=g.m-g.m.median(),s=.004,src=2)));return pd.concat(o,ignore_index=True)
D=load();t,m,s,src=(D[c].values for c in('t','m','s','src'))
P0,T0=2.9294165,1573.7336
def dip(ph,w,g):return np.clip((w/2-abs(ph))/((w-g)/2),0,1)
def model(x,t,dly):
    T,P,so,d1,d2,w,g=x[:7];u=(t-dly/86400-T)/P;p1=((u+.5)%1-.5)*P;p2=((u-.5-so/P+.5)%1-.5)*P;return d1*dip(p1,w,g)+d2*dip(p2,w,g)
def fit(dl,x0,k=None,ps=None):
    """dl(extra,t)->delay in s"""
    k=np.ones(len(t),bool) if k is None else k
    f=lambda x:(m[k]-model(x,t[k],dl(x[7:],t[k])))/s[k];xs=np.array([.005,1e-5,.005,.005,.005,.01,.02]+(ps or[]))
    r=least_squares(f,x0,x_scale=[.005,1e-5,.005,.005,.005,.01,.02]+(ps or[]),loss='soft_l1',f_scale=2.5);J=np.linalg.inv((r.jac*xs).T@(r.jac*xs));return r.x,np.sqrt(np.diag(J))*xs,2*r.cost
if __name__=='__main__':
    print(D.groupby('src').agg(n=('t','size'),a=('t','min'),b=('t','max'),s=('s','median')))
    b=None
    for dT in np.arange(-.06,.061,.02):
        for dP in(-3e-5,-1.5e-5,0,1.5e-5):
            q=fit(lambda e,t:0*t,[T0+dT,P0+dP,0,.07,.05,.17,.02])
            if b is None or q[2]<b[2]:b=q
    print('steady clock',b[0].round(6),b[2]);x0=b[0]
    B=None
    for A in(-700,700,300,-300):
        q=fit(lambda e,t:e[0]*z(t),[*x0,A],ps=[200]);B=q if B is None or q[2]<B[2] else B
    print('Gaia outer orbit',B[0].round(6),'A %.0f+-%.0f s'%(B[0][7],B[1][7]),'chi2 drop %.1f'%(b[2]-B[2]))
    for nm,k in(('ASAS-SN',src==0),('ASAS-3+Gaia',src>0),('without ASAS-3',src!=1)):
        q=fit(lambda e,t:e[0]*z(t),B[0],k,[200]);q0=fit(lambda e,t:0*t,B[0][:7],k);print(nm,'A %.0f+-%.0f'%(q[0][7],q[1][7]),'drop %.1f'%(q0[2]-q[2]))
    # wrong outer periods and phases
    S=[]
    for Pt in np.exp(np.linspace(np.log(300),np.log(6000),60)):
        q=min((fit(lambda e,t:e[0]*np.cos(2*np.pi*t/Pt)+e[1]*np.sin(2*np.pi*t/Pt),[*x0,a*np.cos(f),a*np.sin(f)],ps=[200,200]) for a in(600,) for f in(0,2.1,4.2)),key=lambda q:q[2]);S.append((Pt,b[2]-q[2],np.hypot(*q[0][7:])))
    S.sort(key=lambda a:-a[1]);print('free round orbit: period, drop, size',[tuple(np.round(a,1)) for a in S[:8]]);json.dump(dict(B=B[0].tolist(),e=B[1].tolist(),lin=b[0].tolist(),S=S),open('ground.json','w'))
