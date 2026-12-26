"""TEST OF THE OUTLIER CUT. The data cubes of  8% of the scene from the time mean to ZERO; where the gamma ring pattern is strongest this removes real ring light (dark or bright extremes) and leaves false sources of up to 240 DN per pixel.
Here every removed value is replaced by the prediction of the ring model itself (EM iteration to convergence = correct treatment as missing data); variant 'cr' also treats all values more than 5 sigma from the model as missing (cosmic rays).
usage: refill.py visit ; writes gram_R_v*.npz (removed only), gram_C_v*.npz (removed + >5 sigma) in the layout of gram_P, and ctrl_{R,C}_v*.npz for the control longitudes"""
import sys; sys.path.insert(0,'work/wF'); from flib import *; from setP import sources,EPS,ELD
v=int(sys.argv[1]); js=JS[v]; t0=time.time(); Lc=np.load('/dev/shm/F_Lc_v%d.npy'%v); y0=np.load('/dev/shm/F_y_v%d.npy'%v).astype('f8'); u0=solve_triangular(Lc.T,y0.astype('f4'),lower=False,check_finite=False).astype('f8'); K=int(OFF[-1]); n=NM
Mc=sparse.csr_matrix((np.ones(n),(CI,np.arange(n))),shape=(K,n)); Ms=sparse.csr_matrix((np.where(MZ,0.,1.),(SI,np.arange(n))),shape=(K,n)); LS=np.concatenate([[LAM0[v]],np.arange(0,360,3.)]); st=[]
def coef(e_C,e_S,u): A,B=u[:n],u[n:2*n]; return (Mc@(e_C*A-e_S*B).T+Ms@(e_S*A+e_C*B).T).T.astype('f4')   # 90 x K
for j in js:
    t=time.time(); e=Exp(j); Z=e.d['Z']; w=e.w; X=coef(e.C,e.S,u0); B=e.BW/np.maximum(w,1e-12)[:,None]; sp=[x.tocsr() for x in specimgs(j,v,e.Gm,e.EP,e.zi,e.npix)]; spn=np.stack([(lambda q:q-q.mean(0))(x@e.QW) for x in sp]); M=X@B.T
    for q,x in enumerate(sp): a=np.asarray(x.todense()); M+=u0[2*n+q]*(a-a.mean(0))
    nu=(e.bn-X@e.Gn-np.einsum('q,qtk->tk',u0[2*n:],spn))@e.Ni; M+=(nu@e.Q.T).astype('f4'); R=Z-M; ok=w>0; rem=(Z==0)&ok[None]; s=R*np.sqrt(w)[None]; c2=float((s[:,ok]**2).sum()/(89*ok.sum())); cr=(np.abs(s)>5)&ok[None]&~rem; c4=(np.abs(s)>4)&ok[None]&~rem; c35=(np.abs(s)>3.5)&ok[None]&~rem; Pb=np.flatnonzero((rem|c35).any(0)); f=np.load(WD+'res%02d.npy'%j).astype('f4'); print('exp',j,'chi2/dof %.4f, difference to the stored residuals rms %.2f DN'%(c2,float(np.std((f-R)[:,ok]))),'| removed values %d (their ring model: %d below -100 DN, %d above +100 DN), >5 sigma %d (%d positive), pixels %d'%(rem.sum(),(M[rem]<-100).sum(),(M[rem]>100).sum(),cr.sum(),(s[cr]>0).sum(),len(Pb)),end=' ',flush=True)
    src=sources(v); im=[e.img(*e.path(A0+da,LAM0[v]+dl,RATE0+dr)) for _,da,dl,dr in src]
    for nme,i in ELD: a=np.array([A0,np.radians(LAM0[v]),0,0,0,0.]); b=a.copy(); a[i]+=EPS; b[i]-=EPS; im.append((e.img(*e.path(0,0,el=a))-e.img(*e.path(0,0,el=b)))*0.5)
    im+=[e.img(*e.path(47390.,l)) for l in LS]; nn=np.stack([(lambda q:q-q.mean(0))(x@e.QW) for x in im])@e.Ni
    st.append(dict(Bb=B[Pb],wb=w[Pb],Zb=Z[:,Pb].copy(),Qb=e.Q[Pb],Gn=e.Gn,Ni=e.Ni,bn=e.bn,C=e.C,S=e.S,rem=rem[:,Pb],cr=cr[:,Pb],c4=c4[:,Pb],c35=c35[:,Pb],Pb=Pb,spb=[x[:,Pb].toarray() for x in sp],spm=[np.asarray(x.mean(0)).ravel()[Pb] for x in sp],spn=spn,imb=[x[:,Pb].tocsr() for x in im],nn=nn)); print('%.0f s'%(time.time()-t),flush=True); del e,B,M,R,s,im,f
