"""Which periods are in the TESS eclipse times (entry's table)? Free wave scan, and waves at 1, 1/2, 1/3 of Gaia's outer period."""
import numpy as np,pandas as pd
from clock import CAT,ET,curve
rng=np.random.default_rng(2)
for tic in CAT.index:
    e=ET[ET.tic==tic];t,n,k=e.time_btjd.values,e.cycle_index.values,e.eclipse_type.values;s=np.hypot(e.time_error_d,1.2/1440).values;B=[np.ones(len(t)),n]+([k] if k.any() else []);PO=CAT.loc[tic].outer_period_d
    def chi(cols,y=t):X=np.column_stack(B+cols);q=np.linalg.lstsq(X/s[:,None],y/s,rcond=None)[0];r=y-X@q;return ((r/s)**2).sum(),q,r
    w=lambda p:[np.cos(2*np.pi*t/p),np.sin(2*np.pi*t/p)]
    c0=chi([])[0];print('\n',tic,'n',len(t),'P_out %.2f'%PO,'steady %.0f, entry curve %.0f'%(c0,chi([],t-curve(tic,t))[0]),'curve+quadratic %.0f'%chi([n**2],t-curve(tic,t))[0])
    for nm,H in(('P',[1]),('P/2',[2]),('P+P/2',[1,2]),('P+P/2+P/3',[1,2,3])):
        c,q,r=chi(sum([w(PO/h) for h in H],[]));m=len(B);print('   %-10s chi2 %.0f'%(nm,c),'sizes (min)',[round(np.hypot(q[m+2*i],q[m+2*i+1])*1440,2) for i in range(len(H))])
    f=np.arange(1/400,1/12,1/12000);S=np.array([chi(w(1/x))[0] for x in f]);o=[];Z=S.copy()
    for _ in range(6):j=Z.argmin();o.append((round(1/f[j],2),round(Z[j])));Z[abs(f-f[j])<.0008]=1e9
    print('   best free waves (period d, chi2)',o)
    c1,q,r=chi(w(PO)) ;S=np.array([chi(w(PO)+w(1/x))[0] for x in f]);Z=S;o=[]
    for _ in range(5):j=Z.argmin();o.append((round(1/f[j],2),round(Z[j])));Z[abs(f-f[j])<.0008]=1e9
    print('   second wave next to P',o)
