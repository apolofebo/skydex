import sys,json; sys.path.insert(0,'work/break_wing/code'); import warnings; warnings.filterwarnings('ignore')
from lib import *; from expfit import kern
from scipy.optimize import least_squares
D=W+'e0102/'; L=json.load(open(D+'lines.json')); z=np.load(D+'cont.npz'); em=.5*(z['e'][1:]+z['e'][:-1])
def load(t):
    R=load_rmf(D+t+'.rmf'); a=fits.getdata(D+t+'.arf',1); h=fits.open(D+t+'_src.pha'); b=fits.open(D+t+'_bkg.pha')
    T=h[1].header['EXPOSURE']; S=h[1].data['COUNTS'].astype(float); k=h[1].header['BACKSCAL']/b[1].header['BACKSCAL']; B=b[1].data['COUNTS'].astype(float)*k
    E=.5*(R['el']+R['eh']); ar=np.interp(E,.5*(a['ENERG_LO']+a['ENERG_HI']),a['SPECRESP']); c=.5*(R['cl']+R['ch'])
    keep=np.where((E>.45)&(E<4))[0]; M=np.array([row(R,i) for i in keep]); E=E[keep]; ar=ar[keep]; dE=(R['eh']-R['el'])[keep]
    ab=np.interp(E,em,z['a']); comp={}
    def g(e0,fl,broad): s=e0*(.003 if not broad else .01); q=np.exp(-.5*((E-e0)/s)**2); return fl*q/q.sum()
    names={'ne9':lambda n,e:n.startswith('Ne ix Heα'),'ne10':lambda n,e:n=='Ne x Lyα','mg11':lambda n,e:n.startswith('Mg xi Heα'),'mg12':lambda n,e:n=='Mg xii Lyα','nehi':lambda n,e:n[:2]=='Ne' and e>1.05,'fe':lambda n,e:n[:2]=='Fe' and e>.84}
    got=np.zeros(len(L),bool); 
    for k_,fn in names.items():
        s=np.zeros(len(E))
        for i,(n,e,br,fl) in enumerate(L):
            if fn(n,e): s+=g(e,fl*1e-6,br); got[i]=True
        comp[k_]=(s*ab*ar)@M*T
    s=np.zeros(len(E))
    for i,(n,e,br,fl) in enumerate(L):
        if not got[i] and e>.45: s+=g(e,fl*1e-6,br)
    comp['rest']=(s*ab*ar)@M*T; cc=np.interp(E,em,z['c']/np.diff(z['e']))*dE; comp['cont']=(cc*ar)@M*T
    return dict(c=c,S=S,B=B,comp=comp)
K=['rest','cont','ne9','ne10','mg11','mg12','nehi','fe']
def run(X,f,lo=.86,hi=1.65,tau=75.,freef=False,sig0=False,free=('ne9','ne10','mg11','mg12'),kind='exp'):
    c=X['c']; s=(c>lo)&(c<hi); N=len(free)
    def m(p):
        v=np.zeros(len(c)); 
        for k in K: v+=X['comp'][k]*(p[4+free.index(k)] if k in free else 1)
        ff=p[4+N] if freef else f
        w=kern(v,tau) if kind=='exp' else shift(v,c,-.093)
        v=(v*(1-ff)+ff*w)*p[0]; v=gaussian_filter1d(v,max(p[1],.3)/5); return np.interp(c-(p[2]+p[3]*(c-1.1))/1e3,c,v)+X['B']
    def r(p):
        q=np.clip(m(p)[s],1e-3,None); d=X['S'][s]; dv=2*(q-d+np.where(d>0,d*np.log(np.clip(d,1e-9,None)/q),0)); return np.sign(d-q)*np.sqrt(np.clip(dv,0,None)+1e-12)
    x=[1,8,0,0]+[1.]*N+([.05] if freef else []); lb=[.3,0,-25,-40]+[0]*N+([-.3] if freef else []); ub=[2,1e-3+(0 if sig0 else 50),25,40]+[4]*N+([.6] if freef else [])
    if sig0: x[1]=5e-4
    q=least_squares(r,x,bounds=(lb,ub),diff_step=1e-3,x_scale=np.maximum(np.abs(x),.05)); e=np.sqrt(np.diag(np.linalg.pinv(q.jac.T@q.jac)))
    return 2*q.cost,q.x,e,m(q.x),s
if __name__=='__main__':
    for t in sys.argv[1:]:
        X=load(t); print(t,'counts .86-1.65',int(X['S'][(X['c']>.86)&(X['c']<1.65)].sum()))
        print('  C(f): '+'  '.join('%.2f:%.0f'%(f,run(X,f)[0]) for f in (0,.03,.06,.1,.14,.2)))
        for lab,kw in (('4 lines free',{}),('+Ne hi,Fe free',dict(free=('ne9','ne10','mg11','mg12','nehi','fe'))),('sig=0',dict(sig0=True)),('range .97-1.65',dict(lo=.97,free=('ne10','mg11','mg12','nehi','fe'))),('range 1.10-1.65',dict(lo=1.12,free=('mg11','mg12','nehi','fe'))),('shift93',dict(kind='g'))):
            C,p,e,mm,s=run(X,0,freef=True,**kw); C0=run(X,0,**kw)[0]
            print('  %-16s f=%.3f±%.3f C %.0f -> %.0f /%d | const %.2f sig %.0f gain %.1f %.1f lines %s'%(lab,p[-1],e[-1],C0,C,s.sum(),p[0],p[1],p[2],p[3],np.round(p[4:-1],2)),flush=True)
