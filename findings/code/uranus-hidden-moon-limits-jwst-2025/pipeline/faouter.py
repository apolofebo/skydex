"""outer search on the real stacks with impossible motions: retrograde linking and shuffled exposure order; largest peaks in the area away from the glare"""
import sys,os,json,time,numpy as np
sys.path.insert(0,os.path.expanduser('work/wA/code')); import outer4,outer5,iso; from outer5 import *
RO=os.path.expanduser('work/out/'); RH=os.path.expanduser('work/data/'); W=os.path.expanduser('work/wA/')
def tracks(js,te,t,a,l,F0,perm,sgn):
    n=2048; nn=meanmotion(a); PX=[];PY=[]
    for g,j in enumerate(js):
        q,m,o2,cam,T,co=setup('sw',j,F0); th=l+sgn*nn*(o2.emit(t[perm[g]])-te)*86400; rr=np.empty((3,n*n)); c,s=(a*np.cos(th)).ravel(),(a*np.sin(th)).ravel()
        for i in range(3): rr[i]=c*E1[i]+s*E2[i]
        xi,eta=o2.proj(rr); x,y=cam.sky2pix(xi,eta,*q['cen'][j]); PX.append(x.reshape(n,n).astype('f4')); PY.append(y.reshape(n,n).astype('f4'))
    return np.array(PX),np.array(PY)
if __name__=='__main__':
    v=int(sys.argv[1]); js=list(range(1,11)) if v==1 else list(range(11,17)); t0=time.time(); outer4.H=RH; F0=fits('sw'); N,D,PX,PY,t,a,l,o,te=outer4.base(js); E=len(js); n=2048; z=np.load(RO+'outer5_v%d.npz'%v); cm=z['cm']; iso.O=RO; M,b=iso.clean_mask(v); area=M&(a>125000)
    for g in range(E):
        q=N[g]/np.sqrt(np.maximum(D[g],1e-9)); ok=D[g]>0.3*np.median(D[g]); s=1.4826*np.median(np.abs(q[ok])); N[g]/=s*s; D[g]/=s*s; N[g][~ok]=0; D[g][~ok]=0
    dmin=0.35*np.median(D.sum(0)); rng=np.random.default_rng(5); out=[]; tau=np.zeros(E,'f4'); perms=[(list(range(E)),1),(list(range(E)),-1)]+[(list(rng.permutation(E)),1) for _ in range(int(sys.argv[2]))]
    for perm,sg in perms:
        px,py=(PX,PY) if (perm==list(range(E)) and sg==1) else tracks(js,te,t,a,l,F0,perm,sg); best=np.full((n,n),-9.,'f4'); fl=np.zeros((n,n),'f4'); bi=np.zeros((n,n),'i4'); link(N,D,px,py,tau,0.,0.,best,fl,bi,0,0,dmin); ok=(best>-8)&area; sc=1.4826*np.median(np.abs(best[(best>-8)&(a>125000)])); sf=np.abs(fl/np.where(np.abs(best)>1e-3,best,1e-3))*sc; ex=0.05*np.maximum(cm-0.25,0); Z=np.where(best>-8,fl/np.sqrt(sf**2+ex**2),0); r=dict(perm=[int(p) for p in perm],sg=sg,cells=int(ok.sum()/7))
        for nm,s in (('pos',1),('neg',-1)):
            Q=np.where(ok,s*Z,-9); m=(Q==maximum_filter(Q,9))&(Q>3.3); y,x=np.nonzero(m); p=np.sort(Q[m])[::-1]; r[nm]=[round(float(u),3) for u in p[:500]]
        out.append(r); print(v,perm,sg,'top pos',r['pos'][:4],'neg',r['neg'][:4],'n>4: %d %d'%(sum(u>4 for u in r['pos']),sum(u>4 for u in r['neg'])),'%.0f s'%(time.time()-t0),flush=True)
    json.dump(out,open(W+'out/faouter_v%d.json'%v,'w'))
