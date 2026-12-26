"""Offset of the real Kepler transit from the archive's listed time, from Kepler's own long-cadence light curves (Data Release 25, time stamps in TDB).
Usage: python3 kepler_timing.py DATA_DIR ["Kepler-41 b" ...]      (all listed Kepler planets if none is named; writes kepler_timing_out.csv)
DATA_DIR must hold  koi.csv      the DR25 table of the NASA Exoplanet Archive (q1_q17_dr25_koi; columns as used below)
                    names.csv    the archive's keplernames table (kepid, koi_name, kepler_name, pl_name)
                    lc/<9-digit kepid>/*_llc.fits   light curves from MAST
Needs numpy, pandas, numba, batman-package. It was written and run by a helper that had not been told the size of the clock error."""
import glob, math, os, re, sys
import numpy as np, numba as nb, pandas as pd
HERE=os.path.dirname(os.path.abspath(__file__)); DATA=sys.argv[1] if len(sys.argv)>1 else '.'
EXP=0.0204336; BJ=2454833.0
DT=np.dtype([('t','>f8'),('tc','>f4'),('cad','>i4'),('sap','>f4'),('sape','>f4'),('bkg','>f4'),('bkge','>f4'),('pdc','>f4'),('pdce','>f4'),('q','>i4'),('rest','V56')])
assert DT.itemsize==100
BAD=1|2|4|8|32|64|256|4096|16384|32768|65536
END=b'END'+b' '*77
def _hend(b,p):
    while True:
        i=b.find(END,p)
        if i<0: raise ValueError('no END')
        if i%80==0: return (i//2880+1)*2880
        p=i+1
def read_llc(path):
    with open(path,'rb') as fh: b=fh.read()
    e0=_hend(b,0); e1=_hend(b,e0); h=b[e0:e1]
    n1=int(re.search(rb'NAXIS1  = +(\d+)',h).group(1)); n2=int(re.search(rb'NAXIS2  = +(\d+)',h).group(1))
    if n1!=100: raise ValueError('row %d'%n1)
    ts=re.search(rb"TIMESYS = '(\w+)",h).group(1).decode(); bi=int(re.search(rb'BJDREFI = +(\d+)',h).group(1))
    q=int(re.search(rb'QUARTER = +(\d+)',b[:e0]).group(1))
    a=np.frombuffer(b,DT,count=n2,offset=e1)
    return a['t'].astype('f8'),a['pdc'].astype('f8'),a['q'].astype('i4'),q,ts,bi
def star(kepid):
    d=os.path.join(DATA,'lc','%09d'%kepid); T=[];F=[];Q=[];S=[]; tags=set()
    for f in sorted(glob.glob(d+'/*_llc.fits')):
        try: t,p,ql,q,ts,bi=read_llc(f)
        except Exception as e: tags.add('ERR:'+repr(e)[:60]); continue
        tags.add((ts,bi)); g=np.isfinite(t)&np.isfinite(p)&((ql&BAD)==0)
        t=t[g];p=p[g]
        if len(t)<50: continue
        m=np.median(p)
        if not m>0: continue
        y=p/m-1; dd=np.diff(y); sig=1.4826*np.median(np.abs(dd-np.median(dd)))/math.sqrt(2)
        if not sig>0: continue
        T.append(t);F.append(y);Q.append(np.full(len(t),q,'i4'));S.append(np.full(len(t),sig))
    if not T: return None,tags
    T=np.concatenate(T);F=np.concatenate(F);Q=np.concatenate(Q);S=np.concatenate(S); o=np.argsort(T,kind='stable')
    return (T[o],F[o],Q[o],S[o]),tags
import batman
def template(P,ror,b,T14,W,teff):
    ror=float(np.clip(ror,0.003,0.3)); b=float(np.clip(b,0,1+ror*0.5-0.0)); 
    if b>0.97 and ror<0.1: b=0.97
    sn=math.sin(min(math.pi*T14/P,1.4)); a2=((1+ror)**2-b*b)/sn**2+b*b; a=max(math.sqrt(a2),1.05+ror); b=min(b,a*0.999)
    pm=batman.TransitParams(); pm.t0=0;pm.per=P;pm.rp=ror;pm.a=a;pm.inc=math.degrees(math.acos(b/a));pm.ecc=0;pm.w=90
    u1=float(np.clip(0.42-(teff-5700)*1.3e-4,0.2,0.7)); u2=float(np.clip(0.25+(teff-5700)*0.7e-4,0.05,0.35)); pm.u=[u1,u2]; pm.limb_dark='quadratic'
    dx=1/1440.; n=int(math.ceil((W*1.35+0.05)/dx)); x=np.arange(-n,n+1)*dx
    m=batman.TransitModel(pm,x,supersample_factor=21,exp_time=EXP,nthreads=1); s=m.light_curve(pm)-1
    dep=-s.min()
    if not dep>0: raise ValueError('flat')
    s=s/dep; s=0.5*(s+s[::-1]); return x[0],dx,s,np.gradient(s,dx),dep
@nb.njit(cache=True)
def interp(x,x0,dx,y):
    z=(x-x0)/dx; i=int(z)
    if z<0 or i>=len(y)-1: return 0.0
    u=z-i; return y[i]*(1-u)+y[i+1]*u
@nb.njit(cache=True)
def acc(t,f,w,good,i0,i1,nn,use,p,x0,dx,s,ds,order,Gn,Hn,rr,det):
    H=np.zeros((4,4)); g=np.zeros(4); chi=0.0; npt=0; e=math.exp(-p[3])
    for j in range(len(i0)):
        Gn[j,:]=0; Hn[j]=0
        if not use[j]: continue
        a=i0[j];b=i1[j]; m=0
        for i in range(a,b): m+=good[i]
        if m<order+4: continue
        idx=np.empty(m,np.int64); c=0
        for i in range(a,b):
            if good[i]: idx[c]=i; c+=1
        tc=p[0]+nn[j]*p[1]
        A=np.empty((order+1,m)); J=np.empty((4,m)); r=np.empty(m); hw=max(t[b-1]-tc,tc-t[a])
        if hw<=0: hw=1.0
        for q in range(m):
            i=idx[q]; x=t[i]-tc; y=x*e; sv=interp(y,x0,dx,s); dv=interp(y,x0,dx,ds)
            J[0,q]=-p[2]*dv*e; J[1,q]=J[0,q]*nn[j]; J[2,q]=sv; J[3,q]=-p[2]*dv*y; r[q]=f[i]-p[2]*sv
            z=1.0
            for k in range(order+1): A[k,q]=z; z*=x/hw
        r0=r.copy()
        for k in range(order+1):
            for l in range(k):
                d=0.0
                for q in range(m): d+=A[k,q]*A[l,q]
                for q in range(m): A[k,q]-=d*A[l,q]
            d=0.0
            for q in range(m): d+=A[k,q]**2
            if d<=1e-14: 
                for q in range(m): A[k,q]=0.0
                continue
            d=1/math.sqrt(d)
            for q in range(m): A[k,q]*=d
        for k in range(order+1):
            d=0.0
            for q in range(m): d+=A[k,q]*r[q]
            for q in range(m): r[q]-=d*A[k,q]
            for v in range(4):
                d=0.0
                for q in range(m): d+=A[k,q]*J[v,q]
                for q in range(m): J[v,q]-=d*A[k,q]
        W=w[a]
        for v in range(4):
            d=0.0
            for q in range(m): d+=J[v,q]*r[q]
            Gn[j,v]=W*d; g[v]+=W*d
            for u in range(v,4):
                d=0.0
                for q in range(m): d+=J[v,q]*J[u,q]
                H[v,u]+=W*d
                if u!=v: H[u,v]+=W*d
                elif v==0: Hn[j]=W*d
        for q in range(m):
            i=idx[q]; rr[i]=r[q]; det[i]=f[i]-(r0[q]-r[q]); chi+=W*r[q]**2
        npt+=m-(order+1)
    return H,g,chi,npt
def windows(t,T0,P,W,T14,cad=0.0204336,cov=0.75):
    n0=int(math.floor((t[0]-T0)/P))-1; n1=int(math.ceil((t[-1]-T0)/P))+1; nn=np.arange(n0,n1+1); tc=T0+nn*P
    i0=np.searchsorted(t,tc-W); i1=np.searchsorted(t,tc+W); exp=2*W/cad
    a=np.searchsorted(t,tc-T14/2); b=np.searchsorted(t,tc+T14/2); et=T14/cad
    ok=((i1-i0)>=cov*exp)&((b-a)>=max(cov*et-0.5,1))&((a-i0)>=2)&((i1-b)>=2)
    return nn[ok],i0[ok],i1[ok]
def fit(lc,T0,P,T14,ror,b,dep,teff,order,W,oth,tl):
    t,f,Q,S=lc; W=min(W,P*0.5); x0,dx,s,ds,d0=template(P,ror,b,T14,W,teff)
    good=np.ones(len(t),np.bool_)
    for (o0,oP,oD) in oth:
        ph=(t-o0+oP/2)%oP-oP/2; good&=np.abs(ph)>(0.5*oD+0.012)
    # own transit cadences never cut by another planet with the same period
    nn,i0,i1=windows(t,T0,P,W,T14); 
    if len(nn)<3: return None
    # coverage after masking
    cg=np.concatenate([[0],np.cumsum(good)]); m=cg[i1]-cg[i0]; ok=m>=0.7*(i1-i0); nn,i0,i1=nn[ok],i0[ok],i1[ok]
    if len(nn)<3: return None
    nc=int(np.median(nn)); T0c=T0+nc*P; nn=(nn-nc).astype('f8')
    w=1/S**2; use=np.ones(len(nn),np.bool_); p=np.array([T0c,P,max(dep,1e-6),0.0]); K=len(nn)
    Gn=np.zeros((K,4)); Hn=np.zeros(K); rr=np.zeros(len(t)); det=np.zeros(len(t)); pr=1/0.12**2
    def run(p,it):
        last=None
        for k in range(it):
            H,g,chi,npt=acc(t,f,w,good,i0,i1,nn,use,p,x0,dx,s,ds,order,Gn,Hn,rr,det)
            sc=max(chi/max(npt,1),1.0); H2=H/sc; g2=g/sc; H2[3,3]+=pr; g2[3]-=pr*p[3]
            D=np.sqrt(np.maximum(np.diag(H2),1e-30)); st=np.linalg.solve(H2/np.outer(D,D)+1e-10*np.eye(4),g2/D)/D
            lim=0.25*T14; st[0]=np.clip(st[0],-lim,lim); st[1]=np.clip(st[1],-lim/max(np.abs(nn).max(),1),lim/max(np.abs(nn).max(),1)); st[3]=np.clip(st[3],-.1,.1)
            p=p+st; p[3]=np.clip(p[3],-.4,.4)
            if p[2]<=0: p[2]=1e-6
            if last is not None and abs(st[0])<0.02/86400 and abs(st[3])<1e-4: break
            last=st
        return p
    p=run(p,12)
    for rep in range(2):
        acc(t,f,w,good,i0,i1,nn,use,p,x0,dx,s,ds,order,Gn,Hn,rr,det)
        # robust scatter for every window, drop wild points and wild windows
        rm=np.full(K,np.nan)
        for j in range(K):
            if use[j]:
                g_=good[i0[j]:i1[j]]; r_=rr[i0[j]:i1[j]][g_]; rm[j]=np.sqrt(np.mean(r_**2)*len(r_)/max(len(r_)-order-1,1))
        md=np.nanmedian(rm/S[i0]); sg=np.nanmedian(rm)
        for j in range(K):
            if use[j]:
                if rm[j]/S[i0[j]]>3.0*md: 
                    # point clip first
                    pass
                sl=slice(i0[j],i1[j]); loc=max(md,1.0)*S[i0[j]]; good[sl]&=np.abs(rr[sl])<4.5*loc
                if good[sl].sum()<0.7*(i1[j]-i0[j]): use[j]=False
        p=run(p,8)
    H,g,chi,npt=acc(t,f,w,good,i0,i1,nn,use,p,x0,dx,s,ds,order,Gn,Hn,rr,det)
    N=int((Hn>0).sum()); 
    if N<3: return None
    sc=max(chi/max(npt,1),1.0); H2=H/sc; H2[3,3]+=pr; D=np.sqrt(np.diag(H2)); C=np.linalg.inv(H2/np.outer(D,D)+1e-12*np.eye(4))/np.outer(D,D)
    M=(Gn/sc).T@(Gn/sc)*N/max(N-2,1); CS=C@M@C
    nl=round((tl-p[0])/p[1]); c=np.array([1.0,nl,0,0]); off=(p[0]+nl*p[1]-tl)*86400
    ew=math.sqrt(c@C@c)*86400; es=math.sqrt(max(c@CS@c,0))*86400
    # individual transit residuals
    u=Hn>0; dn=Gn[u,0]/Hn[u]*86400; en=np.sqrt(sc/Hn[u])*86400; tn=p[0]+nn[u]*p[1]
    # grouped timing residuals
    ng=min(12,N//3) if N>=9 else N; o=np.array_split(np.arange(N),max(ng,1)); gd=np.array([np.sum(dn[i]/en[i]**2)/np.sum(1/en[i]**2) for i in o]); ge=np.array([1/math.sqrt(np.sum(1/en[i]**2)) for i in o])
    chi_n=np.sum((dn/en)**2)/max(N-2,1); chi_g=np.sum((gd/ge)**2)/max(ng-2,1)
    # early part: transits within 550 d of the listed epoch, period fixed to own fit
    ea=np.abs(tn-tl)<550; oe=off+(np.sum(dn[ea]/en[ea]**2)/np.sum(1/en[ea]**2) if ea.sum()>1 else np.nan); ee=1/math.sqrt(np.sum(1/en[ea]**2)) if ea.sum()>1 else np.nan
    return dict(off=off,err_w=ew,err_s=es,P=p[1],eP=math.sqrt(max(C[1,1],CS[1,1])),Tl=p[0]+nl*p[1]+BJ,nl=int(nl),N=N,k=p[2],ek=math.sqrt(C[2,2]),lnS=p[3],sc=sc,chi_n=chi_n,ng=ng,chi_g=chi_g,off_early=oe,err_early=ee,n_early=int(ea.sum()),
        eT0c=math.sqrt(max(C[0,0],CS[0,0]))*86400,_p=p,_nn=nn,_i0=i0,_i1=i1,_use=use&(Hn>0),_good=good,_det=det,_tmpl=(x0,dx,s),_tn=tn,_dn=dn,_en=en)

def one(planet,kepid,listed,listed_err,K):
    """listed: archive time (BJD); K: all DR25 rows of the star"""
    lc,tags=star(kepid); assert all(t==('TDB',2454833) for t in tags if isinstance(t,tuple)),tags
    m=K[K.pl_name==planet]
    if lc is None or len(m)==0: return None
    k=m.iloc[0]; P=float(k.koi_period); T0=float(k.koi_time0bk); T14=float(k.koi_duration)/24
    ror=float(k.koi_ror) if k.koi_ror==k.koi_ror else math.sqrt(max(k.koi_depth,10)*1e-6); b=float(k.koi_impact) if k.koi_impact==k.koi_impact else 0.3; teff=float(k.koi_steff) if k.koi_steff==k.koi_steff else 5700.
    oth=[(float(o.koi_time0bk),float(o.koi_period),float(o.koi_duration)/24) for o in K.itertuples() if o.Index!=k.name and o.koi_disposition in ('CONFIRMED','CANDIDATE') and abs(o.koi_period/P-1)>0.002]
    A=fit(lc,T0,P,T14,ror,b,k.koi_depth*1e-6,teff,2,0.5*T14+max(T14,4/24.),oth,listed-BJ)
    if A is None: return None
    return dict(planet=planet,listed_T0=listed,offset_s=round(A['off'],1),err_s=round(max(A['err_w'],A['err_s']),1),listed_err_s=listed_err,n_transits=A['N'])
if __name__=='__main__':
    if len(sys.argv)<2: sys.exit(__doc__)
    a=pd.read_csv(os.path.join(HERE,'archive_default_times.csv')).set_index('planet'); koi=pd.read_csv(os.path.join(DATA,'koi.csv'),low_memory=False); nm=pd.read_csv(os.path.join(DATA,'names.csv'))
    koi=koi.merge(nm[['koi_name','pl_name']].drop_duplicates('koi_name'),left_on='kepoi_name',right_on='koi_name',how='left'); want=sys.argv[2:] or [p for p in nm.pl_name.dropna() if p in a.index]; out=[]
    for p in want:
        kid=int(nm[nm.pl_name==p].kepid.iloc[0]); r=one(p,kid,float(a.T0[p]),round(float(a.T0_err_d[p])*86400,1) if a.T0_err_d[p]==a.T0_err_d[p] else '',koi[koi.kepid==kid])
        if r: out.append(r); print(r,flush=True)
    pd.DataFrame(out).to_csv('kepler_timing_out.csv',index=False)
