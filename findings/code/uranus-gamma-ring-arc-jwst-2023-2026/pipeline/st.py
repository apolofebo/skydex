"""single calibrated images: forward model = rings (free harmonics, PSF blurred) + smooth background + two inner moons; per exposure normal matrix in ring-harmonic space"""
import sys,os,json,time; import numpy as np; os.environ['MF']='120'; sys.path.insert(0,'work/wI'); sys.path.insert(0,'work/xW'); sys.path.insert(0,'work/code')
import geom; from jplephem.spk import SPK
_a,_b=SPK.open('work/data/spk/ura115x.bsp'),SPK.open('work/xW/ura115_2324.bsp')
class _S:
    def __init__(s,q): s.q=q
    def compute(s,jd): return (_b if np.min(jd)<2460400 else _a)[s.q].compute(jd)
class _KK:
    def __getitem__(s,q): return _S(q)
geom.kern=lambda:_KK()
import g2; from ring140 import *; import ring140; from astropy.io import fits as pf
X='work/xW/'; HM=60; DIS={'NRCB1_F140M':'0282','NRCB1_F210M':'0243','NRCB4_F182M':'0299','NRCB4_F210M':'0202'}
class D2(g2.Dist):
    def __init__(s,n): z=np.load(X+'crds/poly_%s.npz'%n); s.cx,s.cy,s.fx,s.fy=z['cx'],z['cy'],z['fx'],z['fy']
def psf(det,filt,x,y):
    h=pf.open(X+'psf/%s_%s.fits'%(det,filt)); d=h[0].data; i,j=int(np.clip(round(x/512),0,4)),int(np.clip(round(y/512),0,4)); p=d[j*5+i].astype('f8'); p=p/p[50,50]; lam={'F140M':1.405,'F182M':1.845,'F210M':2.093}[filt]
    E=np.load('work/out/epsf_sw2_v1.npy').astype('f8'); n=len(E); c=(n-1)/2; k=1.6/lam; g=(np.arange(n)-c); Yg,Xg=np.meshgrid(g,g,indexing='ij'); W_=map_coordinates(E,[Yg*k+c,Xg*k+c],order=1,mode='nearest'); R=np.hypot(Xg,Yg)/4
    full=np.zeros((n,n)); a=(n-101)//2; full[a:a+101,a:a+101]=p; r1=(R>9.5)&(R<11.8); sc=np.median(full[r1])/np.median(W_[r1]); t=np.clip((12-R)/2,0,1); out=full*t+W_*sc*(1-t); out[R>25.5]=0; return out.astype('f4')
class S1:
    def __init__(s,i,par=None):
        z=np.load(X+'cut/c%02d.npz'%i); m=json.loads(str(z['meta'])); s.i=i; s.m=m; m['dis']=DIS[m['DETECTOR']+'_'+m['FILTER']]; m['t']=[m['MJD-AVG']]; G=Geo.__new__(Geo); G.m=m; G.o=Obs(m); G.d=D2(m['dis']); G.X0,G.Y0=m['X0'],m['Y0']; G.t=np.array(m['t']); G.par=np.array([m['mt'][0]-1-m['X0'],m['mt'][1]-1-m['Y0'],0.,1.]) if par is None else np.array(par,float); G.roll=m['ROLL_REF']; G.rowt=0.; s.G=G; s.te=G.te(); s.T=(m['MJD-END']-m['MJD-BEG'])
        s.EP=psf(m['DETECTOR'],m['FILTER'],m['mt'][0],m['mt'][1]); I=z['sci'].astype('f8'); er=z['err'].astype('f8'); bad=(z['dq']&1).astype(bool)|~np.isfinite(I)|~np.isfinite(er)|(er<=0); s.ny,s.nx=I.shape; Y,Xx=np.mgrid[:s.ny,:s.nx].astype('f8'); s.a,s.l=G.pix2orb(Xx,Y)
        o=(s.a>60000)&~bad; J=np.where(o&(np.abs(I-np.median(I[o]))<4),I,np.nan); rw=np.nanmedian(J,1); rw=np.where(o.sum(1)>40,rw,np.nanmedian(rw)); I=I-np.nan_to_num(rw,nan=0)[:,None]; s.I=np.where(bad,0,I); s.er=np.where(bad,1e9,er); s.bad=bad; s.setz()
    def setz(s,amin=40300.,amax=54300.):
        ex,ey=s.G.X0,s.G.Y0; Y,Xx=np.mgrid[:s.ny,:s.nx]; s.z=(s.a>amin)&(s.a<amax)&~s.bad&(Xx+ex>=4)&(Xx+ex<2044)&(Y+ey>=4)&(Y+ey<2044); s.zi=np.full((s.ny,s.nx),-1); s.zi[s.z]=np.arange(s.z.sum())
    def P(s,nl=1080,h=16,par=None):
        ring140.EP=s.EP; lam=(np.arange(nl)+.5)*2*np.pi/nl; jd=s.te.mean(); out=[]
        old=s.G.par
        if par is not None: s.G.par=np.array(par)
        for r in RN: rr,zz=ringpos(r,lam,jd); v=E1[:,None]*(rr*np.cos(lam))+E2[:,None]*(rr*np.sin(lam))+N[:,None]*zz; x,y=s.G.pix(v); out.append(stamps(x,y,h,s.ny,s.nx,s.zi))
        s.G.par=old; return lam,out
    def B(s,M,par=None,nl=1080,h=16):
        lam,Ps=s.P(nl,h,par); H_=harm(lam,M).astype('f4'); return np.concatenate([(p.T@H_)*(360/nl) for p in Ps],1)
    def nuis(s,nr=4,na=3):
        z=s.z; x=(s.a[z]-47300)/7000; l=s.l[z]; return np.stack([x**p*f for p in range(nr+1) for f in [np.ones(len(x))]+[g(k*l) for k in range(1,na+1) for g in (np.cos,np.sin)]],1)
    def moons(s):
        ring140.EP=s.EP; out=[]
        for n in ('Cordelia','Ophelia'):
            r=moonpos(n,s.te); f=lambda rr:np.asarray(stamps(*s.G.pix(rr),25,s.ny,s.nx,s.zi).todense())[0]; out+=[f(r),(f(rotv(r,.4))-f(rotv(r,-.4)))]
        return np.stack(out,1)
