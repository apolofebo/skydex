"""physical wave family: every ring carries, for each m, a co-moving term (omega=m n) and its epicyclic side terms (m-1)n, (m+1)n [resonantly forced waves fall on these]; epsilon also (m-2)n, (m+2)n because of its eccentric shape. Ridge priors from the smoothed power of the previous pass."""
import sys; sys.path.insert(0,'work/wB/code'); from wv import *
def fam(MM,rings,eps2=True,lowfree=True):
    L=[];F=[]
    for r in rings:
        n=ND[r]
        for m in range(1,MM+1):
            for k in ((-2,-1,0,1,2) if (RN[r] in ('epsilon','gamma','delta') and eps2) else (-1,0,1)):
                w=(m+k)*n
                if m+k==0: continue      # static in the inertial frame: removed with the scene
                L.append((r,m,w/m)); F.append(k)
    return L,np.array(F)
def fitfam(R,I,MM,rings,passes=3,f0=0.03,verbose=True):
    L,F=fam(MM,rings); ri=np.array([q[0] for q in L]); mi=np.array([q[1] for q in L]); sig=f0*np.maximum(I[ri],5.)*np.minimum(1,(12./mi)**0.5); t=time.time()
    for p in range(passes):
        u,N,h,g=solve(R,L,sig); s2=(R.c2-g)/R.np; P=(u**2).mean(1); d=np.diag(N).reshape(2,-1).mean(0); var=1/(d/s2+1/sig**2)
        ns=sig.copy()
        for r in rings:
            for k in np.unique(F):
                s=(ri==r)&(F==k)
                if not s.any(): continue
                o=np.argsort(mi[s]); pw=(P[s]+var[s])[o]; w=np.array([np.exp(np.mean(np.log(np.maximum(pw[max(0,i-3):i+4],1e-8)))) for i in range(len(pw))]); w=np.maximum(w*1.8,0.6*pw); x=np.empty(s.sum()); x[o]=np.sqrt(w); ns[s]=x
        if verbose: print('pass',p,'unknowns',2*len(L),'chi2/dof %.3f'%s2,'%.0f s'%(time.time()-t),flush=True)
        sig=np.maximum(ns,1e-4*np.maximum(I[ri],5.))
    return L,F,u,sig,s2,N
if __name__=='__main__':
    v=int(sys.argv[1]); ch=sys.argv[2]; MM=int(sys.argv[3]); R=sw(v) if ch=='sw' else lw(v); I=light(v,ch); T=span(R); print(ch,'visit',v,'chi2/dof start %.3f'%(R.c2/R.np)); L,F,u,sig,s2,N=fitfam(R,I,MM,[0,1,2,3,4,5,6,7,9]); b=resid(R,L,u); grid=lambda m:np.arange(300.,2500.,max(4.,0.2*360/T/m)); Q=scan2(R,b,range(10),range(1,99),grid); print('left over after the family:',' | '.join('%s %d %.0f (%.1f)'%(RN[q[1]],q[2],q[3],np.sqrt(q[0]/s2)) for q in Q[:24]))
    ri=np.array([q[0] for q in L]); mi=np.array([q[1] for q in L]); am=np.hypot(u[:,0],u[:,1])
    for r in (3,4,5,6,7,9):
        print('  %-8s rms wave height (%% of ring light) by family and m range:'%RN[r],end=' ')
        for k in np.unique(F[ri==r]): print('k=%+d: '%k+' '.join('%.2f'%(100*np.sqrt(np.mean(am[(ri==r)&(F==k)&(mi>=a)&(mi<b_)]**2))/I[r]) for a,b_ in ((1,5),(5,12),(12,25),(25,45),(45,MM+1))),end=' ; ')
        print()
    pickle.dump(dict(modes=L,fam=F,u=u,sig=sig,I=I,s2=s2),open(W+'data/fam_%s_v%d.pkl'%(ch,v),'wb'))
