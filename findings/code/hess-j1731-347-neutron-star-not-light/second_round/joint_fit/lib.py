import numpy as np, os
from astropy.io import fits
D='work/second_analysis/'
RED='work/red/'
tb=np.load(D+'tb.npz'); E=tb['E']; SIG=tb['sig']; W=np.diff(E); EM=0.5*(E[1:]+E[:-1]); NE=len(EM)
xs_=np.load(D+'xscat.npz'); XS=xs_['xs']; RS=xs_['rs']; KK=xs_['K']
AP=np.load(D+'apec.npz')
HAVE={}
def dense_rmf(f):
    h=fits.open(f)
    m=[x for x in h if x.name in('MATRIX','SPECRESP MATRIX')][0]; eb=h['EBOUNDS'].data
    d=m.data; nch=len(eb); 
    kw=[k for k in m.header if k.startswith('TLMIN')]
    fcol=[i+1 for i,c in enumerate(m.columns) if c.name=='F_CHAN'][0]
    off=m.header.get('TLMIN%d'%fcol,1)
    if off is None: off=1
    ch0=eb['CHANNEL'][0]
    M=np.zeros((len(d),nch),dtype=np.float32)
    ng=d['N_GRP']; fc=d['F_CHAN']; nc=d['N_CHAN']; mt=d['MATRIX']
    fcs=[np.atleast_1d(x) for x in fc]; ncs=[np.atleast_1d(x) for x in nc]
    for i in range(len(d)):
        k=0; row=np.asarray(mt[i])
        for g in range(ng[i]):
            a=int(fcs[i][g])-int(ch0); n=int(ncs[i][g])
            M[i,a:a+n]=row[k:k+n]; k+=n
    return d['ENERG_LO'].astype(float),d['ENERG_HI'].astype(float),M,eb['E_MIN'].astype(float),eb['E_MAX'].astype(float)
_rc={}
def comp(rmf,arf):
    key=(rmf,arf)
    if key in _rc: return _rc[key]
    lo,hi,M,e0,e1=dense_rmf(rmf)
    a=fits.open(arf)['SPECRESP'].data
    A=a['SPECRESP'].astype(float)
    if len(A)!=len(lo):
        A=np.interp(0.5*(lo+hi),0.5*(a['ENERG_LO']+a['ENERG_HI']),A)
    # overlap matrix native i -> common j
    MA=M*A[:,None]
    keep=(hi>E[0])&(lo<E[-1])
    MA=MA[keep]; lo=lo[keep]; hi=hi[keep]
    ov=np.minimum(hi[:,None],E[None,1:])-np.maximum(lo[:,None],E[None,:-1]); ov[ov<0]=0
    R=(ov/W[None,:]).T@MA   # common bins x channels
    _rc[key]=(R,e0,e1)
    return _rc[key]
class Spec: pass
def fwhm(cam,e):
    if cam=='pn': return 0.001*np.sqrt(65**2+ (55**2)*e)
    if cam=='acis': return 0.001*np.sqrt(80**2+(50**2)*e)
    return 0.001*np.sqrt(45**2+(50**2)*e)
def load(src,bkg,rmf,arf,cam,name,emin,emax,mincts=30,over=3.0,rext=50,mult=1.0):
    s=Spec(); s.name=name; s.cam=cam; s.rext=rext
    h=fits.open(src)['SPECTRUM']; hb=fits.open(bkg)['SPECTRUM']
    c=h.data['COUNTS'].astype(float); b=hb.data['COUNTS'].astype(float)
    s.exp=h.header['EXPOSURE']; al=s.exp*h.header['BACKSCAL']/(hb.header['EXPOSURE']*hb.header['BACKSCAL'])
    s.al=al
    R,e0,e1=comp(rmf,arf); ec=0.5*(e0+e1)
    n=len(c)
    i=np.searchsorted(ec,emin); iend=np.searchsorted(ec,emax)
    edges=[i]
    while i<iend:
        w=fwhm(cam,ec[i])/over; j=i+1; 
        while j<iend and ((e1[j-1]-e0[i])<w or c[i:j].sum()<mincts): j+=1
        if j>=iend:
            if c[i:iend].sum()<mincts and len(edges)>1: edges[-1]=iend
            else: edges.append(iend)
            break
        edges.append(j); i=j
    edges=np.array(edges); s.edges=edges
    s.S=np.add.reduceat(c,edges)[:-1] if edges[-1]<n else np.add.reduceat(c,edges[:-1])
    s.B=np.add.reduceat(b,edges)[:-1] if edges[-1]<n else np.add.reduceat(b,edges[:-1])
    CR=np.concatenate([np.zeros((NE,1)),np.cumsum(R.astype(np.float64),axis=1)],axis=1)
    f=lambda ed: ((CR[:,ed[1:]]-CR[:,ed[:-1]])*s.exp*mult).T
    s.R=f(edges)
    sh=max(1,int(round(0.005/(e1[100]-e0[100]))))  # channels per 5 eV
    s.dR=(f(np.clip(edges-sh,0,n))-f(np.clip(edges+sh,0,n)))/2.0*(0.005/(sh*(e1[100]-e0[100])))  # change for +5 eV gain offset (channel energies too low by 5eV => counts move up)
    s.elo=e0[edges[:-1]]; s.ehi=e1[edges[1:]-1]; s.em=0.5*(s.elo+s.ehi)
    s.net=s.S-al*s.B; s.vb=al*al*np.maximum(s.B,1.0)
    return s
