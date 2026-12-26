"""Gaia DR4 binary share for every star of the paper: stars with sure real flares, stars with only one-pixel flares, stars without any"""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd, glob, io, contextlib
from est import load
with contextlib.redirect_stdout(io.StringIO()): d,P,ci,ti,R=load('pf_star')
s=pd.read_parquet('pstars.parquet').set_index('kic'); s2=pd.read_parquet('pstars2.parquet'); ids=pd.read_parquet('g4/ids.parquet'); print('ids',ids.columns.tolist(),len(ids))
orb=pd.concat([pd.read_parquet(f) for f in glob.glob('g4/orb_*.parquet')]); acc=pd.concat([pd.read_parquet(f) for f in glob.glob('g4/acc_*.parquet')]); gs=pd.concat([pd.read_parquet(f) for f in glob.glob('g4/gs_*.parquet')]).drop_duplicates('source_id').set_index('source_id'); print('orbits',len(orb),orb.source_id.nunique(),' accelerations',len(acc),acc.source_id.nunique(),' sources',len(gs))
k=[c for c in ids if 'dr4' in c.lower()][0]; k3=[c for c in ids if 'dr3' in c.lower()][0]; m=ids.drop_duplicates(k3).set_index(k3)[k]; s['g4']=m.reindex(s.gdr3).values; print('stars with a DR4 id',s.g4.notna().sum())
s['orb']=s.g4.isin(orb.source_id); s['acc']=s.g4.isin(acc.source_id); s['nss']=s.orb|s.acc; s['G']=gs.phot_g_mean_mag.reindex(s.g4).values; s['ruwe']=gs.ruwe.reindex(s.g4).values; s['plx']=gs.parallax.reindex(s.g4).values
real=(d.p>=.25)&(d.TC<0); one=(d.p<.1)&(d.TC>0); n=d.groupby('kic').size(); nr=d[real].groupby('kic').size(); no=d[one].groupby('kic').size()
s['n']=n.reindex(s.index).fillna(0); s['nr']=nr.reindex(s.index).fillna(0); s['no']=no.reindex(s.index).fillna(0)
s['grp']=np.where(s.n==0,'no flare',np.where(s.nr>0,'real flare',np.where(s.no==s.n,'only one-pixel','unclear')))
def tab(q,lab):
    print(lab); 
    for g,v in q.groupby('grp'): print('   %-15s stars %6d  binary in DR4 %4d = %.1f%% +- %.1f  (orbit %.1f%%, acceleration %.1f%%)  median G %.2f'%(g,len(v),v.nss.sum(),100*v.nss.mean(),100*np.sqrt(v.nss.mean()*(1-v.nss.mean())/len(v)),100*v.orb.mean(),100*v.acc.mean(),v.G.median()))
tab(s,'all'); 
# control for brightness and distance: weight the others to the real-flare stars in G and parallax cells
q=s.dropna(subset=['G','plx']).copy(); q['gb']=np.digitize(q.G,[12,13,13.5,14,14.5,15,15.5,16]); q['pb']=np.digitize(q.plx,[.5,.8,1.1,1.5,2,3,5]); q['cell']=q.gb*10+q.pb; r=q[q.grp=='real flare']; w=r.groupby('cell').size()
for g in ('no flare','only one-pixel'):
    v=q[q.grp==g]; mu=v.groupby('cell').nss.mean(); nn=v.groupby('cell').size(); c=w.index.intersection(mu.index); e=(w[c]*mu[c]).sum()/w[c].sum(); print('   %s, weighted to the brightness and distance of the real-flare stars: %.1f%%'%(g,100*e))
print('   real flares: ',r.nss.mean().round(4),len(r))
for lab,z in (('three or more real flares',s.nr>=3),('one or two real flares',(s.nr>0)&(s.nr<3))): v=s[z]; print('  ',lab,len(v),'binary %.1f%%'%(100*v.nss.mean()))
sun=s[(s.Teff>5500)&(s.Teff<6000)&(s2.rvar.reindex(s.index)<0.3)]; tab(sun,'5500-6000 K and variability below 0.3%')
from scipy.stats import fisher_exact
def fe(a,b): return fisher_exact([[a.nss.sum(),(~a.nss).sum()],[b.nss.sum(),(~b.nss).sum()]])
print('real against none: odds %.2f p %.1e'%fe(s[s.grp=='real flare'],s[s.grp=='no flare'])); print('one-pixel against none: odds %.2f p %.2f'%fe(s[s.grp=='only one-pixel'],s[s.grp=='no flare']))
print('RUWE (DR4) above 1.4:',s.groupby('grp').ruwe.apply(lambda v:(v>1.4).sum()/v.notna().sum()).round(4).to_dict())
s.to_parquet('allbin.parquet')
