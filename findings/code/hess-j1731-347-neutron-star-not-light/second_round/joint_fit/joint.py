# joint.py: grids over position and strength (one sheet), evenly spread dust, two sheets, free distribution. XMM (Sol) + Chandra (CX)
from sol import *
from cxolik import CX
import sys, time
XS=np.array([0,0.2,0.35,0.5,0.55,0.6,0.65,0.7,0.75,0.8,0.84,0.86,0.88,0.9,0.92,0.94,0.95,0.96,0.97,0.98,0.99]); TS=np.array([.02,.05,.1,.15,.2,.25,.3,.35,.4,.45,.5,.6,.7,.8,.9,1.,1.1,1.2,1.35,1.5,1.75,2.1,2.6,3.2,4.])
OPT=dict(base={},vig=dict(bkg='vig'),both=dict(bkg='both'),r300=dict(rmax=300),r600=dict(rmax=600),loE=dict(bands=BANDS[2:]),hiN=dict(scat=.3),noscat=dict(scat=.02),steep=dict(psf=lambda E:(5.85,1.68)),flat=dict(psf=lambda E:(5.2,1.50)),amax3=dict(g=gdust(amax=0.30)),amax2=dict(g=gdust(amax=0.20)),dGfree=dict(pri=dict(dG=(0.,.3))),rmin30=dict(rmin=29.))
def mk(name,ds=None):
    o=dict(OPT[name]); g=o.pop('g',None); sc=o.pop('scat',.10); pri=o.pop('pri',None); pf=o.pop('psf',None); bkg=o.pop('bkg','unvig'); rmax=o.pop('rmax',480); S=[]
    for ob,ins in DSETS:
        if ds and (ob,ins) not in ds: continue
        if not os.path.exists(H+f'tab_{ob}_{ins}.npz'): continue
        S.append(Sol(DS(ob,ins,psf=pf or PSF[ins],bkg=bkg,rmax=rmax,**o),scat=sc,pri=pri))
    return S,g
ST=[dict(G=2.4,NH=2.6,dNH=0.,dG=0.,al=0.,oot=1.),dict(G=2.4,NH=1.6,dNH=0.,dG=0.,al=0.,oot=1.)]
def xchi(S,lay,g=None,starts=None):
    o=[]
    for s in S:
        L,La=light2(s.d,lay,g=g); o.append(s.fit(L,La,starts=starts or ST,niter=9))
    return np.array(o)
def cx(**k): 
    q=dict(rmin=5); q.update(k); return [CX('9139',**q),CX('22423',**q)]
def cchi(D,lay,g=None): return np.array([d.cstat(d.light(lay,g)) for d in D])
if __name__=='__main__':
    t0=time.time()
    for name in sys.argv[1:]:
        S,g=mk(name); D=cx(); G=np.array([[np.r_[xchi(S,[(x,T)],g),cchi(D,[(x,T)],g)] for T in TS] for x in XS]); U=np.array([np.r_[xchi(S,[('u',T)],g),cchi(D,[('u',T)],g)] for T in TS]); N=np.r_[xchi(S,[],g),cchi(D,[],g)]
        nd=np.array([s.nk*s.n-s.nk-s.nb-s.K-1 for s in S]+[int(d.C[:,d.use].size-2*len(d.Em)) for d in D]); nm=[s.d.name for s in S]+['cxo9139','cxo22423']
        np.savez(H+f'jgrid_{name}.npz',XS=XS,TS=TS,G=G,U=U,N=N,nd=nd,names=nm)
        X=slice(0,len(S)); C=slice(len(S),None)
        for lab,sl in (('XMM',X),('Chandra',C),('all',slice(None))):
            a=G[:,:,sl].sum(2); u=U[:,sl].sum(1); i,j=np.unravel_index(a.argmin(),a.shape); one=np.argmin(abs(TS-1))
            print(f'{name} {lab} dof {nd[sl].sum()} none {N[sl].sum():.0f} | sheet best x={XS[i]:.2f} T={TS[j]:.2f} {a[i,j]:.1f} | T=1 best x={XS[a[:,one].argmin()]:.2f} {a[:,one].min():.1f} | even T={TS[u.argmin()]:.2f} {u.min():.1f} (T=1 {u[one]:.1f}) | '+' '.join(f'x{x}:{a[np.argmin(abs(XS-x)),one]:.0f}/{a[np.argmin(abs(XS-x))].min():.0f}(T{TS[a[np.argmin(abs(XS-x))].argmin()]:.2f})' for x in (.5,.6,.7,.8,.88,.95)),'t %.0f'%(time.time()-t0)); sys.stdout.flush()
