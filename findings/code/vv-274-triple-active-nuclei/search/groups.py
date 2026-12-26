"""Step 3. Link spectra within 50 kpc and 600 km/s (2,000 km/s for two quasars above z = 0.5); spectra within 1 arcsec count as one object. Writes P.pkl, links.npy, groups.pkl."""
import numpy as np,pandas as pd,glob
from astropy.cosmology import FlatLambdaCDM
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from multiprocessing import Pool
cos=FlatLambdaCDM(70,0.3); zg=np.linspace(0.0005,7,20000); dag=cos.angular_diameter_distance(zg).value*1000
def DA(z): return np.interp(z,zg,dag)
def load():
    R=[]
    for j in range(12):
        d=np.load(f'd{j}.npy',mmap_mode='r')
        R.append(pd.DataFrame(dict(ra=d['TARGET_RA'],dec=d['TARGET_DEC'],z=d['Z'],q=(d['SPECTYPE']==b'QSO'),src=0,f=j,i=np.arange(len(d)))))
    S=pd.concat([pd.read_csv(f,skiprows=1) for f in sorted(glob.glob('sdss/*.csv'))],ignore_index=True)
    S=S[S.zWarning.isin([0,16])&(S.zErr>0)].reset_index(drop=True); S.to_pickle('sdss.pkl')
    R.append(pd.DataFrame(dict(ra=S.ra,dec=S.dec,z=S.z,q=(S['class']=='QSO'),src=1,f=99,i=np.arange(len(S)))))
    P=pd.concat(R,ignore_index=True); return P
if __name__=='__main__':
    P=load(); print(len(P),P.src.sum())
    r=np.radians(P.ra.values);d=np.radians(P.dec.values)
    X=np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]
    z=P.z.values;q=P.q.values
    def shells(LINK,shift=0.0,X=X,z=z,q=q):
        lz=np.log1p(z);o=np.argsort(lz);sl=lz[o];w=0.02;m=0.0068
        def one(k):
            a=k*w;i0,i1=np.searchsorted(sl,[a,a+w+m]);s=o[i0:i1]
            if len(s)<2:return np.zeros((0,2),int)
            zmin=max(np.expm1(a),0.004)
            p=cKDTree(X[s]).query_pairs(LINK/DA(zmin) if zmin<1.6 else LINK/DA(np.expm1(a+w+m)),output_type='ndarray')
            if len(p)==0:return p
            u,v=s[p[:,0]],s[p[:,1]];zz=(z[u]+z[v])/2
            dv=299792*np.abs(z[u]-z[v])/(1+zz);sep=2*np.arcsin(np.linalg.norm(X[u]-X[v],axis=1)/2)
            lim=np.where(q[u]&q[v]&(zz>0.5),2000,600)
            ok=(dv<=lim)&(sep*DA(zz)<=LINK)&(np.minimum(lz[u],lz[v])<a+w)
            return np.c_[u[ok],v[ok]]
        from concurrent.futures import ThreadPoolExecutor as T
        with T(4) as ex: return np.concatenate(list(ex.map(one,range(0,105))))
    p=shells(50.0); p=np.unique(np.sort(p,1),axis=0); print('links',len(p))
    sep=2*np.arcsin(np.linalg.norm(X[p[:,0]]-X[p[:,1]],axis=1)/2)*206265
    n=len(P)
    # dedupe <1.0"
    dup=p[sep<1.0]; c,l=connected_components(coo_matrix((np.ones(len(dup)),(dup[:,0],dup[:,1])),shape=(n,n)),directed=False)
    c2,g=connected_components(coo_matrix((np.ones(len(p)),(p[:,0],p[:,1])),shape=(n,n)),directed=False)
    P['obj']=l;P['g']=g
    nobj=P[np.isin(g,g[p[:,0]])].groupby('g')['obj'].nunique()
    G=P[P.g.isin(nobj[nobj>=3].index)].copy(); print('groups>=3 distinct',(nobj>=3).sum(),'pairs',(nobj==2).sum(),'members',len(G))
    G.to_pickle('groups.pkl'); P.to_pickle('P.pkl'); np.save('links.npy',p)