def rot_(p,dx): q=np.array(p,float); q+=dx; return q
STEP=np.array([.15,.15,.05,.0005])
def fitc(i,f=.02,M=8,par=None,verbose=True):
    s=S1(i,par); full=None; p=s.G.par.copy()
    # coarse centre from cross-correlating the ring model image
    if par is None:
        best=(-1,)
        for r in (4,1.):
            c0=p[:2].copy(); 
            for dx in np.arange(-2,3)*r:
                for dy in np.arange(-2,3)*r:
                    s.G.par[:2]=c0+[dx,dy]; Y,Xx=np.mgrid[:s.ny,:s.nx].astype('f8'); s.a,s.l=s.G.pix2orb(Xx,Y); s.setz(49000,53500); x=s.B(1,nl=360,h=5)[:,[27]]; v=s.I[s.z]; c=np.corrcoef(x[:,0],np.clip(v,0,np.percentile(v,99)))[0,1]
                    if c>best[0]: best=(c,s.G.par[:2].copy())
            p[:2]=best[1]; s.G.par[:2]=p[:2]
    for it in range(4):
        s.G.par=p; Y,Xx=np.mgrid[:s.ny,:s.nx].astype('f8'); s.a,s.l=s.G.pix2orb(Xx,Y); s.setz(); d=s.I[s.z]; B0=s.B(M,nl=432,h=12); A=np.concatenate([B0,s.nuis(),s.moons()],1); S=median_filter(s.I,3)[s.z]; w=1/(s.er[s.z]**2+(f*np.abs(S))**2+.05**2); wr=w.copy(); k0=B0.shape[1]
        pr=np.zeros(A.shape[1]); pr[-4:]=1e-6
        for q in range(4): AW=A*wr[:,None]; Mn=AW.T@A; Mn[np.diag_indices(len(Mn))]*=1+1e-6; Mn[np.diag_indices(len(Mn))]+=pr; c=np.linalg.solve(Mn,AW.T@d); r=d-A@c; e=np.abs(r)*np.sqrt(w); wr=w*(e<5*1.4826*np.median(e))
        J=np.stack([(s.B(M,rot_(p,STEP*(np.arange(4)==q)),432,12)-s.B(M,rot_(p,-STEP*(np.arange(4)==q)),432,12))@c[:k0]/(2*STEP[q]) for q in range(4)],1); AW=A*wr[:,None]; Jp=J-A@np.linalg.solve(Mn,AW.T@J); H=(Jp*wr[:,None]).T@Jp; dl=np.linalg.solve(H,(Jp*wr[:,None]).T@r); p=p+np.clip(dl,-STEP*8,STEP*8)
        if np.all(np.abs(dl)<STEP*.03): break
    s.G.par=p; g=np.ones(len(d),bool); chi=np.median(e)*1.4826; I0=c[np.arange(10)*(2*M+1)]
    if verbose: print(i,s.m['DETECTOR'],s.m['FILTER'],s.m['DATE-BEG'][5:16],'npix',len(d),'par %.3f %.3f %.3f %.5f'%tuple(p),'hdr off %.2f %.2f'%(p[0]-(s.m['mt'][0]-1-s.m['X0']),p[1]-(s.m['mt'][1]-1-s.m['Y0'])),'it',it,'robust chi %.2f, med|r|/S %.4f'%(chi,np.median(np.abs(r)/np.maximum(S,1))),'I0',np.round(I0,1),'moon flux',np.round(c[-4:],1),flush=True)
    return s,c,r,wr
if __name__=='__main__':
    ids=[int(a) for a in sys.argv[2:]]; out={}
    for i in ids: s,c,r,wr=fitc(i); out[i]=s.G.par
    pickle.dump(out,open(X+'par_%s.pkl'%sys.argv[1],'wb'))
