"""second LW ring pass: Cordelia on its true orbit and brightness, optional fake moons, wave family with co-moving terms limited to low m for the smooth rings, then the moon search between 40,000 and 60,000 km"""
import sys; sys.path.insert(0,'work/wB/code'); from lwsearch import *; import family as FA; from wv import RedP,RN as RNN,light,solve,ND
CORD={1:(49752.,np.radians(352.20),65.0),2:(49752.,np.radians(291.10),74.0)}
for v_ in (1,2):
    F0[v_]['orb']['Cordelia']=np.array([CORD[v_][0],CORD[v_][1],0,0,0,0]); PS['FL'][v_]['Cordelia']=CORD[v_][2]; PS['FL'][v_]['Ophelia']={1:102.4,2:115.9}[v_]; PS['FL'][v_]['U28']={1:4.41,2:5.33}[v_]
def fakes(v,seed=1):
    """(a, lon0, F) lists at random longitudes (even spacing would imitate a wave); brightness in LW peak DN per group"""
    rng=np.random.default_rng(seed+10*v); L=[]
    for a,F,n in ((44825.,3.5,5),(45738.,2.0,5),(43600.,3.0,5),(41200.,3.0,4),(46900.,4.0,4),(49000.,5.0,4),(54800.,2.5,5)):
        got=[]
        while len(got)<n:
            x=rng.uniform(0,360)
            if all(abs((x-y+180)%360-180)>14 for y in got): got.append(x)
        L+=[(a,x,F) for x in got]
    return L
def fakeimg(j,G,EP,L):
    m,o,T,co,cam,cen=G; M=np.zeros((90,NN,NN),'f4'); te=(o.emit(T.ravel())-F0[visit(j)]['epoch'])*86400; h=12
    for a,l0,F in L:
        n=meanmotion(a); x,y=cam.sky2pix(*o.proj((lambda th:a*(np.multiply.outer(E1,np.cos(th))+np.multiply.outer(E2,np.sin(th))))(np.radians(l0)+n*te)),*cen); x=x-co[...,0].ravel(); y=y-co[...,1].ravel()
        for k in range(90): ix,iy=int(round(x[k])),int(round(y[k])); M[k][iy-h-C0Y:iy+h+1-C0Y,ix-h-C0X:ix+h+1-C0X]+=F*stamp(EP,x[k]-ix,y[k]-iy,h)
    return M
def reduce(j,out,L=None):
    G=setlw(j); v=visit(j); EP,fl=PS['EP'][v],PS['FL'][v]; D=loadlw(j).reshape(-1,NN,NN); 
    if L: D+=fakeimg(j,G,EP,L)
    if os.path.exists(W+'data/star/%02d.npy'%j): D-=np.load(W+'data/star/%02d.npy'%j).astype('f4')
    r,S,pred,M=clean(j,G,EP,fl,D); f=fitflux(j,r,pred,G,EP,fl); f={a:(f[a] if a in BRM else fl[a]) for a in SMO}; D-=moons(j,G,EP,f); S=med0(D); q=D.reshape(10,9,NN,NN)
    for k in range(9): m=med0(np.ascontiguousarray(q[:,k])); q[:,k]-=m[None]-S[None]
    r=q-S[None,None]; bad=~(np.abs(r)<6*pred+0.08*np.abs(S)); r[bad]=np.nan; c=(~bad).sum(1); y=np.nansum(r,1)/np.maximum(c,1); y[c<3]=np.nan
    z0,a,l,B,jd=setup_ring(j,G,EP); z=z0&np.isfinite(S)&(S<9000); Y=y[:,z].astype('f8'); ok=np.isfinite(Y); mu=np.nanmean(Y,0); Z=np.where(ok,Y-mu,0); w=9/(pred[z].astype('f8')**2+(0.002*S[z])**2*9); w[ok.sum(0)<8]=0; B=B[z[z0]]; Q=nuis(S,a,l,z); BW=B*w[:,None]; tg=G[1].emit(G[2])-F0[v]['epoch']
    np.savez(out%j,G=(BW.T@B).astype('f4'),Gn=BW.T@Q,Nn=(Q*w[:,None]).T@Q,b=Z@BW,bn=Z@(Q*w[:,None]),c2=(Z**2*w).sum(1),static=np.load(W+'data/red/red_%02d.npz'%j)['static'],tg=tg,npix=(w>0).sum(),jd=jd)
def famfit(v,path,MM=80,mco=dict(alpha=12,beta=12,**{'4':12,'5':12,'6':12}),MMs=dict(alpha=30,beta=30,**{'4':30,'5':30,'6':30})):
    js=list(range(1,11)) if v==1 else list(range(11,17)); R=RedP(js,path); I=light(v,'lw'); keep=FA.fam
    def fam2(M_,rings,eps2=True):
        L,F=keep(M_,rings); ok=np.array([not((k==0 and q[1]>mco.get(RNN[q[0]],999)) or q[1]>MMs.get(RNN[q[0]],999)) for q,k in zip(L,F)]); return [q for q,o in zip(L,ok) if o],F[ok]
    FA.fam=fam2; L,F,u,sig,s2,N=FA.fitfam(R,I,MM,[0,1,2,3,4,5,6,7,9]); FA.fam=keep; return dict(modes=L,fam=F,u=u,sig=sig,I=I,s2=s2)
if __name__=='__main__':
    v=int(sys.argv[1]); inj=sys.argv[2]=='inj'; tag=('inj' if inj else 'real'); os.makedirs(W+'data/red_'+tag,exist_ok=True); path=W+'data/red_'+tag+'/red_%02d.npz'; js=list(range(1,11)) if v==1 else list(range(11,17)); L=fakes(v) if inj else None; t=time.time()
    for j in js: reduce(j,path,L)
    print('reduced %.0f s'%(time.time()-t),flush=True); wv=famfit(v,path); pickle.dump(wv,open(W+'data/fam2_%s_v%d.pkl'%(tag,v),'wb')); print('family fitted %.0f s'%(time.time()-t),flush=True)
    run(v,wv,'z'+tag,keep=(),inj=(lambda j,G,EP:fakeimg(j,G,EP,L)) if inj else None,AA=np.arange(40000,60000,100.),verbose=False); print('searched %.0f s'%(time.time()-t))
