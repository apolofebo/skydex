"""Reconstruct SALT fit error propagation in the public tables. Python 3.12."""
from pathlib import Path
import sys,hashlib,csv
import numpy as np, pandas as pd
from scipy.linalg import cholesky,cho_solve
from scipy.optimize import minimize_scalar
HERE=Path(__file__).resolve().parent
def data(cache):
    for r in csv.DictReader((HERE/'sources.csv').open()):
        f=cache/r['file']
        if not f.exists():
            import requests
            cache.mkdir(parents=True,exist_ok=True)
            a=requests.get(r['url'],timeout=180);a.raise_for_status()
            assert hashlib.sha256(a.content).hexdigest()==r['sha256']
            f.write_bytes(a.content)
        assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256'],f
def audit(u,release):
    # Change from amplitude to magnitude. All elements transform together.
    def x(k):return u[k].to_numpy(float)
    f=-2.5/np.log(10)/x('x0')
    a,b,c=abs(f)*x('x0ERR'),x('x1ERR'),x('cERR')
    xy,xz,yz=f*x('COV_x1_x0'),f*x('COV_c_x0'),x('COV_x1_c')
    S=np.stack([a,b,c],1)
    assert (S>0).all() and np.isfinite(S).all()
    C=np.stack([a*a,xy,xz,xy,b*b,yz,xz,yz,c*c],axis=1).reshape(-1,3,3)
    R=C/S[:,:,None]/S[:,None,:]
    r=np.max(abs(R[:,[0,0,1],[1,2,2]]),axis=1)
    l=np.linalg.eigvalsh(R)[:,0]
    e,w=np.linalg.eigh(C)
    bad=e[:,0]<=0
    assert np.array_equal(l<0,bad)
    assert np.array_equal((np.linalg.det(R)<0)|(r>1),bad)
    # Only a nonpositive eigenvalue triggers SNANA's repair. Then floor ALL eigenvalues.
    fix=C.copy()
    fix[bad]=((w[bad]*np.maximum(e[bad],1.e-4)[:,None,:])@w[bad].transpose(0,2,1))
    assert np.all(np.linalg.eigvalsh(fix)>0)
    j=np.array([1.,.15927,-3.08415])
    naive=j@C@j
    corrected=j@fix@j
    # Upper bound on minimum attainable eigenvalue via original eigenvector.
    # Inflate marginal errors by 1%, and move each covariance by up to 1%.
    v=np.linalg.eigh(R)[1][:,:,0]
    gain=np.einsum('ij,ijk,ik->i',abs(v),abs(R-np.eye(3)),abs(v))
    proof=l+.0201+.01*gain
    robust_pair=r*.99/(1.01**2)>1
    tab=u[['CID','IDSURVEY','zHD','mBERR','x0','x0ERR','x1ERR','cERR','COV_x1_x0','COV_c_x0','COV_x1_c']].copy()
    tab.insert(0,'row0',u.index);tab.insert(0,'release',release)
    tab=tab.assign(pair=r,eigen_min=l,upper_bound=proof,var_direct=naive,var_repaired=corrected)
    counts=dict(release=release,rows=len(u),indefinite=bad.sum(),bad_pair=(r>1).sum(),robust_pair=robust_pair.sum(),
                robust_total=((proof<0)|robust_pair).sum(),negative=(naive<0).sum())
    print(counts)
    if 'MUERR_RAW' in u:
        raw=x('MUERR_RAW')**2
        lens=(.055*x('zHD'))**2
        err0=abs(raw-lens-naive);err1=abs(raw-lens-corrected)
        tab=tab.assign(released_raw=raw,lens=lens,err_before=err0,err_after=err1)
        for sel in [bad,~bad]:
            if not sel.any(): continue
            print('N, improved, median before, after, worst after',sel.sum(),(err1[sel]<err0[sel]).sum(),
                  np.median(err0[sel]),np.median(err1[sel]),err1[sel].max())
        assert np.all(err1[bad]<err0[bad]) and np.all(err1<.001)
        print('Naive propagation + lens negative',np.sum(naive+lens<0))
        print('Nonpositive eigenvalue count if alternate magnitude errors used',
              np.sum(np.linalg.eigvalsh(C+((x('mBERR')**2-a*a)[:,None,None]*np.diag([1,0,0])))[:,0]<0))
    return tab.loc[bad],counts,bad
def cosmology(t,path,bad):
    # Marginalize removed rows with the Schur complement of the precision.
    arc=np.load(path)
    n=len(t);assert int(arc[arc.files[0]].item())==n
    P=np.zeros((n,n));i,j=np.triu_indices(n);P[i,j]=P[j,i]=arc[arc.files[1]]
    cholesky(P)
    def fit(drop):
        keep=~drop
        T=P[np.ix_(keep,keep)]
        if np.any(drop):
            Q=P[np.ix_(drop,keep)]
            T-=Q.T@cho_solve((cholesky(P[np.ix_(drop,drop)],lower=True),True),Q)
        z,h,y=[t[k].to_numpy()[keep] for k in ('zHD','zHEL','MU')]
        x,w=np.polynomial.legendre.leggauss(48)
        base=(1+z[:,None]*(x+1)*.5)**3-1
        one=T.sum(axis=1)
        def loss(m):
            r=y-5*np.log10((1+h)*z*.5*((1+m*base)**(-.5)@w))
            r-=one@r/one.sum()
            return r@T@r
        res=minimize_scalar(loss,bounds=(.1,.6),method='bounded',options={'xatol':1e-11})
        assert res.success
        m=res.x;step=1e-4
        return [len(y),m,step*np.sqrt(2/(loss(m+step)+loss(m-step)-2*loss(m))),loss(m)]
    return pd.DataFrame([fit(np.zeros(n,bool)),fit(bad)],columns=['n','omega_m','curvature_se','chi2'])
def main(cache,out):
    data(cache)
    t=pd.read_csv(cache/'Unite_COSMO_HD.txt',sep=r'\s+',comment='#',dtype={'CID':str})
    u=pd.read_csv(cache/'Unite_COSMO_HD_Metadata.csv',dtype={'CID':str})
    p=pd.read_csv(cache/'Pantheon+SH0ES.dat',sep=r'\s+',dtype={'CID':str})
    assert len(u)==2884 and len(p)==1701 and (u.CID==t.CID).all() and (u.IDSURVEY==t.IDSURVEY).all()
    a,b,k=audit(u,'Unite');c,d,_=audit(p,'Pantheon+')
    f=cosmology(t,cache/'Unite_COSMO_covtot_inv_000.npz',k)
    print(f)
    out.mkdir(exist_ok=True,parents=True)
    for name,frame in [('flagged',pd.concat([a,c])),('counts',pd.DataFrame([b,d])),('fits',f)]:
        frame.to_csv(out/(name+'.csv'),index=False,float_format='%.12g')
if __name__=='__main__':
    main(Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'cache',Path(sys.argv[2]) if len(sys.argv)>2 else HERE/'output')
