"""six-element orbits of single moons with exposure centres fixed: from centroids (bright) or by maximising the matched-filter sum (faint)"""
import sys,numpy as np,os,pickle
sys.path.insert(0,os.path.expanduser('work/code')); from epsf import *
from scipy.optimize import least_squares,minimize
from scipy.ndimage import map_coordinates
NAMES=list(IDS)
def ctx(ch,js):
    F0=fits(ch); L=[]
    for j in js:
        q,m,o,cam,T,co=setup(ch,j,F0); L.append((j,q['cen'][j],o,cam,T,co,(o.emit(T.ravel())-q['epoch'])*86400))
    return F0[visit(js[0])],L
def pos(c,p,te=None):
    j,cen,o,cam,T,co,t=c; xi,eta=o.proj(orbit(p,t)); x,y=cam.sky2pix(xi,eta,*cen); return x-co[...,0].ravel(),y-co[...,1].ravel()
def fitcent(js,name,p0):
    q,L=ctx('sw',js); R=np.load(O+'cent_sw.npy'); R=R[(R[:,2]==NAMES.index(name))]
    def f(P):
        p=(P[0]*1e4,P[1],P[2]*.01,P[3]*.01,P[4]*.01,P[5]*.01); out=[]
        for c in L:
            x,y=pos(c,p); x=x.reshape(-1,9).mean(1); y=y.reshape(-1,9).mean(1); s=R[R[:,0]==c[0]]; i=s[:,1].astype(int); out+=[(s[:,4]-x[i])/.03,(s[:,5]-y[i])/.03]
        return np.concatenate(out+[np.asarray(P[2:])*.05])
    s=least_squares(f,[p0[0]/1e4,p0[1],0,0,0,0],loss='soft_l1',f_scale=2,x_scale='jac',max_nfev=60); P=s.x; C=np.sqrt(np.diag(np.linalg.pinv(s.jac.T@s.jac))); r=s.fun[:-4]*.03
    return np.array([P[0]*1e4,P[1],P[2]*.01,P[3]*.01,P[4]*.01,P[5]*.01]),C,1.4826*np.median(np.abs(r))
def score(js,L,F,D,p,c0=640):
    n=0;d=0
    for g,c in enumerate(L):
        x,y=pos(c,p); f=F[c[0]]; 
        n+=sum(map_coordinates(f[q],[[y[q]-c0],[x[q]-c0]],order=1)[0] for q in range(len(x))); X=x.reshape(-1,9).mean(1); Y=y.reshape(-1,9).mean(1); DD=D[c[0]]
        d+=9*sum(map_coordinates(DD[i],[[Y[i]-c0],[X[i]-c0]],order=1)[0] for i in range(len(X)))
    return n,d
def optimise(js,p0,free=(1,1,1,1,1,1),da=60.,verbose=True):
    q,L=ctx('sw',js); F={j:np.load(H+'F/%02d.npy'%j,mmap_mode='r') for j in js}; D={j:np.load(H+'F/D%02d.npy'%j,mmap_mode='r') for j in js}; sc=np.array([da,np.radians(.1),.001,.001,.002,.002])
    # load small boxes once around the starting track to make evaluation fast
    B=[]
    for c in L:
        x,y=pos(c,p0); f=F[c[0]]; h=7; b=np.zeros((len(x),2*h+1,2*h+1)); ix=np.rint(x).astype(int); iy=np.rint(y).astype(int)
        for k in range(len(x)): b[k]=f[k][iy[k]-h-640:iy[k]+h+1-640,ix[k]-h-640:ix[k]+h+1-640]
        X=x.reshape(-1,9).mean(1); Y=y.reshape(-1,9).mean(1); d=9*sum(map_coordinates(D[c[0]][i],[[Y[i]-640],[X[i]-640]],order=1)[0] for i in range(len(X))); B.append((b,ix-h,iy-h,d))
    den=sum(b[3] for b in B); K=np.arange(900)
    def val(p):
        s=0
        for c,(b,x0,y0,_) in zip(L,B):
            x,y=pos(c,p); s+=map_coordinates(b,[np.arange(len(x)),y-y0,x-x0],order=1,mode='constant').sum()
        return s
    fr=np.array(free,bool)
    def f(u): p=np.array(p0,float); p[fr]+=u*sc[fr]; return -val(p)/np.sqrt(den)+0.02*np.sum(u[2:]**2) if fr.sum()>2 else -val(p)/np.sqrt(den)
    best=None
    for st in (np.zeros(fr.sum()),):
        s=minimize(f,st,method='Nelder-Mead',options=dict(xatol=.01,fatol=.01,maxiter=1500,initial_simplex=np.vstack([st]+[st+np.eye(len(st))[i] for i in range(len(st))])))
        if best is None or s.fun<best.fun: best=s
    p=np.array(p0,float); p[fr]+=best.x*sc[fr]; return p,val(p)/np.sqrt(den),val(p)/den
if __name__=='__main__':
    F0=fits('sw')
    for v,js,st in ((1,list(range(1,11)),dict(Perdita=(76500,98.4),Ophelia=(53760,293.2),Cordelia=(49575,352.2),U28=(56250,57.4))),(2,list(range(11,17)),dict(Perdita=(76400,254.7),Ophelia=(53750,196.6),Cordelia=(49500,291.1),U28=(56250,71.7)))):
        q=F0[v]
        for nme in ('Perdita','Ophelia'):
            a,l=st[nme]; p,C,rm=fitcent(js,nme,(a,np.radians(l))); q['orb'][nme]=p; print(v,nme,'a %.1f+-%.1f lon %.3f+-%.3f e %.4f i %.3f rms %.3f px'%(p[0],C[0]*1e4,np.degrees(p[1])%360,np.degrees(C[1]),np.hypot(p[2],p[3]),np.degrees(np.hypot(p[4],p[5])),rm),flush=True)
        for nme in ('U28','Cordelia'):
            a,l=st[nme]; p,s,f=optimise(js,(a,np.radians(l),0,0,0,0),(1,1,0,0,0,0)); print(v,nme,'circular a %.1f lon %.3f score %.1f flux %.2f'%(p[0],np.degrees(p[1])%360,s,f)); p,s,f=optimise(js,p); q['orb'][nme]=p; print(v,nme,'full a %.1f lon %.3f e %.4f i %.3f score %.1f flux %.2f'%(p[0],np.degrees(p[1])%360,np.hypot(p[2],p[3]),np.degrees(np.hypot(p[4],p[5])),s,f),flush=True)
        pickle.dump(q,open(O+'orb_sw_v%d.pkl'%v,'wb'))
