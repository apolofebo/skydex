# sol.py: joint fit with remnant glow = smooth curve of radius (nodes, constant inside the first) + small free scatter per annulus (prior), background per band, nuisance priors
from gn import *
NODES=np.array([60.,130.,220.,330.,450.,560.])
PRI=dict(G=(2.5,0.4),NH=(2.0,1.0),dNH=(0.,0.4),dG=(0.,1e-6),al=(0.,0.05),oot=(1.,0.1))
class Sol:
    def __init__(s,d,pri=None,scat=0.10,floor=0.0,nodes=NODES,bpos=True):
        s.d=d; s.pri=dict(PRI); s.pri.update(pri or {}); s.floor=floor; s.scat=scat
        s.jj=np.where(d.keep)[0]; s.n=len(s.jj); s.nk=d.nk; r=(0.5*(d.R[:-1]+d.R[1:]))[s.jj]; s.r=r; s.rm=r/300.
        nd=nodes[nodes<=r.max()*1.12]; s.Bn=np.array([np.interp(r,nd,np.eye(len(nd))[i]) for i in range(len(nd))]).T   # n x K
        s.K=len(nd); s.C=d.C[:,s.jj]; s.O=d.O[:,s.jj]; s.W=d.W[:,s.jj]; s.W0=d.W0[s.jj]; s.eff=d.eff[:,s.jj]; s.cache={}
        s.nb=s.nk*(2 if d.bkg=='both' else 1); s.act=[q for q in ('G','NH','dNH','dG','al','oot') if s.pri[q][1]>1e-5]
        s.Nmed=None
    def shape(s,G,nh):
        k=(round(G,5),round(nh,5))
        if k not in s.cache: s.cache[k]=s.d.snrshape(G,nh)
        return s.cache[k]
    def build(s,L,p):
        nk,n=s.nk,s.n; K=s.K; hG=hN=.02
        b=s.shape(p['G'],p['NH']); dG=(s.shape(p['G']+hG,p['NH'])-s.shape(p['G']-hG,p['NH']))/(2*hG); dN=(s.shape(p['G'],p['NH']+hN)-s.shape(p['G'],p['NH']-hN))/(2*hN)
        S=np.maximum(b[:,None]+dN[:,None]*p['dNH']*(s.rm-.5)[None]+dG[:,None]*p['dG']*(s.rm-.5)[None],1e-4)
        c0=nk+s.nb+K+n; M=np.zeros((nk,n,c0))
        for k in range(nk):
            M[k,:,k]=L[k][s.jj]*s.eff[k]; M[k,:,nk+k]=s.W[k] if s.d.bkg=='vig' else s.W0
            if s.d.bkg=='both': M[k,:,2*nk+k]=s.W[k]
            q=(S[k]*s.W[k])[:,None]; M[k,:,nk+s.nb:nk+s.nb+K]=s.Bn*q; M[k,np.arange(n),nk+s.nb+K+np.arange(n)]=q[:,0]
        return M,S,dG,dN,c0
    def fit(s,L0,Lal=None,starts=None,niter=12,full=False):
        best=None
        for st in (starts or [dict(G=2.5,NH=2.,dNH=0.,dG=0.,al=0.,oot=1.),dict(G=2.5,NH=3.,dNH=0.,dG=0.,al=0.,oot=1.)]):
            p=dict(st); act=[q for q in s.act if not(q=='al' and Lal is None)]; v=np.maximum(s.C,4.); last=1e99; Nm=s.Nmed or 1e-6
            for it in range(niter):
                L=L0+(p['al']*Lal if Lal is not None else 0); M,S,dG,dN,c0=s.build(L,p); D=s.C-s.O*p['oot']; pen=np.zeros(c0)
                for sub in range(2 if it else 3):
                    sc=np.sqrt((M**2).sum((0,1))); sc[sc==0]=1; Q=(M/sc/np.sqrt(v)[:,:,None]).reshape(-1,c0); pen[-s.n:]=1/(s.scat*Nm)**2
                    if s.d.bkg=='both': pass
                    H0=Q.T@Q+np.diag(pen/sc**2+1e-10); lin=np.linalg.solve(H0,Q.T@(D/np.sqrt(v)).ravel())/sc; m=(M@lin); mod=np.maximum(m+s.O*p['oot'],3.); v=mod+(s.floor*mod)**2
                    N=s.Bn@lin[-s.n-s.K:-s.n]+lin[-s.n:]; Nm=max(np.median(np.abs(N)),1e-12)
                dev=lin[-s.n:]; pr=sum(((p[q]-s.pri[q][0])/s.pri[q][1])**2 for q in act)+((dev/(s.scat*Nm))**2).sum(); ch=((D-m)**2/v).sum()+pr
                cur=(ch,dict(p),lin.copy(),m,v.copy(),S,L,N,D,Nm)
                if best is None or ch<best[0]-1e-6: best=cur
                if abs(last-ch)<0.01 and it>2: break
                last=ch
                # Gauss-Newton step on nuisance
                cols=[]
                for q in act:
                    if q=='G': c=dG[:,None]*N[None]*s.W
                    elif q=='NH': c=dN[:,None]*N[None]*s.W
                    elif q=='dNH': c=dN[:,None]*(N*(s.rm-.5))[None]*s.W
                    elif q=='dG': c=dG[:,None]*(N*(s.rm-.5))[None]*s.W
                    elif q=='al': c=lin[:s.nk][:,None]*Lal[:,s.jj]*s.eff
                    elif q=='oot': c=s.O
                    cols.append(c)
                X=np.concatenate([M,np.array(cols).transpose(1,2,0)],2); c1=X.shape[2]; sc=np.sqrt((X**2).sum((0,1))); sc[sc==0]=1; Q=(X/sc/np.sqrt(v)[:,:,None]).reshape(-1,c1)
                P=np.zeros(c1); P[c0-s.n:c0]=1/(s.scat*Nm)**2; rhs=Q.T@(D/np.sqrt(v)).ravel()
                for i,q in enumerate(act): P[c0+i]=1/s.pri[q][1]**2; rhs[c0+i]+=(s.pri[q][0]-p[q])/s.pri[q][1]**2/sc[c0+i]
                so=np.linalg.solve(Q.T@Q+np.diag(P/sc**2+1e-10),rhs)/sc
                for i,q in enumerate(act): p[q]=float(p[q]+np.clip(so[c0+i],*{'G':(-.5,.5),'NH':(-.7,.7),'dNH':(-.5,.5),'dG':(-.3,.3),'al':(-.05,.05),'oot':(-.15,.15)}[q]))
                p['NH']=min(max(p['NH'],.05),9.); p['G']=min(max(p['G'],.3),6.)
        s.p=best[1]; s.Nmed=best[9]
        if full: 
            ch,p,lin,m,v,S,L,N,D,Nm=best; nk=s.nk; return dict(chi=ch,p=p,A=lin[:nk],B=lin[nk:nk+s.nb],N=N,D=D,m=m,v=v,S=S,L=L[:,s.jj],eff=s.eff,W=s.W,W0=s.W0,R=s.d.R,jj=s.jj,Em=s.d.Em,ndof=nk*s.n-nk-s.nb-s.K-1)
        return best[0]
if __name__=='__main__':
    np.set_printoptions(linewidth=200,suppress=True,precision=3)
    for ob,ins in DSETS:
        if not os.path.exists(H+f'tab_{ob}_{ins}.npz'): continue
        d=DS(ob,ins,psf=PSF[ins],bkg='unvig',rmax=480); s=Sol(d)
        for lay in ([],[(0.75,.02)],[(0.9,.35)],[(0.9,.35),(0.5,.65)],[(0.5,1.)],[(0.7,1.)],[(0.88,1.)],[('u',1.)],[('u',2.)]):
            L,La=light2(d,lay); r=s.fit(L,La,full=True); print(d.name,lay,'chi2 %.1f'%r['chi'],r['ndof'],{k:round(v,2) for k,v in r['p'].items()},'N/med',np.round(r['N']/np.median(r['N']),2)[[0,3,6,9,12,15]])
