"""static ring structure (free harmonics, one set per filter) marginalised; wave-space normal matrices per set, same mode list and epoch rules as wI/projg.py"""
import sys,pickle,time; import os; os.environ['MF']='120'; sys.path.insert(0,'work/wD'); sys.path.insert(0,'work/xW'); from cfg import *
from scipy.linalg import cho_factor,cho_solve
X='work/xW/'; HM=60; NK=2*HM+1; Lm,SG=modes(); n=len(Lm); r_=np.array([q[0] for q in Lm]); m_=np.array([q[1] for q in Lm]); w_=np.array([q[2] for q in Lm],float)
EPO={'23':2460192.45,'24':2460346.7,'23f':2459981.75}; KAP={'F140M':.039,'F182M':.0222,'F210M':.0156}; I0F=np.array([48,90,95,370,300,205,400,400,15,5000.])
USE=np.flatnonzero(m_<=np.array([40,40,40,40,40,60,60,60,60,60])[r_])
def gl(ids): return [dict(np.load(X+'g/g%02d.npz'%i)) for i in ids]
def spr(kap,sc=1.):
    p=np.zeros(10*NK)
    for r in range(10):
        m=np.arange(HM+1); f=.06*np.minimum(1,6/np.maximum(m,1)); f=np.where(m<=3,.3,f)
        if r==9: f=np.where(m<=3,1.,np.where(m<=6,.15,.03*np.minimum(1,12/np.maximum(m,1))))
        if r==8: f=f*5
        s=f*I0F[r]*kap*sc; s[0]=3*I0F[r]*kap+3; p[r*NK:r*NK+HM+1]=1/s**2; p[r*NK+HM+1:(r+1)*NK]=1/s[1:]**2
    return p
def build(ids,ep,sc=1.,Lw=None,stat=True):
    g=gl(ids); u=USE; rr,mm,ww=(r_[u],m_[u],w_[u]) if Lw is None else Lw; nu=len(rr); c=rr*NK+mm; s=np.where(mm>0,rr*NK+HM+mm,0); z=mm==0; N=np.zeros((2*nu,2*nu)); h=np.zeros(2*nu); c2=dof=0; F=sorted({str(q['filt'])+str(q['det']) for q in g}); T={f:[np.diag(spr(KAP[f[:5]],sc)),np.zeros(10*NK),np.zeros((2*nu,10*NK))] for f in F}
    for q in g:
        f=str(q['filt'])+str(q['det']); k=KAP[f[:5]]; e=1/float(q['sc'])**2; G=q['G']*np.float32(e); b=q['b']*e; ph=np.radians(ww*(q['te']-ep)); si=np.sinc(ww*q['T']/360); C=(np.cos(ph)*si).astype('f4'); S=(np.sin(ph)*si).astype('f4'); c2+=float(q['c2'])*e; dof+=int(q['npix'])
        Gc=G[c]*C[:,None]+np.where(z[:,None],0,G[s])*S[:,None]; Gs=-G[c]*S[:,None]+np.where(z[:,None],0,G[s])*C[:,None]; M=np.concatenate([Gc,Gs]).astype('f4')   # wave design against raw harmonics
        Mc=M[:,c]; Ms=np.where(z[None],0,M[:,s]); N[:,:nu]+=k*k*(Mc*C+Ms*S); N[:,nu:]+=k*k*(-Mc*S+Ms*C); bc=b[c]; bs=np.where(z,0,b[s]); h+=k*np.r_[bc*C+bs*S,-bc*S+bs*C]; T[f][0]+=G; T[f][1]+=b; T[f][2]+=k*M
    st={}
    if stat:
        for f,(A,bb,D) in T.items(): L=cho_factor(A); V=cho_solve(L,D.T); N-=D@V; h-=V.T@bb; c2-=float(bb@cho_solve(L,bb)); st[f]=(L,bb,D)
    return dict(use=u,N=(N+N.T)/2,h=h,c2=c2,dof=dof,rr=rr,mm=mm,ww=ww,st=st)
def solve(A,scale=1.,sg=None):
    nu=len(A['rr']); sg=SG[A['use']]*scale if sg is None else sg; M=A['N'].copy(); M[np.diag_indices(2*nu)]+=np.tile(1/sg**2,2)+1e-9; L=cho_factor(M); u=cho_solve(L,A['h']); cov=np.diag(cho_solve(L,np.eye(2*nu))); s2=(A['c2']-u@A['h'])/A['dof']; return u[:nu],u[nu:],np.sqrt((cov[:nu]+cov[nu:])/2*max(s2,1)),s2
def dump(A,name):
    nu=len(A['rr']); N=A['N'].astype('f4'); np.savez(X+'sum_%s.npz'%name,use=A['use'],Ncc=N[:nu,:nu],Ncs=N[:nu,nu:],Nss=N[nu:,nu:],hc=A['h'][:nu],hs=A['h'][nu:],QS=np.zeros((6,2*nu),'f4'),SS=np.zeros((6,6)),SD=np.zeros(6),QG=np.zeros((1,2*nu),'f4'),GG=np.zeros(1),GD=np.zeros(1),GX=np.zeros((1,6)),c2=A['c2'],dof=A['dof'])
SETS={'f23':(list(range(4,24)),'23'),'f24':(list(range(24,48)),'24'),'f24v1':(list(range(24,32)),'24'),'f24v2':(list(range(32,40)),'24'),'f24v3':(list(range(40,48)),'24'),'f23f140':([4,5,6,7,8,14,15,16,17,18],'23'),'f23f210':([9,10,11,12,13,19,20,21,22,23],'23'),'f24f182':([28,29,30,31,36,37,38,39,44,45,46,47],'24'),'f24f210':([24,25,26,27,32,33,34,35,40,41,42,43],'24'),'f23feb':([0,1,2,3],'23f')}
if __name__=='__main__':
    for t in sys.argv[1:]:
        t0=time.time(); ids,e=SETS[t]; A=build(ids,EPO[e]); a,b,er,s2=solve(A); dump(A,t+'_a'); np.savez(X+'amp_%s.npz'%t,r=A['rr'],m=A['mm'],w=A['ww'],a=a,b=b,e=er,sg=SG[A['use']],s2=s2,use=A['use']); print(t,'modes',len(A['rr']),'chi2/dof static only %.3f after waves %.3f'%(A['c2']/A['dof'],s2),'drop %.0f'%(A['c2']-s2*A['dof']),'>5 sigma',(np.hypot(a,b)/er>5).sum(),'%.0f s'%(time.time()-t0),flush=True)
