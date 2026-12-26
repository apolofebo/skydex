"""One transit mid-time per TESS sector from SPOC 2-minute light curves (time stamps in TDB), one shared transit shape per planet.
Usage: python3 tess_transit_times.py LC_DIR OUT_DIR planets.json [PDCSAP_FLUX|SAP_FLUX]
LC_DIR/<TIC number>/*s_lc.fits from MAST; planets.json: {name: {tic, P (d), T0 (BJD_TDB), rp, a (in stellar radii), b, T14 (d), tef (K)}}
Needs numpy, scipy, astropy, batman-package."""
import warnings; warnings.filterwarnings("ignore")
import sys,glob,json,numpy as np,batman,time,os
from astropy.io import fits
from scipy.optimize import least_squares
os.environ['OMP_NUM_THREADS']='1'
def bm(t,rp,a,b,q1,q2,P,exp=120/86400.):
    p=batman.TransitParams();p.t0=0;p.per=P;p.rp=rp;p.a=a;p.inc=np.degrees(np.arccos(np.clip(b/a,0,1)));p.ecc=0;p.w=90
    p.limb_dark='quadratic';p.u=[2*np.sqrt(q1)*q2,np.sqrt(q1)*(1-2*q2)]
    return batman.TransitModel(p,t,supersample_factor=5,exp_time=exp).light_curve(p)
def load(tic,col='PDCSAP_FLUX',lcdir='.'):
    S={}
    for f in sorted(glob.glob(f'{lcdir}/{tic}/*s_lc.fits')):
        try:
            with fits.open(f) as h:
                d=h[1].data; ok=(d['QUALITY']==0)&np.isfinite(d[col])&np.isfinite(d['TIME'])
                t=d['TIME'][ok].astype(float); y=d[col][ok].astype(float)
                if len(t)<500: continue
                S[int(h[0].header['SECTOR'])]=(t,y/np.median(y))
        except Exception as e: print('bad',f,e)
    return S
class W:  # all transit windows of one planet, vectorised
    def __init__(s,S,p,T0,P):
        s.hw=min(p['T14']*.5+max(1.5/24,.5*p['T14']),.47*P); h=.5*p['T14']; X=[];Y=[];s.sec=[];s.E=[];n=[]
        for k,(t,y) in S.items():
            for E in range(int(np.floor((t[0]-T0)/P))-1,int(np.ceil((t[-1]-T0)/P))+2):
                c=T0+P*E; i,j=np.searchsorted(t,[c-s.hw,c+s.hw]); x=t[i:j]-c
                if j-i<30: continue
                if (np.abs(x)<h).sum()<.75*2*h*720 or (x<-h).sum()<12 or (x>h).sum()<12: continue
                if ((x<0)&(x>-h-.01)).sum()<.75*(h+.01)*720 or ((x>0)&(x<h+.01)).sum()<.75*(h+.01)*720: continue
                X.append(x);Y.append(y[i:j]);s.sec.append(k);s.E.append(E);n.append(j-i)
        s.n=len(n)
        if not s.n: return
        s.x=np.concatenate(X);s.y=np.concatenate(Y);s.iw=np.repeat(np.arange(s.n),n);s.sec=np.array(s.sec);s.E=np.array(s.E);s.secs=np.unique(s.sec);s.si=np.searchsorted(s.secs,s.sec)
        s.sg=np.array([max(np.std(np.diff(v))/1.414,1e-6) for v in Y])
    def sums(s,v): return np.bincount(s.iw,v,s.n)
    def keep(s,k):
        s.x,s.y,s.iw=s.x[k],s.y[k],s.iw[k]
    def fit(s,d,tm):  # d per window -> residuals/sigma and baseline
        m=np.interp(s.x-d[s.iw],tm[0],tm[1]);u=s.x/s.hw;mm=m*m
        S0,S1,S2,Y0,Y1=s.sums(mm),s.sums(mm*u),s.sums(mm*u*u),s.sums(m*s.y),s.sums(m*s.y*u); D=S0*S2-S1*S1
        a=(S2*Y0-S1*Y1)/D;b=(S0*Y1-S1*Y0)/D; base=a[s.iw]+b[s.iw]*u
        return (s.y-m*base)/s.sg[s.iw],base
    def grp(s,r,mode): # chi2 per sector or per transit
        c=s.sums(r*r); return np.bincount(s.si,c,len(s.secs)) if mode=='sec' else c
    def off(s,tm,lim,mode='sec',d0=None):
        n=len(s.secs) if mode=='sec' else s.n; ex=(lambda d:d[s.si]) if mode=='sec' else (lambda d:d)
        f=lambda d:s.grp(s.fit(ex(d),tm)[0],mode)
        if d0 is None:
            g=np.linspace(-lim,lim,int(2*lim*1440/2)+1); v=np.array([f(np.full(n,q)) for q in g]); d=g[np.argmin(v,0)]
        else: d=d0.copy()
        st=1/1440.
        for _ in range(6):
            a,b,c=f(d-st),f(d),f(d+st);cur=a-2*b+c; q=np.where(cur>0,.5*(a-c)/np.where(cur>0,cur,1),0); d=d+np.clip(q,-2,2)*st; st=max(st/2.5,8/86400.)
        h=15/86400.; r=s.fit(ex(d),tm)[0]; j=(s.fit(ex(d+h),tm)[0]-s.fit(ex(d-h),tm)[0])/(2*h); gi=s.si[s.iw] if mode=='sec' else s.iw
        e0=np.zeros(n);e=np.zeros(n)
        for k in range(n):
            q=gi==k; rr,jj=r[q],j[q]; J=np.sum(jj*jj)
            if J<=0 or len(rr)<20: e0[k]=e[k]=9; continue
            e0[k]=np.std(rr)/np.sqrt(J); pb=np.std(np.fft.irfft(np.conj(np.fft.rfft(jj))*np.fft.rfft(rr),len(rr))/J); e[k]=max(e0[k],pb)
        return d,e0,e
