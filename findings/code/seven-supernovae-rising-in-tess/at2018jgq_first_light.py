"""AT 2018jgq: start of the rise by a power law with free exponent, its spread from the same rise planted at comparison places; daily means of AT 2018jgq and AT 2020tgp"""
import numpy as np
from at2018jgq_at2020tgp_tess_photometry import lc
J, T = 'at2018jgq', 'at2020tgp'
def pfit(t,y,g0,ns):
    best=None; P=[]
    o=np.ones(len(t))
    for a in g0:
        d=np.clip(t-a,0,None)
        for n in ns:
            f=np.where(t>a,d**n,0); 
            if f.max()<=0: continue
            X=np.stack([f,o],-1); co=np.linalg.lstsq(X,y,rcond=None)[0]; c=((y-X@co)**2).sum()
            if co[0]>0: P.append((c,a,n,co[0],co[1]))
    P=np.array(P); return P[P[:,0].argmin()],P
def first(name,obj,s,qw,lo,hi,g0,ns=np.arange(.4,3.01,.1),bad=(),**kw):
    t,L,K,sky,D,ref,xy=lc(obj,s,qw,nk=120,**kw); m=(t>lo)&(t<hi)
    for a,b in bad: m&=~((t>a)&(t<b))
    tt=t[m]; y=L[m]; K=K[:,m]; K=K-np.median(K,1)[:,None]; sd=1.48*np.median(abs(K-np.median(K,0))); good=K.std(1)<3*np.median(K.std(1)); K=K[good]
    b,P=pfit(tt,y,g0,ns); print(f'## {name} S{s}: {m.sum()} bins, control sd {sd:.2f}; best t0={b[1]:.2f} n={b[2]:.1f} A={b[3]:.2f} c={b[4]:.2f} rms={np.sqrt(b[0]/len(y)):.2f}')
    for nn in (.5,1.,1.5,2.):
        q=P[np.isclose(P[:,2],nn)]
        if len(q): q=q[q[:,0].argmin()]; print(f'   n={nn}: t0={q[1]:.2f} rms={np.sqrt(q[0]/len(y)):.3f}')
    mod=np.where(tt>b[1],np.clip(tt-b[1],0,None)**b[2],0)*b[3]; R=np.array([pfit(tt,mod+k,g0,ns)[0][1:3] for k in K]); print('   planted and refitted in',len(K),'empty places: t0',np.round(np.percentile(R[:,0],[2.5,16,50,84,97.5]),2),'n',np.round(np.percentile(R[:,1],[16,50,84]),2),flush=True)
    return t,L,K,b
def show(name,t,L,lo,hi,st):
    print('  ',name,' '.join(f'{t[(t>=d)&(t<d+st)].mean():.2f}:{L[(t>=d)&(t<d+st)].mean():.2f}' for d in np.arange(lo,hi,st) if ((t>=d)&(t<d+st)).any()))
r=first('jgq to half',J,5,(1438,1439.2),1437.9,1441.5,np.arange(1437.95,1441,.05),half=4,quad=False); show('6h',r[0],r[1],1438,1445,.25)
r=first('jgq to 1442.8',J,5,(1438,1439.2),1437.9,1442.8,np.arange(1437.95,1441,.05),half=4,quad=False)
print('jgq daily (own reference S5 start)'); t,L,K,sky,D,ref,xy=lc(J,5,(1438,1439.2),half=4,quad=False,nk=120)
for d in np.arange(1438,1464.1,1.):
    m=(t>=d)&(t<d+1)
    if m.any(): c=np.median(K[:,m],1); print(f'  {t[m].mean():.2f} {np.median(L[m]):.2f} ctl {np.median(c):.2f} +- {1.48*np.median(abs(c-np.median(c))):.2f}')
print('tgp S29'); t,L,K,sky,D,ref,xy=lc(T,29,(2088.2,2088.9),half=4,quad=False,nk=120); show('6h',t,L,2088,2093,.25)
for d in np.arange(2088,2114.5,1.):
    m=(t>=d)&(t<d+1)
    if m.any(): c=np.median(K[:,m],1); print(f'  {t[m].mean():.2f} {np.median(L[m]):.2f} ctl {np.median(c):.2f} +- {1.48*np.median(abs(c-np.median(c))):.2f} sky {np.median(sky[m]):.0f}')
