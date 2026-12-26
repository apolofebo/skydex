"""VAST-Lichtkurven je Feld aus den Epochentabellen, Abgleich mit RACS low1 (2019/20), low2 (2022), mid (2021), high.
Aufruf: vast_lk.py <n> <N>  -> /tmp/w/vlk_<n>.json"""
import sys,glob,re,json,collections
import numpy as np
from scipy.spatial import cKDTree
def xyz(r,d):
    r,d=np.radians(r),np.radians(d); return np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]
AS=np.pi/180/3600
F=collections.defaultdict(list)
for f in sorted(glob.glob('/tmp/w/vast/*.csv')):
    m=re.search(r'vast_(\w+?)_sb(\d+)_',f)
    if m: F[m[1]].append((int(m[2]),f))
n,N=int(sys.argv[1]),int(sys.argv[2]); keys=sorted(F)[n::N]
def lies(f):
    a=np.atleast_2d(np.genfromtxt(f,delimiter=',',skip_header=1,invalid_raise=False)); return a[np.isfinite(a).all(1)] if a.shape[1]==10 else np.zeros((0,10))
R={}
def racs(k,ra,de,rad=4.5):
    out=[]
    lo=int(ra-rad/np.cos(np.radians(de)))//4*4; hi=int(ra+rad/np.cos(np.radians(de)))//4*4
    for a in range(lo,hi+1,4):
        a%=360
        if (k,a) not in R:
            try: b=np.genfromtxt(f'/tmp/w/racs/{k}_{a}.csv',delimiter=',',skip_header=1,usecols=(0,1,2,3,4,5,6,8),ndmin=2)
            except OSError: b=np.zeros((0,8))
            R[k,a]=b
        out.append(R[k,a])
    b=np.concatenate(out); return b