def star(o,inst,tag,emin,emax,**k):
    rext={'a':50,'an':50,'r40':40,'r20':20,'b':37.5}[tag]
    if o=='0722190201' and tag=='a': rext=37.5
    p=RED+o+'/spec/'+inst+'_'+tag
    if not os.path.exists(p+'_src.pha'): return None
    s=load(p+'_src.pha',p+'_bkg.pha',p+'.rmf',p+'.arf',inst,o[-10:]+'_'+inst+'_'+tag,emin,emax,rext=rext,**k)
    s.obs=o; s.tag=tag; return s
def pps(o,inst,emin,emax,**k):
    p='work/out/pps/%s_%s'%(o,inst)
    s=load(p+'_src.pha',p+'_bkg.pha',RED+o+'/spec/'+inst+'_a.rmf',p+'.arf',inst,o+'_'+inst+'_pps',emin,emax,rext=40,**k)
    s.obs=o; s.tag='pps'; return s
def cha(emin,emax,**k):
    p=RED+'chandra/spec/acis_a'
    s=load(p+'_src.pha',p+'_bkg.pha',p+'.rmf',p+'.arf','acis','chandra_cc',emin,emax,rext=-1,**k)
    s.obs='11234'; s.tag='cc'; return s
# ---- dust: K(x, r) per NH=1e22 ; strength 1 = NH 2.1e22
def kx(x,r):
    """-ln factor per 1e22 for a sheet at x and circle r (interpolated in x and r)"""
    ii=np.searchsorted(XS,x); 
    def atx(i):
        KR=KK[i]; j=np.clip(np.searchsorted(RS,r),1,len(RS)-1); w=(r-RS[j-1])/(RS[j]-RS[j-1]); return KR[j-1]*(1-w)+KR[j]*w
    hit=np.where(np.abs(XS-x)<1e-6)[0]
    if len(hit): return atx(hit[0])
    i=np.clip(ii,1,len(XS)-1); w=(x-XS[i-1])/(XS[i]-XS[i-1]); return atx(i-1)*(1-w)+atx(i)*w
KTOT={}
def ktot(x):  # total scattering per 1e22 (r->0, extrapolated)
    return kx(x,1.0)
LAY={'three':([.92,.78,.30],[.16,.23,.52]),
 'free':([.1,.3,.5,.65,.77,.87,.94],[.18,.18,.11,.10,.11,.14,.09]),
 'two':([.89,.46],[.27,.53]),
 'even':(list(np.arange(0.05,0.98,0.1)),[0.099]*10)}
def dustK(lay,rext,strip=None,bkg=None):
    """-ln factor for the layout at ITS measured strength; bkg=(kind,params) removes the halo light that sits in the background region"""
    X,S=LAY[lay]; tot=np.zeros(NE)
    for x,s in zip(X,S):
        nh=2.1*s
        if rext>0: k=kx(x,rext)
        else:
            # strip of half width w: 1-D projection of the halo
            k0=ktot(x); F=np.array([k0-kx(x,r) for r in RS])  # enclosed (per 1e22) within r
            Rm=np.concatenate([[0.5],0.5*(RS[1:]+RS[:-1])]); dF=np.diff(np.concatenate([np.zeros((1,NE)),F]),axis=0)
            w=strip; p=2/np.pi*np.arcsin(np.clip(w/np.maximum(Rm,w),0,1)); enc=(dF*p[:,None]).sum(0); k=k0-enc
            if bkg is not None:
                x1,x2,area=bkg; q=2/np.pi*(np.arcsin(np.clip(x2/np.maximum(Rm,x2),0,1))-np.arcsin(np.clip(x1/np.maximum(Rm,x1),0,1)))
                k=k+(dF*q[:,None]).sum(0)*area
        if rext>0 and bkg is not None:
            kind,r1,r2,area=bkg
            if kind=='ann': k=k+(kx(x,r1)-kx(x,min(r2,234.9)))*area
            else: # circle centred r1 away: surface brightness at r1
                a,b=min(r1-25,205),min(r1+0,234.9); sb=(kx(x,a)-kx(x,b))/(np.pi*(b*b-a*a)); k=k+sb*np.pi*rext*rext
        tot+=nh*k
    return tot
class Atm:
    def __init__(s,f):
        z=np.load(D+f); s.T=z['Ts']; s.M=z['Ms']; s.R=z['Rs']; s.L=np.log(np.maximum(z['C'],1e-30)).astype(np.float32); s.f=f
    def __call__(s,T,M,R):
        a=(T-s.T[0])/(s.T[1]-s.T[0]); b=(M-s.M[0])/(s.M[1]-s.M[0]); c=(R-s.R[0])/(s.R[1]-s.R[0])
        i=int(np.clip(a,0,len(s.T)-2)); j=int(np.clip(b,0,len(s.M)-2)); k=int(np.clip(c,0,len(s.R)-2)); a-=i;b-=j;c-=k
        L=s.L[i:i+2,j:j+2,k:k+2]
        q=(L[0]*(1-a)+L[1]*a); q=q[0]*(1-b)+q[1]*b; q=q[0]*(1-c)+q[1]*c
        return np.exp(q)
