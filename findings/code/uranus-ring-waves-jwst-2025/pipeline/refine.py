"""empirical-Bayes joint fit (prior width per ring, family and wavenumber from the data) plus frequency shift and growth rate of the strong waves"""
import sys; sys.path.insert(0,'work/wC'); from wf import *
def rot2(tg,w,tw):
    """like wf.rot; waves flagged tw get the extra factor t (deg->rad) used for frequency shifts"""
    ph=np.radians(np.multiply.outer(tg,np.asarray(w,float))); f=np.where(np.asarray(tw)[None,None,:],np.radians(tg)[:,:,None],1.); C=(np.cos(ph)*f).mean(1); S=(np.sin(ph)*f).mean(1); return C-C.mean(0),S-S.mean(0)
def normal2(R,r,m,w,tw,b=None):
    n=len(r); c,sn=R.ic(r,m); N=np.zeros((2*n,2*n)); h=np.zeros(2*n)
    for G,bj,tg in zip(R.G,b or R.b,R.tg):
        C,S=rot2(tg,w,tw); Gcc,Gcs,Gss=G[np.ix_(c,c)],G[np.ix_(c,sn)],G[np.ix_(sn,sn)]; CC=C.T@C; CS=C.T@S; SS=S.T@S
        N[:n,:n]+=Gcc*CC+Gcs*CS+Gcs.T*CS.T+Gss*SS; N[:n,n:]+=-Gcc*CS+Gcs*CC-Gcs.T*SS+Gss*CS.T; N[n:,n:]+=Gcc*SS-Gcs*CS.T-Gcs.T*CS+Gss*CC
        h[:n]+=(C*bj[:,c]+S*bj[:,sn]).sum(0); h[n:]+=(-S*bj[:,c]+C*bj[:,sn]).sum(0)
    N[n:,:n]=N[:n,n:].T; return N,h
def smooth(P,m,sel,wd=3):
    out=np.zeros(len(P))
    for i in np.flatnonzero(sel):
        q=sel&(np.abs(m-m[i])<=wd); o=np.sort(P[q]); out[i]=o[:max(1,int(np.ceil(.8*len(o))))].mean()     # upper values trimmed: single strong lines do not widen the neighbours' prior
    return out
