# gn.py: Gauss-Newton joint fit with nuisance priors, for any list of DS objects. Layout -> light tables
from fitx import *
class Fit:
    """nuisance: Gamma, NH, NH-gradient (per 300"), Gamma-gradient, blur slope alpha, OOT scale"""
    def __init__(s,ds,pri=dict(G=(2.5,0.5),NH=(2.5,1.5),dNH=(0.,1e-6),dG=(0.,1e-6),al=(0.,0.06),oot=(1.,0.1)),errfloor=0.0):
        s.ds=ds; s.pri=dict(pri); s.floor=errfloor
        d=ds; jj=np.where(d.keep)[0]; s.jj=jj; s.n=len(jj); s.nk=d.nk
        s.rm=(0.5*(d.R[:-1]+d.R[1:])[jj]/300.); s.p=dict(G=2.5,NH=2.5,dNH=0.,dG=0.,al=0.,oot=1.)
    def shape(s,G,nh):
        key=(round(G,5),round(nh,5)); 
        if not hasattr(s,'cache'): s.cache={}
        if key not in s.cache: s.cache[key]=s.ds.snrshape(G,nh)*1.0
        return s.cache[key]
    def run(s,L,Lal=None,niter=6,full=False,start=None):
        """L[k,j] light fractions, Lal = dL/dalpha"""
        d=s.ds; jj=s.jj; n=s.n; nk=s.nk; p=dict(start or s.p); W=d.W[:,jj]; W0=d.W0[jj]; eff=d.eff[:,jj]; C=d.C[:,jj]; O=d.O[:,jj]
        v=np.maximum(C,4.)+(s.floor*C)**2; N=None; nb=nk*(2 if d.bkg=='both' else 1); last=1e99
        names=['G','NH','dNH','dG','al','oot']; act=[q for q in names if s.pri[q][1]>1e-5 and not(q=='al' and Lal is None)]
        A0=None
        for it in range(niter):
            Lc=L+(p['al']*Lal if Lal is not None else 0)
            def sh(G,nh): return s.shape(G,nh)
            base=sh(p['G'],p['NH']); hG=0.02; hN=0.02
            dsG=(sh(p['G']+hG,p['NH'])-sh(p['G']-hG,p['NH']))/(2*hG); dsN=(sh(p['G'],p['NH']+hN)-sh(p['G'],p['NH']-hN))/(2*hN)
            S=base[:,None]+dsN[:,None]*p['dNH']*(s.rm-0.5)[None]+dsG[:,None]*p['dG']*(s.rm-0.5)[None]
            # blocks: A_k, B_k, (Bv_k), N_j, nuisance
            ncol=nk+nb+n+len(act); M=np.zeros((nk*n,ncol)); idx=np.arange(nk*n).reshape(nk,n)
            for k in range(nk):
                M[idx[k],k]=Lc[k][jj]*eff[k]
                if d.bkg=='vig': M[idx[k],nk+k]=W[k]
                else: M[idx[k],nk+k]=W0
                if d.bkg=='both': M[idx[k],2*nk+k]=W[k]
                M[idx[k],nk+nb+np.arange(n)]=S[k]*W[k]
            D=(C-O*p['oot']).ravel()
            c0=nk+nb+n; sc=np.sqrt((M**2).sum(0)); sc[sc==0]=1
            if it==0:
                w=1/np.sqrt(v.ravel()); Q=(M/sc)[:,:c0]*w[:,None]; H0=Q.T@Q; sol=np.linalg.solve(H0+1e-9*np.eye(c0),Q.T@(D*w)); lin=sol/sc[:c0]
            A=lin[:nk]; N=lin[nk+nb:nk+nb+n]
            for i,q in enumerate(act):
                if q=='G': col=(dsG[:,None]*N[None])*W
                elif q=='NH': col=(dsN[:,None]*N[None])*W
                elif q=='dNH': col=(dsN[:,None]*N[None]*(s.rm-0.5)[None])*W
                elif q=='dG': col=(dsG[:,None]*N[None]*(s.rm-0.5)[None])*W
                elif q=='al': col=A[:,None]*Lal[:,jj]*eff
                elif q=='oot': col=O
                M[:,c0+i]=col.ravel()
            sc=np.sqrt((M**2).sum(0)); sc[sc==0]=1; w=1/np.sqrt(v.ravel()); Q=(M/sc)*w[:,None]
            Hh=Q.T@Q; rhs=Q.T@(D*w)
            for i,q in enumerate(act):
                mu,sg=s.pri[q]; a=1/(sg*sc[c0+i])**2; Hh[c0+i,c0+i]+=a; rhs[c0+i]+=a*(mu-p[q])*sc[c0+i]
            sol=np.linalg.solve(Hh+1e-10*np.eye(ncol),rhs)/sc; lin=sol[:c0]; dp=sol[c0:]
            m=(M@sol).reshape(nk,n); mod=np.maximum(m+O*p['oot'],3.); v=mod+(s.floor*mod)**2
            for i,q in enumerate(act):
                stp=dict(G=0.6,NH=1.0,dNH=1.0,dG=.5,al=0.1,oot=.2)[q]; p[q]=float(p[q]+np.clip(dp[i],-stp,stp))
            p['NH']=min(max(p['NH'],0.05),9.); p['G']=min(max(p['G'],0.3),6)
            pr=sum(((p[q]-s.pri[q][0])/s.pri[q][1])**2 for q in act)
            ch=(((D.reshape(nk,n)-m)**2)/v).sum()+pr
            if abs(ch-last)<0.02 and it>1: break
            last=ch
        s.p=p
        if full: return dict(chi=ch,p=dict(p),A=lin[:nk],B=lin[nk:nk+nb],N=lin[nk+nb:nk+nb+n],D=D.reshape(nk,n),m=m,v=v,S=S,eff=eff,W=W,W0=W0,L=Lc[:,jj],prior=pr,ndof=nk*n-(nk+nb+n)-1)
        return ch
