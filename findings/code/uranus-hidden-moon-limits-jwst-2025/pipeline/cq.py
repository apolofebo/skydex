"""exact projections for a list of trial sources (radius, longitude at epoch, optional own angular speed) of one candidate"""
import sys; sys.path.insert(0,'work/wD'); from cfg import *
def proj_sources(j,src):
    """src: list of (a, lon deg, rate factor) -> QG, GG, GD, GX for exposure j; rate factor multiplies the orbital speed (1 = Keplerian)"""
    v=visit(j); EP=np.load(O+'epsf_sw2_v%d.npy'%v); d0=np.load(WD+'r%02d.npz'%j); d={k:d0[k] for k in ('Z','w','z','S','tg')}; z=d['z']; E=setupexp(j,nl=1440,amin=AMIN,amax=AMAX); B=fullbasis(E,z); Q=nuis(d['S'],E['a'],E['l'],z).astype('f4'); w=d['w']; BW=B*w[:,None]; QW=Q*w[:,None]; ZW=d['Z']*w[None]; Gn=BW.T@Q; Nn=(QW.T@Q).astype('f8'); Ni=np.linalg.inv(Nn+np.diag(1e-7*np.diag(Nn))); bn=d['Z']@QW; L,_=modes(); c,sn,m,om=cidx(L); C,S=phases(d['tg'],om); zi=np.full(351*351,-1); zi[np.flatnonzero(z)]=np.arange(z.sum()); zi=zi.reshape(351,351); Gm=setup('sw',j); npix=int(z.sum())
    def qv(s):
        s=s.tocsr(); bb=(s@BW); bb=bb-bb.mean(0); nn=(s@QW); nn=nn-nn.mean(0); sb=np.asarray(s.mean(0)).ravel(); ss=float((s.multiply(s)@w).sum()-len(d['tg'])*(sb*sb*w).sum()); sd=float((s.multiply(ZW)).sum()); bb=bb-(nn@Ni@Gn.T); bc=bb[:,c]; bz=np.where(m==0,0,bb[:,sn]); return np.concatenate([(C*bc+S*bz).sum(0),(-S*bc+C*bz).sum(0)]),ss-np.einsum('ij,jk,ik',nn,Ni,nn),sd-np.einsum('ij,jk,ik',nn,Ni,bn),nn
    sp=specimgs(j,v,Gm,EP,zi,npix); q6=[qv(s) for s in sp]; dw=[]
    for s in sp: a=np.asarray(s.todense()); dw.append((a-a.mean(0))*w)
    QG=np.zeros((len(src),2*len(L)),'f4'); GG=np.zeros(len(src)); GD=np.zeros(len(src)); GX=np.zeros((len(src),len(sp))); tm=float(np.median(d['tg']))
    for i,(a,l,rf) in enumerate(src):
        n0=np.degrees(meanmotion(a))*86400; el=[a,np.radians(l),0,0,0,0]
        if rf!=1.:   # own angular speed: emulate by shifting the longitude of this exposure
            el[1]+=np.radians((rf-1.)*n0*tm)
        s=srcimg(j,Gm,el,EP,zi,npix); h,ss,sd,nn=qv(s); QG[i]=h; GG[i]=ss; GD[i]=sd; sm=s.tocsr(); GX[i]=[float(sm.multiply(b_).sum())-np.einsum('ij,jk,ik',nn,Ni,x[3]) for b_,x in zip(dw,q6)]
    return QG,GG,GD,GX
_R=[(47400.,None,1+x/1155.6) for x in np.arange(-16.,16.1,2.)]
_Q=[1+x/1255.6 for x in np.arange(-12.,12.1,3.)]
CAND={'L1':(1,[(a,l,1.) for a in np.arange(44700.,45001.,75.) for l in np.arange(95.4,96.61,.3)]+[(44850.,96.0,r) for r in _Q]),'L2':(2,[(a,l,1.) for a in np.arange(44700.,45001.,75.) for l in np.arange(208.7,209.91,.3)]+[(44850.,209.3,r) for r in _Q]),'S1':(1,[(47390.,(208.8+x)%360,1.) for x in np.arange(0,359.9,.6)]),'S2':(2,[(47390.,(247.8+x)%360,1.) for x in np.arange(0,359.9,.6)]),'M1':(1,[(a,l,1.) for a in np.arange(47250.,47551.,50.) for l in np.arange(208.2,209.41,.2)]+[(47400.,208.8,r[2]) for r in _R]),'M2':(2,[(a,l,1.) for a in np.arange(47250.,47551.,50.) for l in np.arange(247.4,248.61,.2)]+[(47400.,248.0,r[2]) for r in _R]),'A2':(2,[(a,l,1.) for a in np.arange(47000.,48801.,150.) for l in np.arange(133.4,136.3,.4)]),'A1':(1,[(a,l,1.) for a in np.arange(47000.,48801.,150.) for l in np.arange(165.0,168.3,.4)]),'B1':(1,[(a,l,1.) for a in np.arange(46800.,47851.,150.) for l in np.arange(206.8,210.3,.4)]),'B2':(2,[(a,l,1.) for a in np.arange(46800.,47851.,150.) for l in np.arange(246.0,249.3,.4)])}
if __name__=='__main__':
    nme=sys.argv[1]; v,src=CAND[nme]
    for j in [int(a) for a in sys.argv[2:]]: t=time.time(); q=proj_sources(j,src); np.savez(WD+'c_%s_%02d.npz'%(nme,j),QG=q[0],GG=q[1],GD=q[2],GX=q[3]); print(nme,j,len(src),'%.0f s'%(time.time()-t),flush=True)