P=[np.load(FD+'P_%02d.npz'%j) for j in js]; Sd=[np.load(FD+'S_%02d.npz'%j) for j in js]; YP=[solve_triangular(Lc,np.concatenate([p['QG'],p['GX']],1).T.astype('f4'),lower=True,check_finite=False) for p in P]; YS=[solve_triangular(Lc,np.concatenate([p['QG'],p['GX']],1).T.astype('f4'),lower=True,check_finite=False) for p in Sd]; g0=np.load(FD+'gram_P_v%d_1.npz'%v); nP=128
GG=np.array([np.diag(p['GG']) for p in Sd]); GD0=np.array([p['GD'] for p in Sd]); MS=-np.array([[(a*b).sum(0) for b in YS] for a in YS]).astype('f8'); MS[np.arange(len(js)),np.arange(len(js))]+=GG
i0=int(np.argmin(abs(np.array([q[2] for q in sources(v)][:33])))); De=g0['GG'].sum(0)-g0['G'].sum((0,1)); print('setup %.0f s'%(time.time()-t0)); far=np.abs((LS-LAM0[v]+180)%360-180)>8
def report(tag,GDp,GDs,y):
    yY=np.array([a.T@y.astype('f4') for a in YP]).astype('f8'); num=(GDp-yY).sum(0); sn=num/np.sqrt(np.diag(De)); b=GDs-np.array([a.T@y.astype('f4') for a in YS]); D=MS.sum((0,1)); c=b.sum(0)/np.sqrt(D); m=g0['G'][:,:,i0,i0]*-1+np.diag(g0['GG'][:,i0,i0]); bb=(GDp-yY)[:,i0]; Ci=np.linalg.inv(m); fe=Ci@bb; o=np.ones(len(js)); fc=(o@bb)/(o@m@o)
    print('%-22s lead %.2f sigma, flux %.1f+-%.1f | flux per exposure %s, chi2 %.1f/%d | controls mean %.2f rms %.2f max %.2f at %g min %.2f at %g'%(tag,sn[i0],num[i0]/De[i0,i0],De[i0,i0]**-.5,' '.join('%.1f'%q for q in fe),(fe-fc)@m@(fe-fc),len(js)-1,c[far].mean(),c[far].std(),c[far].max(),LS[far][c[far].argmax()],c[far].min(),LS[far][c[far].argmin()]),flush=True); return yY,b
report('as before',g0['GD'],GD0,y0)
for tag,key in (('R',('rem',)),('C',('rem','cr')),('D',('rem','c4')),('E',('rem','c35'))):
    u=u0.copy(); y=y0.copy()
    for it in range(5):
        dh=np.zeros(len(y0)); dP=[];dS=[]; tot=0
        for d in st:
            X=coef(d['C'],d['S'],u); M=X@d['Bb'].T
            for q in range(6): M=M+u[2*n+q]*(d['spb'][q]-d['spm'][q])
            bad=np.zeros_like(d['rem']); 
            for k in key: bad|=d[k]
            dq=d.get('dZ_'+tag,np.zeros_like(d['Zb'])); bnn=d['bn']+(dq*d['wb'])@d['Qb']; nu=(bnn-X@d['Gn']-np.einsum('q,qtk->tk',u[2*n:],d['spn']))@d['Ni']; M=M+nu@d['Qb'].T; g=~bad; sp_=np.where(g,d['Zb']-M,0).sum(0)/np.maximum(g.sum(0),1); Zf=np.where(bad,M+sp_,d['Zb']); Zf=Zf-Zf.mean(0); dZ=(Zf-d['Zb']); d['dZ_'+tag]=dZ; W=dZ*d['wb']; bq=W@d['Qb']; b=W@d['Bb']-bq@d['Ni']@d['Gn'].T; bc=b[:,CI]; bs=np.where(MZ,0,b[:,SI]); dh[:n]+=(d['C']*bc+d['S']*bs).sum(0); dh[n:2*n]+=(-d['S']*bc+d['C']*bs).sum(0)
            for q in range(6): dh[2*n+q]+=float((d['spb'][q]*W).sum()-(d['spn'][q]@d['Ni']*bq).sum())
            gd=np.array([float(x.multiply(W).sum()) for x in d['imb']])-np.einsum('itk,tk->i',d['nn'],bq); dP.append(gd[:nP]); dS.append(gd[nP:]); tot+=float((np.abs(dZ)>1).sum())
        y1=y0+solve_triangular(Lc,dh.astype('f4'),lower=True,check_finite=False); u1=solve_triangular(Lc.T,y1.astype('f4'),lower=False,check_finite=False).astype('f8'); ch=np.abs(u1-u).max(); u,y=u1,y1; GDp=g0['GD']+np.array(dP); GDs=GD0+np.array(dS)
        if it==4: yY,b=report('%s iteration %d'%({'R':'removed refilled','C':'+ >5 sigma','D':'+ >4 sigma','E':'+ >3.5 sigma'}[tag],it+1),GDp,GDs,y)
    [np.savez(FD+'clean_%s_%02d.npz'%(tag,j),Pb=d['Pb'],dZ=d['dZ_'+tag].astype('f4')) for j,d in zip(js,st)]
    np.savez(FD+'gram_%s_v%d_1.npz'%(tag,v),G=g0['G'],GG=g0['GG'],GD=GDp,yY=yY); np.savez(FD+'ctrl_%s_v%d.npz'%(tag,v),LS=LS,M=MS,b=b); print('final change %.4f, iterations %d'%(ch,it+1),'%.0f s'%(time.time()-t0),flush=True)