def _eval(s,L,Lal,p):
    d=s.ds; jj=s.jj; n=s.n; nk=s.nk; W=d.W[:,jj]; W0=d.W0[jj]; eff=d.eff[:,jj]; C=d.C[:,jj]; O=d.O[:,jj]; nb=nk*(2 if d.bkg=='both' else 1)
    Lc=L+(p['al']*Lal if Lal is not None else 0); hG=.02;hN=.02
    base=s.shape(p['G'],p['NH']); S=base[:,None]*np.ones(n)
    if abs(p['dNH'])>0: S=S+((s.shape(p['G'],p['NH']+hN)-s.shape(p['G'],p['NH']-hN))/(2*hN))[:,None]*p['dNH']*(s.rm-0.5)[None]
    if abs(p['dG'])>0: S=S+((s.shape(p['G']+hG,p['NH'])-s.shape(p['G']-hG,p['NH']))/(2*hG))[:,None]*p['dG']*(s.rm-0.5)[None]
    S=np.maximum(S,1e-4)
    c0=nk+nb+n; M=np.zeros((nk*n,c0)); idx=np.arange(nk*n).reshape(nk,n)
    for k in range(nk):
        M[idx[k],k]=Lc[k][jj]*eff[k]; M[idx[k],nk+k]=W[k] if d.bkg=='vig' else W0
        if d.bkg=='both': M[idx[k],2*nk+k]=W[k]
        M[idx[k],nk+nb+np.arange(n)]=S[k]*W[k]
    D=(C-O*p['oot']).ravel(); sc=np.sqrt((M**2).sum(0)); sc[sc==0]=1; Q0=M/sc; v=np.maximum(C,4.).ravel()
    for it in range(4):
        w=1/v; H0=Q0.T@(Q0*w[:,None]); sol=np.linalg.solve(H0+1e-10*np.eye(c0),Q0.T@(D*w)); m=Q0@sol; mod=np.maximum(m+(O*p['oot']).ravel(),3.); v=mod+(s.floor*mod)**2
    act=[q for q in ('G','NH','dNH','dG','al','oot') if s.pri[q][1]>1e-5]; pr=sum(((p[q]-s.pri[q][0])/s.pri[q][1])**2 for q in act)
    ch=((D-m)**2/v).sum()+pr; lin=sol/sc
    return ch,dict(chi=ch,p=dict(p),A=lin[:nk],B=lin[nk:nk+nb],N=lin[nk+nb:c0],D=D.reshape(nk,n),m=m.reshape(nk,n),v=v.reshape(nk,n),S=S,eff=eff,W=W,W0=W0,L=Lc[:,jj],prior=pr,ndof=nk*n-c0-1)
def solve(s,L,Lal,starts=None,niter=14,full=False):
    best=None
    for st in (starts or [dict(G=2.5,NH=2.,dNH=0.,dG=0.,al=0.,oot=1.),dict(G=2.2,NH=1.0,dNH=0.,dG=0.,al=0.,oot=1.),dict(G=2.8,NH=3.2,dNH=0.,dG=0.,al=0.,oot=1.)]):
        s.run(L,Lal,start=st,niter=niter); r=_eval(s,L,Lal,s.p)
        if best is None or r[0]<best[0]: best=r
    s.p=dict(best[1]['p']); return best[1] if full else best[0]
Fit.solve=solve
def light2(d,sheets,g=None,da=0.02):
    if d.rad is None: d.rad=Rad(d.R,dk=1e-3,kmax=2.5)
    if not hasattr(d,'kh'): d.kh={}
    L=[];L2=[]
    for k in range(d.nk):
        E=d.Em[k]; r0,al=d.psf(E)
        if k not in d.kh: d.kh[k]=np.c_[khat_king(d.rad.k,r0,al),khat_king(d.rad.k,r0,al+da)]
        F=d.rad.J@(expo(d.rad.k,E,sheets,g)[:,None]*d.kh[k]); F[0]=0; q=np.diff(F,axis=0); L.append(q[:,0]); L2.append(q[:,1])
    L=np.array(L); return L,(np.array(L2)-L)/da
DSETS=[('0694030101','pn'),('0722090101','pn'),('0405680201','pn'),('0694030101','mos1'),('0694030101','mos2'),('0722090101','mos2'),('0405680201','mos1'),('0405680201','mos2')]
if __name__=='__main__':
    t0=time.time(); 
    for ob,ins in DSETS[:3]:
        d=DS(ob,ins,psf=PSF[ins],bkg='unvig'); f=Fit(d)
        for lay in ([],[(0.5,1.)],[(0.7,1.)],[(0.8,1.)],[(0.88,1.)],[(0.95,1.)],[('u',1.)]):
            L,La=light2(d,lay); c=f.run(L,La); print(d.name,lay,'chi2 %.1f'%c,{k:round(v,2) for k,v in f.p.items()},'t %.1f'%(time.time()-t0)); sys.stdout.flush()
