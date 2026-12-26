"""joint fit of all waves to m=300 in alpha, beta, eta, gamma, delta, epsilon with single-difference time resolution"""
import sys; sys.path.insert(0,'work/wC'); from wf import *
from scipy.linalg import cholesky,solve_triangular,cho_solve
RR=['alpha','beta','eta','gamma','delta','epsilon']; RI=[RN.index(x) for x in RR]; MM=300; KB=2*MM+1
def load90(v): return [dict(np.load(W+'r90_%02d.npz'%j)) for j in (range(1,11) if v==1 else range(11,17))]
def ic(i,m): m=np.asarray(m); k=np.asarray(i)*KB; return k+m,np.where(m>0,k+MM+m,-1)
def rot9(tg,w): ph=np.radians(np.multiply.outer(tg.astype('f8'),w)); C=np.cos(ph); S=np.sin(ph); return (C-C.mean(0)).astype('f4'),(S-S.mean(0)).astype('f4')
def build(D,i,m,w):
    n=len(i); c,sn=ic(i,m); N=np.zeros((2*n,2*n),'f4'); h=np.zeros(2*n); z=sn<0; sn=np.where(z,0,sn)
    for d in D:
        G=d['G']; C,S=rot9(d['tg'],w); Sx=S.copy(); Cx=C.copy(); Sx[:,z]=0; Cx[:,z]=0   # m=0 has no sine term
        gcc=G[np.ix_(c,c)]; N[:n,:n]+=gcc*(C.T@C); N[:n,n:]-=gcc*(C.T@S); N[n:,n:]+=gcc*(S.T@S); del gcc
        gcs=G[np.ix_(c,sn)]; t=gcs*(C.T@Sx); N[:n,:n]+=t; N[:n,:n]+=t.T; N[:n,n:]+=gcs*(C.T@Cx); N[:n,n:]-=(gcs*(S.T@Sx)).T; t=gcs*(S.T@Cx); N[n:,n:]-=t; N[n:,n:]-=t.T; del gcs,t
        gss=G[np.ix_(sn,sn)]; N[:n,:n]+=gss*(Sx.T@Sx); N[:n,n:]+=gss*(Sx.T@Cx); N[n:,n:]+=gss*(Cx.T@Cx); del gss
        bc,bs=d['b'][:,c].astype('f8'),d['b'][:,sn].astype('f8'); h[:n]+=(C*bc+Sx*bs).sum(0); h[n:]+=(-S*bc+Cx*bs).sum(0)
    return N,h
if __name__=='__main__':
    v=int(sys.argv[1]); t=time.time(); D=load90(v); low=pickle.load(open(W+'fine_v1.pkl','rb')); I0=low['I0']; A0=np.hypot(low['u'][:len(low['r'])],low['u'][len(low['r']):]); i=[];m=[];k=[];sg=[]
    for q,nme in enumerate(RR):
        for kk in ((-1,0,1) if nme not in('gamma','epsilon','delta') else (-2,-1,0,1,2)):
            s=(low['r']==RI[q])&(low['k']==kk); ml=low['m'][s]; al=A0[s]; g=np.zeros(MM+1)
            for mm in range(MM+1):
                x=al[np.abs(ml-min(mm,ml.max()-4))<=4]; g[mm]=np.sqrt(np.mean(np.sort(x)[:max(1,int(.8*len(x)))]**2)/2+(3e-4*I0[RI[q]])**2)*(1 if mm<=ml.max() else (ml.max()/mm)**.5)
                if mm in ml and al[ml==mm][0]>4*g[mm]: g[mm]=al[ml==mm][0]
            top=MM if abs(kk)<2 else 100
            for mm in range(0,top+1):
                if mm+kk>0: i.append(q);m.append(mm);k.append(kk);sg.append(1.5*g[mm])
    i,m,k,sg=map(np.array,(i,m,k,sg)); ri=np.array(RI)[i]; w=m*ND[ri]+k*KP[ri]; n=len(i); N,h=build(D,i,m,w); c2=sum(float(d['c2']) for d in D); dof=sum(90*int(d['npix']) for d in D); print('visit',v,'waves',n,'normal %.0f s'%(time.time()-t),'chi2/dof start %.4f'%(c2/dof),flush=True); del D
    N[n:,:n]=N[:n,n:].T; P=np.tile(1/sg**2,2); 
    for x in range(2*n):
        if N[x,x]==0: N[x,x]=1
    N[np.diag_indices(2*n)]+=P.astype('f4'); L=cholesky(N,lower=True,overwrite_a=True,check_finite=False); u=cho_solve((L,True),h,check_finite=False); g=float(u@h)-0*float((u*u*P).sum()); s2=(c2-float(u@h)-float((u*u*P).sum()))/dof; print('solved %.0f s'%(time.time()-t),'chi2/dof %.4f'%s2,flush=True)
    Li=solve_triangular(L,np.eye(2*n,dtype='f4'),lower=True,overwrite_b=True,check_finite=False); cov=np.einsum('ij,ij->j',Li,Li)*max(s2,1); e=np.sqrt((cov[:n]+cov[n:])/2); np.savez(W+'hi_v%d.npz'%v,i=i,m=m,k=k,w=w,A=u[:n],B=u[n:],e=e,sg=sg,I0=I0,s2=s2); print('errors %.0f s'%(time.time()-t))
