"""two independent counts of real flares among the published ones: pixels only, and light curve only"""
import numpy as np, pandas as pd, sys
o=pd.read_parquet('loc/pf_real.parquet').set_index('id'); s=pd.read_parquet('pstars.parquet').set_index('kic'); r=pd.read_parquet('reinhold.parquet').set_index('KIC'); s['Rvar']=r['Rvar6h'].reindex(s.index)
def load(f):
    d=pd.read_parquet(f'loc/{f}.parquet'); I=np.full((len(d),12,3),np.nan)
    for i,x in enumerate(d.inj):
        x=np.array(x,float).reshape(-1,3); I[i,:len(x)]=x
    d['c']=np.minimum(d.cP,d.cO); ci=np.fmin(I[:,:,0],I[:,:,1]); d['TC']=d.c-d.c1; ti=ci-I[:,:,2]
    n=np.isfinite(ci).sum(1); d['p']=(1+(ci>=d.c.values[:,None]).sum(1))/(1+n)
    # planted p, leave one out
    P=np.full(ci.shape,np.nan)
    for j in range(12):
        x=ci[:,j]; q=np.delete(ci,j,1); P[:,j]=np.where(np.isfinite(x),(1+(q>=x[:,None]).sum(1))/(1+np.isfinite(q).sum(1)),np.nan)
    R=np.full((len(d),64),np.nan)
    for i,x in enumerate(o.res.reindex(d.index)):
        if x is not None and not np.isscalar(x): R[i]=x
    R=R/np.nanmax(R[:,24:26],1)[:,None]; d['dec']=np.where(np.isfinite(R[:,26:29]).all(1),R[:,26:29].sum(1),np.nan)
    for c in ('Prot','Teff','Rvar'): d[c]=s[c].reindex(d.kic).values
    d['amax']=np.maximum(d.snr0,d.snr1)
    return d,P,ci,ti,R
if __name__=='__main__':
    for f in sys.argv[1:]:
        d,P,ci,ti,R=load(f); u=np.nanmean(P>0.5)
        g1=(d.p>=0.25)&(d.TC<0); g2=(d.p<0.1)&(d.TC>0); a1=np.nanmean(d.dec[g1]); a2=np.nanmean(d.dec[g2])
        print('==',f,'sure star-like',g1.sum(),'on',d.kic[g1].nunique(),' sure one-pixel',g2.sum(),'on',d.kic[g2].nunique(),' tails %.3f %.3f'%(a1,a2))
        def rep(lab,m):
            x=d[m]; n=len(x); 
            if n<5: return
            k=(x.p>0.5).sum(); ft=(np.nanmean(x.dec)-a2)/(a1-a2); et=np.nanstd(x.dec)/np.sqrt(n)/(a1-a2)
            print(f'{lab:22s} n {n:5d} pixels {k/u:5.0f}+-{np.sqrt(k)/u:3.0f} ({k/u/n:.2f})  tail {ft*n:5.0f}+-{et*n:3.0f} ({ft:.2f})   p hist',np.histogram(x.p,bins=[0,.08,.2,.35,.5,.65,.8,1.01])[0])
        rep('all',d.p>0)
        for lo,hi in ((0,.1),(.1,.2),(.2,.3),(.3,.5),(.5,1),(1,100)): rep(f'Rvar {lo}-{hi}',d.Rvar.between(lo,hi))
        rep('no Rvar',d.Rvar.isna())
        for lo,hi in ((0,8),(8,12),(12,20),(20,40),(40,1e9)): rep(f'brighter reading S/N {lo}-{hi:g}',(d.amax>=lo)&(d.amax<hi))
        k=d.kic.map(d.kic.value_counts()); rep('stars with 1',k==1); rep('stars with 2',k==2); rep('stars with 3+',k>=3)
