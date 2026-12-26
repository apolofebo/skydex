"""pos.py : yearly mean positions of a star in PS1/ZTF tied to Gaia DR3 stars around it. Offsets in mas from (ra0,dec0)."""
import csv,numpy as np
from scipy.spatial import cKDTree
def tsv(f):
    L=[x for x in open(f).read().split('\n') if x and x[0]!='#']; h=L[0].split('\t'); R=[dict(zip(h,x.split('\t'))) for x in L[3:]]; return R
def n(x):
    try: return float(x)
    except: return np.nan
def load(i,ra0,de0,G,magw=(2.5,2.6),rmax=240.,excl=1.5,verbose=True):
    cd=np.cos(np.radians(de0)); g=tsv(f'arch/{i}_gaia.tsv'); S=[(r['Source'],(n(r['RA_ICRS'])-ra0)*cd*3.6e6,(n(r['DE_ICRS'])-de0)*3.6e6,n(r['pmRA']),n(r['pmDE']),n(r['Gmag']),n(r['BP-RP']),n(r['RUWE']),n(r['Plx'])) for r in g]
    tgt=min(range(len(S)),key=lambda j:np.hypot(S[j][1],S[j][2])); X=np.array([s[1:] for s in S]); bad=~np.isfinite(X[:,2:4]).all(1); X[bad,2:4]=0.; X[bad,6]=9.; T=cKDTree(X[:,:2]); nn=T.query(X[:,:2],k=2)[0][:,1] if len(X)>1 else np.full(len(X),1e9)
    good=(X[:,4]>G-magw[0])&(X[:,4]<G+magw[1])&(X[:,6]<1.3)&np.isfinite(X[:,2])&(nn>4000)&(np.hypot(X[:,0],X[:,1])<rmax*1000); good[tgt]=False
    D=[]
    try:
        for r in csv.DictReader(open(f'arch/{i}_ps1.csv')):
            if n(r['psfQfPerfect'])>.9 and n(r['psfFlux'])>0: D.append(('PS1',r['imageID'],r['filterID'],2000+(n(r['obsTime'])-51544.5)/365.25,n(r['ra']),n(r['dec'])))
    except FileNotFoundError: pass
    for b in 'rg':
        try:
            for r in csv.DictReader(open(f'arch/{i}_ztf_{b}.csv')):
                if r['catflags']=='0' and n(r['chi'])<3 : D.append(('ZTF'+b,r['expid']+'_'+r['ccdid']+r['qid'],b,2000+(n(r['mjd'])-51544.5)/365.25,n(r['ra']),n(r['dec'])))
        except FileNotFoundError: pass
    E={}
    for s,x,f,t,a,de in D: E.setdefault((s,x),[]).append((t,(a-ra0)*cd*3.6e6,(de-de0)*3.6e6))
    out={}  # star -> list of (survey,t,dx,dy) residual from Gaia straight line (target: from ref point)
    for (s,x),L in E.items():
        L=np.array(L); t=L[0,0]; pr=X[:,:2]+X[:,2:4]*(t-2016.); d,j=cKDTree(pr).query(L[:,1:]); ok=d<700; c=[(jj,L[k,1:]-pr[jj]) for k,jj in enumerate(j) if ok[k] and good[jj]]; hit=[(jj,L[k,1:]) for k,jj in enumerate(j) if ok[k] and jj==tgt]
        if len(c)<6: continue
        J=np.array([a for a,_ in c]); R=np.array([b for _,b in c]); P=X[J][:,:2]/1e5; A=np.c_[np.ones(len(J)),P] if len(J)>=14 else np.ones((len(J),1)); m=np.ones(len(J),bool)
        for _ in range(4):
            q=[np.linalg.lstsq(A[m],R[m,k],rcond=None)[0] for k in(0,1)]; r=np.c_[R[:,0]-A@q[0],R[:,1]-A@q[1]]; sd=1.4826*np.median(np.abs(r[m]),0)+1; m=(np.abs(r)<4*sd).all(1)
            if m.sum()<5: break
        if m.sum()<5 or sd.max()>120: continue
        for a,rr in zip(J,r): out.setdefault(int(a),[]).append((s[:3],t,rr[0],rr[1],sd[0],sd[1]))
        for a,xy in hit: out.setdefault('T',[]).append((s[:3],t,xy[0]-q[0][0],xy[1]-q[1][0],sd[0],sd[1]))
    def yearly(L):
        o={}
        for r in L: o.setdefault((r[0],int(r[1])),[]).append(r)
        z={}
        for k,v in o.items():
            v=np.array([x[1:] for x in v],float)
            if len(v)<3: continue
            w=1/v[:,3:5]**2; m=np.array([np.median(v[:,1]),np.median(v[:,2])]); kp=(np.abs(v[:,1:3]-m)<4*v[:,3:5]).all(1); v=v[kp]; w=w[kp]
            if len(v)<3: continue
            z[k]=(v[:,0].mean(),*(np.sum(v[:,1:3]*w,0)/w.sum(0)),*(1/np.sqrt(w.sum(0))),len(v))
        return z
    Y={a:yearly(L) for a,L in out.items()}; res=[]
    ctl={}
    for a,z in Y.items():
        if a=='T': continue
        for k,v in z.items(): ctl.setdefault(k,[]).append(v[1:3])
    for k,v in sorted(Y.get('T',{}).items()):
        c=np.array(ctl.get(k,[]))
        if len(c)<6: continue
        s=1.4826*np.median(np.abs(c-np.median(c,0)),0); s=np.maximum(s,3.); res.append((k[0],k[1],v[0],v[1],v[2],s[0],s[1],v[5],len(c)))
        if verbose: print('%s %d t=%.2f dRA=%8.1f dDec=%8.1f  sig(controls)=%.1f %.1f  N=%d ctl=%d'%res[-1])
    return res,X[tgt]
