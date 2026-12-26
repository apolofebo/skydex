"""Checks on every candidate of the new Kepler search, by matrix products. The key test is the fade: light in the readings after the two brightest."""
import numpy as np,pandas as pd,sys,warnings;warnings.filterwarnings('ignore')
import kepler_templates as K
SN,PRE=72,28;LO,HI=PRE-14,PRE+30;N=HI-LO;tt=(np.arange(LO,HI)-PRE)/10.
Lq,_=np.linalg.qr(np.c_[np.ones(N),tt])
def unit(G):
    G=G-(G@Lq)@Lq.T;n=np.sqrt((G*G).sum(1));return G/np.maximum(n,1e-9)[:,None],n
def bank(rev=False):
    G=[];P=[]
    for a in range(len(K.W)):
        for p in range(K.NP):
            for d in range(-3,3):
                g=np.zeros(SN)
                for i in range(K.NG):
                    j=PRE+d-K.G0+i if not rev else PRE+d+K.G0-i
                    if 0<=j<SN:g[j]=K.T[a,p,i]
                G.append(g);P.append((K.W[a],PRE+d+(p+.5)/K.NP))
    return np.array(G),np.array(P)
GF,PF=bank();GR,_=bank(True)
GS=np.array([np.exp(-.5*((np.arange(SN)-(PRE-1.5+.25*p))/(.35*1.3**a))**2) for a in range(15) for p in range(14)])
UF,NF=unit(GF[:,LO:HI]);UR,_=unit(GR[:,LO:HI]);US,_=unit(GS[:,LO:HI])
def measure(s,sg,sd):
    n=len(s);y=s[:,0].astype(float)*sg[:,None];far=np.c_[y[:,:PRE-6],y[:,PRE+25:]]
    md=np.nanmedian(far,1);sn=np.maximum(1.4826*np.nanmedian(np.abs(far-md[:,None]),1),.7*sd);y=(y-md[:,None])/sn[:,None]
    m=np.isfinite(y);z=np.where(m,y,0);w=z[:,LO:HI];w=w-(w@Lq)@Lq.T;Y=(w*w).sum(1)
    c=w@UF.T;b=c.argmax(1);r=np.arange(n);cf=c[r,b];cr=(w@UR.T).max(1);cs=(w@US.T).max(1)
    amp=cf/NF[b];g=GF[b];mod=g[:,LO:HI]*amp[:,None];q=z[:,LO:HI]-mod;base=np.zeros((n,SN));co=q@Lq
    base[:,LO:HI]=co@Lq.T;x=np.where(m,z-base,np.nan)
    pr=np.nan_to_num(x[:,PRE-4:PRE+5],nan=-9);bp=(pr[:,:-1]+pr[:,1:]).argmax(1)+PRE-4
    # fade: line fitted without the pair, then the best flare's own tail as the shape
    fs=np.zeros(n);ps=np.zeros(n);d2=np.zeros(n);i=np.arange(LO,HI)[None,:]
    use=m[:,LO:HI]&(i!=bp[:,None])&(i!=bp[:,None]+1);zz=z[:,LO:HI]
    def one(q):
        T=tt[None,:]*use;U=use*1.;S=lambda a,b:(a*b*use).sum(1)
        n0=U.sum(1);st=T.sum(1);stt=S(T,T);D=n0*stt-st**2;sg_=S(q,U);sgt=S(q,T);sy=S(zz,U);syt=S(zz,T)
        b0=(stt*sg_-st*sgt)/D;b1=(n0*sgt-st*sg_)/D;a0=(stt*sy-st*syt)/D;a1=(n0*syt-st*sy)/D
        G=S(q,q)-b0*sg_-b1*sgt;X=S(q,zz)-b0*sy-b1*syt;Yy=S(zz,zz)-a0*sy-a1*syt
        return np.where(G>1e-9,X/np.sqrt(np.maximum(G,1e-9)),0),Yy
    qf=np.where((i>=bp[:,None]+2)&(i<bp[:,None]+14),g[:,LO:HI],0);fs,Y2=one(qf)
    ps,_=one(((i<bp[:,None])&(i>=bp[:,None]-3))*1.)
    miss=((~m)&(g>.03*g.max(1)[:,None])).sum(1)/np.maximum((g>.03*g.max(1)[:,None]).sum(1),1)
    miss=np.maximum(miss,(~m[:,PRE-3:PRE+6]).mean(1))
    O=np.c_[PF[b],amp*sn,cf,Y-cf**2,Y2-(Y-cf**2),cf**2-np.maximum(cr,0)**2,cf**2-np.maximum(cs,0)**2,fs,ps,x[r,bp],x[r,bp+1],x[r,bp+2],x[r,bp+3],m[:,LO:HI].sum(1),miss,g.sum(1),sn,bp]
    C=[]
    for ch in(3,4,2):
        v=s[:,ch].astype(float);k=np.arange(SN)[None,:];on=(k>=bp[:,None])&(k<bp[:,None]+3);of=(k>=bp[:,None]-9)&(k<bp[:,None]+16)&((k<bp[:,None]-2)|(k>bp[:,None]+6))
        f=np.where(of,v,np.nan);md=np.nanmedian(f,1);e=1.4826*np.nanmedian(np.abs(f-md[:,None]),1);C+=[np.nanmean(np.where(on,v,np.nan),1)-md,e*np.sqrt(1/3+1.6/19)+1e-9]
    return np.c_[O,np.array(C).T]
COL=['fw','ftp','amp','fsnr','chi','d2','drev','dsym','fade','pre','r0','r1','r2','r3','nn','miss','area','s','bp','dx','edx','dy','edy','dbg','ebg']
def vet(f,batch=20000):
    d,e=K.load(f);o=[]
    for i in range(0,len(d),batch):
        s=np.array(e['s'][i:i+batch]);x=d.iloc[i:i+batch];o.append(measure(s,x.sign.values,x.sd.values).astype('f4'))
    d[COL]=np.vstack(o);d['ED']=d.amp*d.area*K.CAD*60;return d
if __name__=='__main__':
    x=vet(sys.argv[1]);x.to_parquet(sys.argv[2]);print(len(x))
    q0=x[(x.rv<.3)&(x.miss==0)&(x.fsnr>8)]
    for g in(1,-1):
        q=q0[q0.sign==g];print(g,len(q),'fade above',{c:int(((q.fade>c)&(q.drev>9)&(q.dsym>4)).sum()) for c in(-9,2,3,4,5,6)},'looks like a double hit',int(((q.r0>4)&(q.r1>4)&(q.fade<2)).sum()),'one reading only',int(((np.minimum(q.r0,q.r1)<3)&(q.fade<2)).sum()))
