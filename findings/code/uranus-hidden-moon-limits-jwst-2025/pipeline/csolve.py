"""likelihood of trial sources in the joint model, for several prior widths, all exposures or subsets"""
import sys; sys.path.insert(0,'work/wD'); from cfg import *; from scipy.linalg import cholesky,solve_triangular
from cq import CAND
def assemble(js,names,extra=None):
    L,sg=modes(); n=len(L); c,sn,m,om=cidx(L); z0=m==0; N=np.zeros((2*n+6,2*n+6),'f8'); h=np.zeros(2*n+6); T={k:None for k in names}; c2=0
    for j in js:
        d=np.load(WD+'q%02d.npz'%j); G,b=d['G'],d['b']; C,S=phases(d['tg'],om); C=C.astype('f4');S=S.astype('f4'); Gcc=G[np.ix_(c,c)]; Gcs=G[np.ix_(c,sn)].copy(); Gss=G[np.ix_(sn,sn)].copy(); Gcs[:,z0]=0; Gss[z0]=0; Gss[:,z0]=0; CC=C.T@C; CS=C.T@S; SS=S.T@S
        N[:n,:n]+=Gcc*CC+Gcs*CS+Gcs.T*CS.T+Gss*SS; N[:n,n:2*n]+=-Gcc*CS+Gcs*CC-Gcs.T*SS+Gss*CS.T; N[n:2*n,n:2*n]+=Gcc*SS-Gcs*CS.T-Gcs.T*CS+Gss*CC
        bc=b[:,c]; bs=np.where(z0,0,b[:,sn]); h[:n]+=(C*bc+S*bs).sum(0); h[n:2*n]+=(-S*bc+C*bs).sum(0); N[2*n:,:2*n]+=d['QS']; N[2*n:,2*n:]+=d['SS']; h[2*n:]+=d['SD']; c2+=float(d['c2'])
        for k in names:
            q=np.load(WD+'c_%s_%02d.npz'%(k,j)); r=[np.concatenate([q['QG'],q['GX']],1).astype('f8'),q['GG'],q['GD']]; T[k]=r if T[k] is None else [x+y for x,y in zip(T[k],r)]
    N[n:2*n,:n]=N[:n,n:2*n].T; N[:2*n,2*n:]=N[2*n:,:2*n].T; return N,h,T,sg,c2
def evaluate(N,h,T,sg,scale):
    M=N.copy(); P=np.concatenate([1/(sg*scale)**2,1/(sg*scale)**2,np.zeros(6)]); i=np.arange(len(P)); M[i,i]+=P+1e-10*np.trace(N)/len(P); Lc=cholesky(M,lower=True,overwrite_a=True,check_finite=False); y=solve_triangular(Lc,h,lower=True,check_finite=False); out={}
    for k,(Q,GG,GD) in T.items(): Y=solve_triangular(Lc,Q.T,lower=True,check_finite=False); De=GG-(Y**2).sum(0); num=GD-Y.T@y; out[k]=(num/De,num/np.sqrt(De),1/np.sqrt(De))
    return out,Lc,y
if __name__=='__main__':
    v=int(sys.argv[1]); names=sys.argv[2].split(','); scales=[float(a) for a in sys.argv[3].split(',')]; js=list(range(1,11)) if v==1 else list(range(11,17)); t=time.time(); N,h,T,sg,c2=assemble(js,names); print('built %.0f s'%(time.time()-t),flush=True)
    for s in scales:
        o,_,_=evaluate(N,h,T,sg,s)
        for k in names:
            f,sn,e=o[k]; src=CAND[k][1]; ua=sorted({q[0] for q in src}); ul=sorted({q[1] for q in src}); g=sn.reshape(len(ua),len(ul)); ff=f.reshape(g.shape); ee=e.reshape(g.shape); b=np.unravel_index(np.argmax(g),g.shape); print('cand',k,'prior x%.1f'%s,'best a %.0f lon %.1f S/N %.1f flux %.1f+-%.1f'%(ua[b[0]],ul[b[1]],g[b],ff[b],ee[b]),'| S/N along radius at that lon:',' '.join('%d:%.1f'%(a,x) for a,x in zip(ua,g[:,b[1]])),'| flux:',' '.join('%.1f'%x for x in ff[:,b[1]]),'| S/N along lon:',' '.join('%.1f:%.1f'%(a,x) for a,x in zip(ul,g[b[0]])),flush=True)
