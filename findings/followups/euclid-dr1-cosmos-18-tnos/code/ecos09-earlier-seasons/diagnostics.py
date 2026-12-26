"""Offline statistics for two fixed paths in the DECam and PS1 images."""
import numpy as np,pandas as pd
def mad(x):return 1.4826*np.nanmedian(abs(x-np.nanmedian(x)))
def scale(v):return (v-np.nanmedian(v[1:]))/mad(v[1:])
def contributions(x,w,limit=4,clip=2):
 ok=np.isfinite(x)&(np.abs(x)<=limit)
 return w[:,None]*np.clip(np.where(ok,x,0),-clip,clip),w[:,None]**2*ok
def permute(days,aa,bb,observed):
 rng=np.random.default_rng(20261226);u,v=np.unique(days,return_inverse=True)
 z=rng.integers(1,aa.shape[1],size=(len(u),20000));i=np.arange(len(u))[:,None]
 draws=np.array([g.T for g in (pd.DataFrame(a).groupby(v).sum().to_numpy().T for a in [aa,bb])])
 trial=draws[0][i,z].sum(axis=0)/np.sqrt(draws[1][i,z].sum(axis=0))
 return np.sum(trial>=observed)
def summarize(d,alt,nom,static):
 rows=[];groups={}
 for name in ['archive','winter','middle','late','last']:
  groups[name]=d.season==name
 groups['early']=d.season.isin(['archive','winter'])
 groups['broad']=groups['early']&d.band.isin(['g','r','i','z'])
 groups['gri']=groups['early']&d.band.isin(['g','r','i'])
 for b in ['g','r','i']:groups['winter '+b]=groups['winter']&(d.band==b)
 for b in ['g','r','i','z','N708','N540']:groups['early '+b]=groups['early']&(d.band==b)
 for y in sorted(set(d.loc[groups['archive'],'date'].str[:4])):groups[y]=d.date.str.startswith(y)
 for date in sorted(set(d.loc[groups['winter'],'date'])):groups[date]=d.date==date
 for path,x in [('candidate',alt),('original',nom)]:
  for name,choose in groups.items():
   modes=['base']
   if name in ['early','winter','archive']:modes+=['equal','clip3','cap1','hsc2','legacy2']
   for mode in modes:
    idx=choose.to_numpy().copy()
    if mode in ['hsc2','legacy2']:
     k='hsc-dr3'if mode=='hsc2'else'ls-dr10';p='alt'if path=='candidate'else'nom'
     y=static[(static.survey==k)&(static.path==p)]
     idx &= d.key.isin(y[abs(y.z)<2].key).values
    g=d[idx]
    if not len(g):continue
    w=g.w.to_numpy()
    if mode=='equal':w=np.ones_like(w)
    if mode=='cap1':w=np.minimum(1,w)
    aa,bb=contributions(x[idx],w,4,3 if mode=='clip3'else 2)
    den=np.sqrt(bb.sum(axis=0))
    y=np.divide(aa.sum(axis=0),den,out=np.full_like(den,np.nan),where=den>0)
    r=scale(y);days=g.date.to_numpy()
    pos=(pd.Series(aa[:,0]).groupby(days).sum()>0).sum()
    count=-1
    if mode=='base' and name in ['winter','early','archive']:count=permute(days,aa,bb,y[0])
    rows.append(dict(group=name,mode=mode,path=path,images=len(g),dates=len(np.unique(days)),positive=pos,score=r[0],valid_controls=np.isfinite(r[1:]).sum(),exceed=(r[1:]>=r[0]).sum(),draws_ge=count,unmasked=int(sum(bb[:,0]>0)),sensitivity=np.linalg.norm(w)))
 return pd.DataFrame(rows)
