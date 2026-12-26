"""half-data test and fake waves: are the errors honest?"""
import sys; sys.path.insert(0,'work/wC'); from refine import *
f=pickle.load(open(W+'fine_v1.pkl','rb')); r,m,k,w,sig=[f[x] for x in ('r','m','k','w','sig')]; n=len(r); U={}
for nme,js in (('odd',[1,3,5,7,9]),('even',[2,4,6,8,10])):
    R=Red(js); N,h=normal2(R,r,m,w,np.zeros(n,bool)); u,L,g=solve(N,h,sig); s2=(R.c2-g)/R.np; Li=np.linalg.inv(L); cov=np.einsum('ij,ij->j',Li,Li)*max(s2,1); U[nme]=(u,np.sqrt(cov)); print(nme,'chi2/dof %.3f'%s2)
(u1,e1),(u2,e2)=U['odd'],U['even']; z1=u1[:n]+1j*u1[n:]; z2=u2[:n]+1j*u2[n:]; er=np.sqrt((e1[:n]**2+e2[:n]**2+e1[n:]**2+e2[n:]**2)/2)
for i,nme in enumerate(RN):
    for kk in (-1,0,1):
        s=(r==i)&(k==kk)&(m>=4)&(m<=40)
        if not s.any(): continue
        d=np.abs(z1[s]-z2[s])/er[s]; big=(np.abs(z1[s]+z2[s])/2/er[s])>8; c=np.real(np.vdot(z1[s],z2[s]))/np.sqrt(np.vdot(z1[s],z1[s]).real*np.vdot(z2[s],z2[s]).real); print('%8s k=%+d m 4-40: correlation of the two halves %.3f; difference/error rms %.2f (expected 1.41)'%(nme,kk,c,np.sqrt(np.mean(d**2))),'strong waves %d: median amplitude difference %.1f%%'%(big.sum(),100*np.median(np.abs(np.abs(z1[s][big])-np.abs(z2[s][big]))/np.abs(z1[s][big]+z2[s][big])*2) if big.any() else 0))
# fake waves on the residuals: 60 random ones, one at a time
R=Red(list(range(1,11))); b=resid(R,r,m,w,f['u']); rng=np.random.default_rng(5); P=[]
for t in range(80):
    i=int(rng.choice([0,1,3,4,5,6,7,9])); mm=int(rng.integers(5,60)); w0=mm*ND[i]+rng.uniform(-1500,1500); c,sn=R.ic(i,mm); amp=None
    for G,bj,tg in [(R.G[0],R.b[0],R.tg[0])]: pass
    NN=sum(float((G[c,c]*(rot(tg,np.array([w0]))[0]**2).sum()+G[sn,sn]*(rot(tg,np.array([w0]))[1]**2).sum())) for G,tg in zip(R.G,R.tg)); amp=15/np.sqrt(NN); ph=rng.uniform(0,2*np.pi); A,B=amp*np.cos(ph),amp*np.sin(ph); fake=resid(R,np.array([i]),np.array([mm]),np.array([w0]),np.array([A,B]),b=[0*x for x in b]); bb=[x-y for x,y in zip(b,fake)]
    ws=w0+np.arange(-700,701,5.); g,a1,b1=scan1(R,bb,i,mm,ws); j=np.argmax(g); a0=scan1(R,bb,i,mm,np.array([w0])); P.append((ws[j]-w0,np.hypot(a0[1][0]-A,a0[2][0]-B)/amp*15/np.sqrt(2),np.hypot(a1[j],b1[j])/amp))
P=np.array(P); T=.267; print('fake waves at S/N 15: speed error rms %.0f deg/day in m x speed (theory %.0f), amplitude/phase pull rms %.2f, recovered/true amplitude %.3f +- %.3f'%(1.4826*np.median(np.abs(P[:,0])),np.sqrt(6)/(np.pi*T*15)*360/np.sqrt(1)/np.sqrt(1)*0.5*np.sqrt(4),np.sqrt(np.median(P[:,1]**2)/.693*.5*2),np.median(P[:,2]),P[:,2].std()/np.sqrt(len(P))))