if __name__=='__main__':
    v=int(sys.argv[1]); M=int(sys.argv[2]); t=time.time(); R=Red(list(range(1,11)) if v==1 else list(range(11,17))); r=[];m=[];k=[]
    KK={'epsilon':(-3,-2,-1,0,1,2,3),'gamma':(-2,-1,0,1,2),'delta':(-3,-2,-1,0,1,2,3),'eta':(-1,0,1)}
    for i,nme in enumerate(RN):
        for kk in KK.get(nme,(-1,0,1)):
            for mm in range(0,(M if nme in('gamma','eta','delta','epsilon') else 40)+1):
                if mm+kk<=0: continue
                r.append(i);m.append(mm);k.append(kk)
    r,m,k=map(np.array,(r,m,k)); w=m*ND[r]+k*KP[r]; n0=len(r); I0=np.maximum(R.I0,50.); strong=[]
    if v==1: ref=pickle.load(open(W+'grid_v1.pkl','rb'))
    else: ref=pickle.load(open(W+'fine_v1.pkl','rb'))
    A0=np.hypot(ref['u'][:len(ref['r'])],ref['u'][len(ref['r']):]); a0={(x,y,z):(a,e) for x,y,z,a,e in zip(ref['r'],ref['m'],ref['k'],A0,ref['e'])}
    if v==1: a0={q:(a,e) for q,(a,e) in a0.items()}
    Am=np.array([a0.get(q,(0,1.))[0] for q in zip(r,m,k)]); Er=np.array([a0.get(q,(0,1.))[1] for q in zip(r,m,k)]); sig=np.zeros(n0)
    def prior(Am,Er):
        s=np.zeros(n0)
        for i in range(10):
            for kk in range(-3,4):
                sel=(r==i)&(k==kk)
                if sel.any(): s[sel]=np.sqrt(np.maximum(smooth(Am**2/2,m,sel)[sel]-0*Er[sel]**2,(3e-4*I0[i])**2+.03**2))
        big=Am>4*s; s[big]=Am[big]; return 1.5*s
    sig=prior(Am,Er); N,h=normal2(R,r,m,w,np.zeros(n0,bool)); print('visit',v,'waves',n0,'normal %.0f s'%(time.time()-t),flush=True)
    for it in range(3 if v==1 else 2):
        u,L,g=solve(N,h,sig); s2=(R.c2-g)/R.np; Li=np.linalg.inv(L); cov=np.einsum('ij,ij->j',Li,Li)*max(s2,1); e=np.sqrt((cov[:n0]+cov[n0:])/2); A=np.hypot(u[:n0],u[n0:]); print('it',it,'chi2/dof %.4f'%s2,'%.0f s'%(time.time()-t),flush=True)
        if v==1: sig=prior(A,e)
    SN=A/e; pickle.dump(dict(r=r,m=m,k=k,w=w,u=u,e=e,I0=R.I0,s2=s2,t0=R.t0,sig=sig),open(W+'fine_v%d.pkl'%v,'wb'))
    # frequency shifts and growth of the strong waves
    s=np.flatnonzero((SN>(25 if v==1 else 15))&(r!=8)); s=s[np.argsort(-SN[s])][:160]; r2,m2,w2=np.r_[r,r[s]],np.r_[m,m[s]],np.r_[w,w[s]]; tw=np.r_[np.zeros(n0,bool),np.ones(len(s),bool)]; N2,h2=normal2(R,r2,m2,w2,tw); s3=np.r_[sig,A[s]*20.*4]   # prior: 80 deg/day in frequency
    n2=len(r2); u2,L2,g2=solve(N2,h2,s3); s22=(R.c2-g2)/R.np; Li=np.linalg.inv(L2); C2=(Li.T@Li)*max(s22,1); a,b=u2[s],u2[n2+s]; ap,bp=u2[n0:n2],u2[n2+n0:]; AA=a*a+b*b; dw=(-b*ap+a*bp)/AA; gr=(a*ap+b*bp)/AA; ia,ib=np.arange(n0,n2),n2+np.arange(n0,n2); vdw=(b*b*C2[ia,ia]+a*a*C2[ib,ib]-2*a*b*C2[ia,ib])/AA**2; vgr=(a*a*C2[ia,ia]+b*b*C2[ib,ib]+2*a*b*C2[ia,ib])/AA**2
    print('with frequency freedom chi2/dof %.4f'%s22,'%.0f s'%(time.time()-t)); A2=np.hypot(a,b); e2=np.sqrt((np.diag(C2)[s]+np.diag(C2)[n2+s])/2)
    out=dict(idx=s,r=r[s],m=m[s],k=k[s],w=w[s],dw=dw,edw=np.sqrt(vdw),gr=np.degrees(1)*0+gr,egr=np.sqrt(vgr),A=A2,eA=e2,ph=np.degrees(np.arctan2(b,a)),a=a,b=b); pickle.dump(out,open(W+'freq_v%d.pkl'%v,'wb'))
    for x in range(len(s)): i=s[x]; print('%8s m=%2d k=%+d  w %8.1f  dw %+7.1f +- %5.1f  Omega %8.3f +- %6.3f (grid %8.3f)  growth %+5.2f +- %4.2f /day  A %6.2f%% +- %.2f  SN %.0f'%(RN[r[i]],m[i],k[i],w[i],dw[x],out['edw'][x],(w[i]+dw[x])/max(m[i],1),out['edw'][x]/max(m[i],1),w[i]/max(m[i],1),np.radians(1)*0+gr[x]*np.pi/180,out['egr'][x]*np.pi/180,100*A2[x]/I0[r[i]],100*e2[x]/I0[r[i]],A2[x]/e2[x]))
