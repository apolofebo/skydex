"""corrected superflare rates: paper's numbers times the share of real flares, by two independent counts"""
import sys,io,contextlib; sys.path.insert(0,'.')
import numpy as np, pandas as pd
with contextlib.redirect_stdout(io.StringIO()): exec(open('./two_template_share.py').read())
s=pd.read_parquet('pstars2.parquet'); 
for c in ('rc','R6'): d[c]=s[c].reindex(d.kic).values
d['Teff']=s.Teff.reindex(d.kic).values; d['Prot']=s.Prot.reindex(d.kic).values; d['rv']=np.where(np.isfinite(d.R6),d.R6,d.rc)
rngb=np.random.default_rng(11); tail=np.nanmean(np.where(np.isfinite(Z[:,26:29]).all(1)[:,None],Z[:,26:29],np.nan),1)*3/np.nanmax(Z[:,24:26],1); d['tl']=tail
g1=(d.p>=0.25)&(d.TC<0); g2=(d.p<0.1)&(d.TC>0); a1,a2=np.nanmean(d.tl[g1]),np.nanmean(d.tl[g2])
def share(x):
    H=hist(x.p.values,x.TC.values); L=np.array([(H*np.log(q*E+(1-q)*Hf+1e-12)).sum() for q in F]); fp=F[L.argmax()]; ft=(np.nanmean(x.tl)-a2)/(a1-a2); return fp,ft
def boot(x,n=200):
    B=np.array([share(x.iloc[rngb.integers(len(x),size=len(x))]) for _ in range(n)]); return B.std(0)
nk=d.kic.map(d.kic.value_counts())
hi=d.E>=1e34; sun=d.Teff.between(5500,6000)&(d.rv<0.3); p2=d.Prot.between(20,30)
def rep(lab,m,rate=None):
    x=d[m]; (fp,ft),(ep,et)=share(x),boot(x); t=f'{lab:46s} n={len(x):5d} stars={x.kic.nunique():5d}  share real: pixels {fp:.3f}+-{ep:.3f}  fading {ft:.3f}+-{et:.3f}'
    w=np.average([fp,ft],weights=[1/ep**2,1/et**2]) if ep>0 else ft; 
    if rate: t+=f'  | paper {rate*1e3:.2f}e-3/yr -> {rate/0.8*fp*1e3:.2f}, {rate/0.8*ft*1e3:.2f} e-3/yr = once per {0.8/rate/fp:.0f}, {0.8/rate/max(ft,1e-3):.0f} yr'
    print(t); return fp,ft
if __name__=='__main__':
    rep('all',d.p>=0); rep('1e34-1e35 erg',hi&(d.E<1e35),8.63e-3); rep('above 1e35',d.E>=1e35,3.9e-4)
    rep('5500-6000 K, variability<0.3%',sun); rep('  same, 1e34-1e35',sun&hi&(d.E<1e35),9.31e-3); rep('  same, rotation 20-30 d',sun&p2); rep('  same, 20-30 d, 1e34-1e35',sun&p2&hi&(d.E<1e35),7.70e-3)
    rep('stars with one published flare',nk==1); rep('stars with two',nk==2); rep('stars with three or more',nk>=3); rep('one or two, 1e34-1e35',(nk<=2)&hi&(d.E<1e35)); rep('unknown rotation',d.Prot==0); rep('known rotation',d.Prot>0); rep('unknown rotation, variability<0.3%',(d.Prot==0)&(d.rv<0.3))
    print('light-curve proven flares (third reading above 3 sigma)',int((z3>3).sum()),'on',d.kic[z3>3].nunique(),'stars; expected by noise',int((z3<-3).sum()))
