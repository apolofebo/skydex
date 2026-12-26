"""per exposure normal matrix of all ring harmonics (m<=HM) after removing background, centre shifts and moons"""
import sys; sys.path.insert(0,'work/xW'); from st import *
PAR=dict(pickle.load(open(X+'par_a.pkl','rb')))|dict(pickle.load(open(X+'par_b.pkl','rb')))
def one(i,f=.012):
    t=time.time(); s=S1(i,PAR[i]); lam=None; B0=s.B(HM); d=s.I[s.z]; S=np.abs(median_filter(s.I,3)[s.z]); k0=B0.shape[1]; Q=s.nuis(4,3); M=10; ix=np.concatenate([[r*(2*HM+1)]+[r*(2*HM+1)+m for m in range(1,M+1)]+[r*(2*HM+1)+HM+m for m in range(1,M+1)] for r in range(10)])
    w=1/(s.er[s.z]**2+(f*S)**2+.03**2); A=np.concatenate([B0,Q,s.moons()],1); pr=np.zeros(A.shape[1]); I0=np.array([2,3,3,12,10,7,14,14,.5,180.])*{'F140M':1,'F182M':.55,'F210M':.4}[s.m['FILTER']]
    for r in range(10):
        for m in range(1,HM+1): v=(I0[r]*(.3 if (r==9 and m<4) else .08)*min(1,5/m))**-2; pr[r*(2*HM+1)+m]=v; pr[r*(2*HM+1)+HM+m]=v
    pr[-4:]=1/20.**2; wr=w.copy()
    for q in range(5): AW=A*wr[:,None].astype('f4'); Mn=(AW.T@A).astype('f8'); Mn[np.diag_indices(len(Mn))]+=pr+1e-7*np.diag(Mn); c=np.linalg.solve(Mn,(AW.T@d)); r=d-A@c; e=np.abs(r)*np.sqrt(w); sc=1.4826*np.median(e); wr=w*(e<4.5*sc)
    p=s.G.par; J=np.stack([(s.B(HM,rot_(p,STEP*(np.arange(4)==q)))-s.B(HM,rot_(p,-STEP*(np.arange(4)==q))))@c[:k0]/2 for q in range(4)],1)   # shift, rotation, scale
    Qa=np.concatenate([Q,s.moons(),J],1); pq=np.zeros(Qa.shape[1]); pq[-8:-4]=1/20.**2; pq[-4:]=[1/.5**2,1/.5**2,1/1.**2,1/1.**2]; AW=B0*wr[:,None].astype('f4'); G=(AW.T@B0).astype('f8'); Gn=AW.T@Qa; Nn=(Qa*wr[:,None]).T@Qa+np.diag(pq); Nn[np.diag_indices(len(Nn))]*=1+1e-9; Ni=np.linalg.inv(Nn); b=AW.T@d; bn=(Qa*wr[:,None]).T@d; G-=Gn@Ni@Gn.T; b-=Gn@Ni@bn; c2=(wr*d*d).sum()-bn@Ni@bn
    np.savez(X+'g/g%02d.npz'%i,G=G.astype('f4'),b=b,c2=c2,npix=(wr>0).sum(),te=s.te.mean(),T=s.T,c=c[:k0],I0=c[np.arange(10)*(2*HM+1)],sc=sc,filt=s.m['FILTER'],det=s.m['DETECTOR'],moon=c[-4:],date=s.m['DATE-BEG']); print(i,s.m['FILTER'],'npix',len(d),'rejected %.4f'%np.mean(wr==0),'robust chi %.3f'%sc,'chi2 %.3f'%((wr*r*r).sum()/((wr>0).sum()-600)),'by S bins',[round(float(1.4826*np.median(e[(S>a)&(S<=b_)])),2) for a,b_ in zip(np.percentile(S,[0,30,60,80,95]),np.percentile(S,[30,60,80,95,100]))],'%.0f s'%(time.time()-t),flush=True)
if __name__=='__main__':
    os.makedirs(X+'g',exist_ok=True)
    for i in [int(a) for a in sys.argv[1:]]: one(i)
