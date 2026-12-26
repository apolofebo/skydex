"""wave tools for the SW/LW comparison (uses the reduced data of ringred.py and lwring.py)"""
import sys; sys.path.insert(0,'work/code'); sys.path.insert(0,'work/wB/code'); from ringwave import *
W=os.path.expanduser('work/wB/'); JS={1:list(range(1,11)),2:list(range(11,17))}
class RedP(Red):
    def __init__(s,js,path):
        s.js=js; s.G=[];s.b=[];s.tg=[];s.st=[];s.c2=0; s.np=0
        for j in js:
            d=np.load(path%j); G=d['G'].astype('f8'); Nn=d['Nn']+np.diag(np.full(len(d['Nn']),1e-9*np.trace(d['Nn']))); K=np.linalg.solve(Nn,d['Gn'].T); s.G.append(G-d['Gn']@K); s.b.append(d['b']-d['bn']@K); s.tg.append(d['tg']); s.st.append(d['static']); s.c2+=d['c2'].sum()-np.einsum('ij,ij',d['bn']@np.linalg.inv(Nn),d['bn']); s.np+=9*int(d['npix'])
        s.K=len(s.G[0]); s.MF=(s.K//len(RN)-1)//2; s.st=np.array(s.st)
def sw(v): return RedP(JS[v],H+'ring/red_%02d.npz')
def lw(v): return RedP(JS[v],W+'data/'+os.environ.get('LWRED','red')+'/red_%02d.npz')
def span(R): t=np.concatenate([a.ravel() for a in R.tg]); return t.max()-t.min()
def single(R,b,r,m,om):
    """chi2 gain and amplitudes of one wave (ring r, m) on a grid of pattern speeds"""
    c,sn=R.ic(r,m); om=np.atleast_1d(om); N11=np.zeros(len(om));N12=N11.copy();N22=N11.copy();h1=N11.copy();h2=N11.copy()
    for G,bj,tg in zip(R.G,b,R.tg):
        C,S=rot(tg,m,om); gcc,gcs,gss=G[c,c],G[c,sn],G[sn,sn]; CC,CS,SS=(C*C).sum(0),(C*S).sum(0),(S*S).sum(0); N11+=gcc*CC+2*gcs*CS+gss*SS; N22+=gcc*SS-2*gcs*CS+gss*CC; N12+=-gcc*CS+gcs*(CC-SS)+gss*CS; h1+=C.T@bj[:,c]+S.T@bj[:,sn]; h2+=-S.T@bj[:,c]+C.T@bj[:,sn]
    D=N11*N22-N12**2; A=(N22*h1-N12*h2)/D; B=(N11*h2-N12*h1)/D; return h1*A+h2*B,A,B,D/np.sqrt(N11*N22)
def scan2(R,b,rmin,ms,grid):
    """full scan (ring, m, speed) with speeds given per m by grid(m)"""
    best=[]
    for m in ms:
        om=grid(m)
        for r in rmin:
            P,A,B,_=single(R,b,r,m,om); i=int(np.argmax(P)); best.append((P[i],r,int(m),float(om[i]),float(np.hypot(A[i],B[i]))))
    return sorted(best,reverse=True)
def priors(I0,modes,f=0.06): return [max(f*max(I0[q[0]],40),3.) for q in modes]
def refine(R,modes,sig,sweeps=2,width=0.45,T=None):
    """coordinate-wise refinement of the pattern speeds"""
    T=T or span(R); modes=[tuple(q) for q in modes]
    for s in range(sweeps):
        u,N,h,g=solve(R,modes,sig); b=resid(R,modes,u); mv=[]
        for k,(r,m,o) in enumerate(modes):
            b1=resid(R,[(r,m,o)],-u[k:k+1],b=b); dw=width*360/T/m; om=o+np.linspace(-dw,dw,31); P,A,B,_=single(R,b1,r,m,om); i=int(np.argmax(P)); 
            if 0<i<30: q=(P[i-1]-P[i+1])/(2*(P[i-1]-2*P[i]+P[i+1])); on=om[i]+q*(om[1]-om[0])
            else: on=om[i]
            on=o+0.7*(on-o); mv.append(abs(on-o)*m*T/360); modes[k]=(r,m,float(on)); P,A,B,_=single(R,b1,r,m,on); u[k]=(A[0],B[0]); b=resid(R,[modes[k]],u[k:k+1],b=b1)
    u,N,h,g=solve(R,modes,sig); return modes,u,N,h,g,np.max(mv)
def clean(R,I0,nmax,ms=range(1,61),rs=(0,1,2,3,4,5,6,7,9),lo=300.,hi=2500.,sep=0.75,batch=8,thr=60.,f=0.06,verbose=True,log=''):
    T=span(R); grid=lambda m:np.arange(max(lo,m and 0),hi,max(3.,0.12*360/T/m)); modes=[]; b=R.b; t=time.time(); hist=[]
    while len(modes)<nmax:
        L=scan2(R,b,rs,ms,grid); new=[]
        for P,r,m,o,A in L:
            if P<thr or len(new)>=batch: break
            if any(q[1]==m and abs(q[2]-o)*m*T/360<sep and (q[0]==r or abs(RA[q[0]]-RA[r])<1300) for q in modes+new): continue
            new.append((r,m,o)); hist.append((len(hist)+1,RN[r],m,o,np.sqrt(P)))
        if not new: break
        modes+=new; sig=priors(I0,modes,f); modes,u,N,h,g,mv=refine(R,modes,sig,1); b=resid(R,modes,u)
        if verbose: print(log,'n',len(modes),'chi2/dof %.3f'%((R.c2-g)/R.np),'%.0f s'%(time.time()-t),' | '.join('%s %d %.0f'%(RN[q[0]],q[1],q[2]) for q in new),flush=True)
    sig=priors(I0,modes,f); modes,u,N,h,g,mv=refine(R,modes,sig,3); return modes,u,N,h,g,hist
def light(v,ch):
    """ring light DN/deg; LW values of the blended rings are scaled from SW with the ratio of the group sums"""
    R=sw(v) if ch=='sw' else None; I=np.median(np.array([np.load(H+'ring/red_%02d.npz'%j)['static'] for j in JS[v]])[:,np.arange(10)*201],0); 
    if ch=='sw': return np.where(np.arange(10)==8,40,I)
    L=np.median(np.array([np.load(W+'data/red/red_%02d.npz'%j)['static'] for j in JS[v]])[:,np.arange(10)*201],0); out=I.copy()
    for g in ((0,1,2),(3,),(4,),(5,6,7),(9,)): g=list(g); out[g]=I[g]*L[g].sum()/I[g].sum()
    out[8]=12; return out
