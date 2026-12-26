# apply the kernel measured on the Al K line, unchanged, to the sources (loss either constant in eV or proportional to photon energy)
import sys; sys.path.insert(0,'work/camera_test/sc'); from kern import *
def expk(m,c,a,E0,s=0.,prop=False,w=0.):
    n=len(m)
    if not prop:
        k=np.arange(0,241)*5.; ex=np.exp(-k/E0); ex/=ex.sum(); r=(1-a)*m+a*np.convolve(m[::-1],ex)[:n][::-1]
    else:
        r=(1-a)*m; add=np.zeros(n); u=(np.arange(100)+0.5)/100; q=-np.log(1-u) # quantiles of loss
        for z in q: e=c*(1-z*E0/1486.6); j=np.clip(((e-c[0])/0.005+0.5).astype(int),-1,n-1); ok=j>=0; add+=np.bincount(j[ok],m[ok],n)
        r=r+a*add/100
    if w: g=np.exp(-0.5*(np.arange(-40,41)*5/w)**2); r=np.convolve(r,g/g.sum(),'same')
    if s: cum=np.r_[0,np.cumsum(r)]; ed=np.arange(n+1)*1.; r=np.diff(np.interp(ed+s/5,ed,cum))
    return r
def chi_m(q,ms,sysf=0.02):
    p=bands(q.f,ms,q.ed)[2]; r=q.o/p; V=q.C+np.diag(q.v/p**2+sysf**2); I=np.linalg.inv(V); u=np.ones(len(r)); n0=(u@I@r)/(u@I@u); z=r-n0; k=(q.ed[:-1]>=1.5-1e-6)&(q.ed[1:]<=4+1e-6); nn=np.average(r[k],weights=1/np.diag(V)[k]); return z@I@z,r/nn,np.sqrt(np.diag(V))/nn
if __name__=='__main__':
    K=eval(sys.argv[1]); ED=np.array([0.6,0.7,0.95,1.1,1.2,1.35,1.5,2.0,2.5,3.0,4.0]); print('bands',ED)
    for src in sys.argv[2:]:
        D=load(src); mos=[D[k] for k in D if k[2]!='pn' and k[3]=='r20']; obs=sorted({k[1] for k in D}); s=fit(mos,verbose=False)
        G=[('FF',FF),('2014',['0722190201'])] if src=='CCO' else [(o,[o]) for o in obs]
        for lab,oo in G:
            for t in ('s20','d20','r20'):
                ds=[D[(src,o,'pn',t)] for o in oo if (src,o,'pn',t) in D]
                if len(ds)<len(oo): continue
                q=Src(ds,s,ED)
                for nm,kw in [('none',None)]+list(K[t[0]].items()):
                    x,r,e=chi_m(q,[m if kw is None else expk(m,c,**kw) for m,c in zip(q.m0,q.c)]); print(f'{src} {lab} {t} {nm:12s} chi2 {x:5.1f}/9 '+' '.join(f'{a:.2f}±{b:.2f}' for a,b in zip(r,e)),flush=True)