def wlin(E,T,e):
    E=np.asarray(E,float);T=np.asarray(T,float);w=1/np.asarray(e,float)**2; E0=np.round(np.average(E,weights=w)); A=np.c_[np.ones(len(E)),E-E0]; C=np.linalg.inv((A.T*w)@A); t0=T[0]; p=C@((A.T*w)@(T-t0)); r=T-t0-A@p; chi=float(np.sum(w*r*r))
    return p[0]+t0,p[1],E0,C,chi,r
def run(n,p,col='PDCSAP_FLUX',lcdir='.'):
    S=load(p['tic'],col,lcdir); 
    if not S: return dict(planet=n,fail='no data')
    P=p['P'];T0=p['T0']-2457000; tef=p.get('tef') or 5800
    u1=.35 if tef<6500 else .25;u2=.22; sh=np.array([p['rp'],p['a'],p['b'],(u1+u2)**2,.5*u1/(u1+u2)]);q0=sh[3:].copy();a0=p['a']
    lim=p.get('lim',25)/1440.
    for it in range(4):
        w=W(S,p,T0,P)
        if not w.n: return dict(planet=n,fail='no usable transit')
        g=np.arange(-w.hw-lim-.02,w.hw+lim+.02,15/86400.); tm=(g,bm(g,*sh,P))
        d,e0,e=w.off(tm,lim if it==0 else 10/1440.)
        r,_=w.fit(d[w.si],tm); ms=np.array([1.4826*np.median(np.abs(r[w.iw==k])) for k in range(w.n)]); w.keep(np.abs(r)<4.5*ms[w.iw]); 
        Em=np.array([int(round(np.mean(w.E[w.si==k]))) for k in range(len(w.secs))]); Tc=T0+P*Em+d
        if len(Em)>1: a,b,E0,C,chi,rr=wlin(Em,Tc,np.hypot(e,20/86400.)); P2,T2=b,a-E0*b
        else: P2,T2=P,T0+d[0]
        r,base=w.fit(d[w.si],tm); X=w.x-d[w.si][w.iw]; Y=w.y/base; Z=w.sg[w.iw]**-2; i=np.round(X*720).astype(int); _,i=np.unique(i,return_inverse=True); B=np.bincount(i,Z);bx=np.bincount(i,Z*X)/B;by=np.bincount(i,Z*Y)/B
        def res(v): return np.r_[(by-bm(bx-v[7]/100,*v[:5],P)*(v[5]+v[6]*bx))*np.sqrt(B),(v[3]-q0[0])/.12,(v[4]-q0[1])/.12,(v[1]-a0)/(.1*a0)]
        lo=np.array([.003,1.3,0,.001,.001,.9,-1,-2]);hi=np.array([.35,max(60,2*a0),1.2,.999,.999,1.1,1,2]); v0=np.clip(np.r_[sh,1,0,0],lo+1e-6,hi-1e-6)
        q=least_squares(res,v0,bounds=(lo,hi),x_scale=[.01,1,.1,.1,.1,1e-4,1e-3,1e-1],max_nfev=40); sh=q.x[:5]; cr=np.sum(res(q.x)[:-3]**2)/max(1,len(bx)-8)
        if it<3: P,T0=P2,T2
    w=W(S,p,T0,P); g=np.arange(-w.hw-.05,w.hw+.05,15/86400.); tm=(g,bm(g,*sh,P)); d,e0,e=w.off(tm,10/1440.); r,_=w.fit(d[w.si],tm); ms=np.array([1.4826*np.median(np.abs(r[w.iw==k])) for k in range(w.n)]); w.keep(np.abs(r)<4.5*ms[w.iw]); d,e0,e=w.off(tm,10/1440.,d0=d)
    di,ei0,ei=w.off(tm,20/1440.,'tr',d0=d[w.si]); out=[]
    for k,s in enumerate(w.secs):
        q=w.si==k; E=int(round(np.average(w.E[q],weights=ei[q]**-2.))); x2=float(np.sum(((di[q]-d[k])/ei[q])**2)/max(1,q.sum()-1)); out.append(dict(sector=int(s),E=E,T=2457000+T0+P*E+d[k],e_white=float(e0[k]),e=float(e[k]),n=int(q.sum()),x2=x2))
    tr=[dict(sector=int(w.sec[k]),E=int(w.E[k]),T=float(2457000+T0+P*w.E[k]+di[k]),e=float(ei[k])) for k in range(w.n)]
    return dict(planet=n,tic=p['tic'],P=float(P),T0=float(2457000+T0),shape=list(map(float,sh)),shape_chi2=float(cr),sectors=out,transits=tr)
if __name__=='__main__':
    if len(sys.argv)<4: sys.exit(__doc__)
    lcdir,od,lst=sys.argv[1],sys.argv[2],json.load(open(sys.argv[3])); col=sys.argv[4] if len(sys.argv)>4 else 'PDCSAP_FLUX'; os.makedirs(od,exist_ok=True)
    for n in sorted(lst):
        try: r=run(n,lst[n],col,lcdir)
        except Exception as ex: r=dict(planet=n,fail=repr(ex)[:200])
        json.dump(r,open(os.path.join(od,n.replace(' ','_').replace('/','_')+'.json'),'w'),default=float)
        print(n,r.get('fail') or [(o['sector'],round(o['T'],6),round(o['e']*86400,1)) for o in r['sectors']],flush=True)