aus=[];stat=dict(quellen=0,felder=0,racs_kompakt=0)
for key in keys:
    E=[]
    for sb,f in sorted(F[key]):
        a=lies(f)
        if len(a)>300: E.append((sb,a))
    if len(E)<6: continue
    mra=E[0][1][:,0]; c=xyz(mra,E[0][1][:,1]).mean(0); c/=np.linalg.norm(c); r0=np.degrees(np.arctan2(c[1],c[0]))%360; d0=np.degrees(np.arcsin(c[2]))
    # Referenz: alle Bestandteile vereinigen
    P=np.concatenate([xyz(a[:,0],a[:,1]) for _,a in E]); ep=np.concatenate([np.full(len(a),i) for i,(_,a) in enumerate(E)]); A=np.concatenate([a for _,a in E])
    T=cKDTree(P); gen=np.zeros(len(P),bool); o=np.argsort(-A[:,2]/A[:,6]); src=[]
    nb=T.query_ball_point(P,6*AS)
    for j in o:
        if gen[j]: continue
        k=[q for q in nb[j] if not gen[q]]; gen[k]=True; src.append((j,k))
    n_e=len(E); S=np.full((len(src),n_e),np.nan); SE=S.copy(); I=S.copy(); RM=S.copy(); pos=np.zeros((len(src),2))
    for s,(j,k) in enumerate(src):
        pos[s]=A[j,:2]
        for q in sorted(k,key=lambda q:A[q,2]): S[s,ep[q]]=A[q,2];SE[s,ep[q]]=np.hypot(A[q,3],A[q,6]);I[s,ep[q]]=A[q,4]
    X=xyz(pos[:,0],pos[:,1])
    for i,(_,a) in enumerate(E):
        t=cKDTree(xyz(a[:,0],a[:,1])); d,k=t.query(X,k=8); RM[:,i]=np.median(a[k,6],1); RM[d[:,7]>1200*AS*1.0,i]=np.nan  # nicht ueberdeckt
    gut=np.isfinite(S).all(1)&(np.nanmin(S/SE,1)>12)&(np.nanmedian(I/S,1)<1.3)
    if gut.sum()<20: continue
    m=S[gut]/np.median(S[gut],1)[:,None]; sk=np.median(m,0); S/=sk;SE/=sk;I/=sk;RM/=sk
    stat['felder']+=1; stat['quellen']+=len(src)
    # Nachbarn
    TS=cKDTree(X); mx=np.nanmax(S,1)
    # RACS-Skalen
    K={}
    for k in('low1','low2','mid','high'):
        b=racs(k,r0,d0); K[k]=(b,cKDTree(xyz(b[:,0],b[:,1])) if len(b) else None)
    med=np.nanmedian(S,1); kom=np.nanmedian(I/S,1); nd=np.isfinite(S).sum(1); ncov=np.isfinite(RM).sum(1)
    ersatz=np.where(np.isfinite(S),S,np.where(np.isfinite(RM),2.0*RM,np.nan))   # Nichtnachweis: grob 2 sigma
    h=n_e//3; frueh=np.nanmean(ersatz[:,:h],1); spaet=np.nanmean(ersatz[:,-h:],1)
    ef=np.sqrt(np.nanmean(RM**2,1)/h+(.05*med)**2)
    L={}
    for k,(b,t) in K.items():
        if t is None: L[k]=None;continue
        d,q=t.query(X,distance_upper_bound=12*AS); ok=np.isfinite(d); fl=np.full((len(X),6),np.nan); fl[ok]=b[q[ok]][:,[2,3,4,5,6,7]]
        dn,qn=t.query(X,k=10); no=np.median(b[qn,6],1); no[dn[:,9]>1500*AS]=np.nan
        g=gut&ok&(med>8); 
        L[k]=dict(fl=fl,no=no,sk=float(np.nanmedian(fl[g,2]/med[g])) if g.sum()>10 else None)
    dl1=K['low1'][1].query(X)[0]/AS if K['low1'][1] is not None else np.zeros(len(X))
    for s in range(len(src)):
        if ncov[s]<6 or not kom[s]<1.35: continue
        if len(TS.query_ball_point(X[s],45*AS))>1: continue   # RACS low1 hat 25 Bogensekunden Strahl: nur einzeln stehende Quellen
        isol=TS.query_ball_point(X[s],45*AS); hell=max([mx[q] for q in TS.query_ball_point(X[s],600*AS) if q!=s] or [0])
        w=dict(feld=key,ra=round(pos[s,0],6),de=round(pos[s,1],6),S=np.round(S[s],2).tolist(),E=np.round(SE[s],2).tolist(),rm=np.round(RM[s],2).tolist(),sb=[e for e,_ in E],komp=round(float(kom[s]),2),nd=int(nd[s]),nah=len(isol)-1,hell=round(float(hell),1))
        for k in L:
            if L[k]: w[k]=[None if not np.isfinite(v) else round(float(v),3) for v in L[k]['fl'][s]]+[None if not np.isfinite(L[k]['no'][s]) else round(float(L[k]['no'][s]),3),L[k]['sk']]
        art=[]
        l1=L['low1']
        if kom[s]<1.5 and nd[s]>=3:
            if l1 and np.isfinite(l1['no'][s]):
                x=l1['fl'][s]; sk1=l1['sk'] or 1
                if dl1[s]>40 and med[s]>7*l1['no'][s] and nd[s]>=5: art.append('neu_seit_2019')
                if np.isfinite(x[2]) and med[s]/(x[2]/sk1)>1.7 and (med[s]-x[2]/sk1)>5*np.hypot(x[4],ef[s]): art.append('heller_als_2019')
            if (spaet[s]/frueh[s]>1.6 or spaet[s]/frueh[s]<1/1.6) and abs(spaet[s]-frueh[s])>5*ef[s]: art.append('trend')
        if l1 and np.isfinite(l1['fl'][s][2]) and kom[s]<1.5:
            x=l1['fl'][s]
            if (x[2]/(l1['sk'] or 1))/med[s]>1.8 and x[0]/x[2]<1.25 and (x[2]-med[s])>6*np.hypot(x[4],ef[s]): art.append('schwaecher_als_2019')
        if hell>250*med[s]: art=[]
        if art: w['art']=art; aus.append(w)
    # verschwunden: kompakt in low1, nirgends in VAST
    b,t=K['low1']
    if t is not None:
        XB=xyz(b[:,0],b[:,1]); d,_=TS.query(XB); cov,_=TS.query(XB,k=10); 
        c0=(b[:,4]>7*b[:,6])&(b[:,2]/b[:,4]<1.25)&(cov[:,9]<1200*AS); stat['racs_kompakt']+=int(c0.sum())
        for q in np.where(c0&(d>20*AS))[0]:
            if len(t.query_ball_point(XB[q],60*AS))>1: continue
            hell=max([b[z,4] for z in t.query_ball_point(XB[q],600*AS) if z!=q] or [0]); w=dict(feld=key,ra=float(b[q,0]),de=float(b[q,1]),art=['verschwunden'],low1=b[q,[2,3,4,5,6,7]].tolist(),hell=float(hell))
            if hell>250*b[q,4]: continue
            for k in('low2','mid','high'):
                bb,tt=K[k]
                if tt is not None:
                    dd,qq=tt.query(XB[q]); w[k]=bb[qq,[2,3,4]].tolist() if dd<12*AS else None
            aus.append(w)
json.dump(dict(stat=stat,k=aus),open(f'/tmp/w/vlk_{n}.json','w')); print(stat,len(aus))