def paired_checks(d):
 rows=[]
 for mode in ['residual','raw','sky']:
  for tag in ['alt','nom']:
   q=d[(d['mode']==mode)&(d.path==tag)]
   groups=[('all',q),('January',q[q.date<'2024-02']),*list(q.groupby('date')),*list(q.groupby('band'))]
   for k in q.date.unique():groups.append(('omit '+k,q[q.date!=k]))
   for name,g in groups:
    v=g.filter(regex='^r[0-9]').to_numpy().sum(axis=0)
    gain=g.gain.sum();z=scale(v)
    rows.append(dict(group=name,path=tag,mode=mode,images=g.on.sum(),score=z[0],exceed=np.sum(z[1:]>=z[0]),amplitude=v[0]/gain,scatter=mad(v[1:])/gain,expected=np.sqrt(gain)))
 return pd.DataFrame(rows)
def summary_pan(d,vals):
 g=d[d.status=='used'];w=g.w.to_numpy()
 records=[]
 for path,x in zip(['candidate','original'],np.array_split(vals,2)):
  a,b=contributions(x,w)
  s=scale(a.sum(axis=0)/np.sqrt(b.sum(axis=0)))
  records.append(dict(images=len(g),nights=g.date.nunique(),path=path,score=s[0],exceed=(s[1:]>=s[0]).sum(),sensitivity=np.linalg.norm(w)))
 return pd.DataFrame(records)
def load_d():
 d=pd.read_csv('frames.csv')
 return d,*[pd.concat([pd.read_csv(f'{k}{i}.csv')for i in range(2)],ignore_index=True).to_numpy()/1000 for k in ['alt','nom']],pd.read_csv('background.csv')
def allchecks(verify=False):
 d,alt,nom,s=load_d()
 a=summarize(d,alt,nom,s)
 p=paired_checks(pd.read_csv('paired.csv'))
 ps=summary_pan(pd.read_csv('pansurvey.csv'),pd.read_csv('panvalues.csv').to_numpy()/1000)
 for x,file in [(a,'checks.csv'),(p,'differences.csv'),(ps,'panchecks.csv'),(contrast(pd.read_csv('paired.csv')),'contrasts.csv'),(jackknife(d,alt,nom),'omissions.csv')]:
  if verify:pd.testing.assert_frame_equal(x,pd.read_csv(file),check_dtype=False,atol=1e-5,rtol=1e-6)
  else:x.to_csv(file,index=False)
 print(a[(a.group.isin(['archive','early','winter','late','last','middle','broad']))&(a['mode']=='base')].round(3).to_string(index=False))
 print(p[(p['mode']=='residual')&(p.group=='all')].round(3).to_string(index=False))
 print(ps.round(3).to_string(index=False))
def contrast(d):
 rows=[]
 for mode in ['residual','raw','sky']:
  for key,val in [('winter',d),('January',d[d.date<'2024-02']),('February',d[d.date>'2024-02'])]:
   v=[]
   for tag in ['alt','nom']:
    g=val[(val['mode']==mode)&(val.path==tag)]
    v.append(g.filter(regex='^r[0-9]').sum().to_numpy()/g.gain.sum())
   delta=v[0]-v[1];z=scale(delta)
   rows.append(dict(interval=key,mode=mode,difference=delta[0],scatter=mad(delta[1:]),score=z[0],exceed=sum(z[1:]>=z[0])))
 return pd.DataFrame(rows)
def jackknife(d,alt,nom):
 rows=[]
 for label,k in [('early',d.date<'2024-10'),('winter',d.season=='winter'),('archive',d.season=='archive')]:
  for leave in sorted(d[k].date.unique()):
   sel=k&(d.date!=leave);w=d[sel].w.to_numpy()
   for p,x in [('candidate',alt),('original',nom)]:
    a,b=contributions(x[sel],w)
    z=scale(a.sum(axis=0)/np.sqrt(b.sum(axis=0)))
    rows.append(dict(interval=label,omitted=leave,path=p,count=len(w),score=z[0],exceed=sum(z[1:]>=z[0])))
 return pd.DataFrame(rows)
