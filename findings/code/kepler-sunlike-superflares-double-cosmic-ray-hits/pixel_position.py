"""Where in the pixels is the flare? The extra light in the brightest three readings is compared with the star's own image, allowed to shift."""
import numpy as np,pandas as pd,io,gzip,sys,warnings;warnings.filterwarnings('ignore')
from concurrent.futures import ThreadPoolExecutor as TP
import urllib.request as U
from astropy.io import fits
Q={0:['2009131105131'],1:['2009166043257'],2:['2009259160929'],3:['2009350155506'],4:['2010078095331','2010009091648'],5:['2010174085026'],6:['2010265121752'],7:['2010355172524'],8:['2011073133259'],9:['2011177032512'],10:['2011271113734'],11:['2012004120508'],12:['2012088054726'],13:['2012179063303'],14:['2012277125453'],15:['2013011073258'],16:['2013098041711'],17:['2013131215648']}
def get(k,q):
    for s in Q[int(q)]:
        u=f'https://stpubdata.s3.us-east-1.amazonaws.com/kepler/public/target_pixel_files/{int(k):09d}'[:-5]+f'/{int(k):09d}/kplr{int(k):09d}-{s}_lpd-targ.fits.gz'
        for i in range(3):
            try:return gzip.decompress(U.urlopen(u,timeout=60).read())
            except Exception as e:
                if '404' in str(e):break
    return None
def one(a):
    k,q,cad,bpc,sg=a;b=get(k,q)
    if b is None:return [np.nan]*10
    h=fits.open(io.BytesIO(b));d=h[1].data;c=d['CADENCENO'];F=d['FLUX'].astype(float);R=d['COSMIC_RAYS'].astype(float);F=F+np.nan_to_num(R);er=d['FLUX_ERR'].astype(float)
    on=(c>=bpc)&(c<bpc+3);of=(np.abs(c-bpc-1)<=16)&~((c>=bpc-2)&(c<=bpc+8));good=np.isfinite(F).any((1,2));on&=good;of&=good
    if on.sum()<2 or of.sum()<8:return [np.nan]*10
    S=np.nanmean(F[of],0);x=c[of]-bpc-1.;A=np.c_[np.ones(of.sum()),x];Y=np.nan_to_num(F[of]).reshape(of.sum(),-1);co=np.linalg.lstsq(A,Y,rcond=None)[0];pred=(np.c_[np.ones(on.sum()),c[on]-bpc-1.]@co)
    D=(np.nan_to_num(F[on]).reshape(on.sum(),-1)-pred).sum(0).reshape(S.shape)*sg;rs=(Y-A@co).std(0).reshape(S.shape);e=np.sqrt(on.sum())*np.maximum(np.nan_to_num(rs),np.nanmean(er[of],0)*.7)
    m=np.isfinite(S)&np.isfinite(e)&(e>0);S0=np.where(np.isfinite(S),S,0)
    gy,gx=np.gradient(S0);gx2=np.gradient(gx,axis=1);gy2=np.gradient(gy,axis=0)
    e=np.sqrt(e**2+(.05*np.abs(D))**2)
    M=np.c_[S0[m],-gx[m],-gy[m]]/e[m][:,None];y=D[m]/e[m];C=np.linalg.inv(M.T@M+1e-12*np.eye(3));p=C@(M.T@y);c2=((y-M@p)**2).sum()
    a0=(S0[m]/e[m]@y)/((S0[m]/e[m])**2).sum();c0=((y-a0*S0[m]/e[m])**2).sum();dx,dy=p[1]/p[0],p[2]/p[0];ex,ey=np.sqrt(C[1,1])/abs(p[0]),np.sqrt(C[2,2])/abs(p[0])
    f=np.sort((D/np.nansum(np.where(m,D,0)))[m])[::-1]
    return [dx*3.98,ex*3.98,dy*3.98,ey*3.98,p[0]/np.sqrt(C[0,0]),c0,c2,m.sum(),f[0],np.sort(S0[m])[-1]/S0[m].sum()]
COL=['px','epx','py','epy','psn','pc0','pc2','np','top','stop']
def run(x,n=16):
    a=list(zip(x.kic,x.quarter,x.cad+(x.bp-28),x.cad+(x.bp-28),x.sign))
    with TP(n) as p:r=list(p.map(one,a))
    r=pd.DataFrame(r,columns=COL,index=x.index);return x.join(r)
if __name__=='__main__':
    x=pd.read_parquet('K1w.parquet');x=x[x.ok&(x.sign>0)&x.E.between(1e34,1e36)&(x.rv<.3)&x['pub']]
    y=run(x);y['off']=np.hypot(y.px,y.py);y['eoff']=np.hypot(y.epx,y.epy)/1.4;y.to_parquet('pix1.parquet')
    print(y[['kic','quarter','E','fsnr','fade','on','pos','epos','off','eoff','psn','pc0','pc2','np','top','stop','two']].sort_values('fsnr').round(2).to_string())
