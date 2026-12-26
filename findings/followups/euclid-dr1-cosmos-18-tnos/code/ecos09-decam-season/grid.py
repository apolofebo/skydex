"""Shifted-track responses, quality cuts, static coadds and completeness checks."""
from tests import *
from stationary import control
def efficiency(d):
 # Mean matched-filter response including fractional interpolation.
 out=[]
 exact=pd.read_csv('exact.csv').set_index('key')
 for r in d.itertuples():
  p=np.load('pix/'+r.key+'.npz');tpl=p['tpl'];mat=p['mat']
  filt=tpl-tpl.mean()
  h=fftconvolve(tpl,filt[::-1,::-1],mode='full')/(filt*filt).sum()
  j=exact.loc[r.key]
  shift=np.array([j.shift_east,j.shift_north])
  pc=np.array([r.pc0a*.4-r.pc1a*1.8,r.pc0d*.4-r.pc1d*1.8])
  rc=np.floor(pc/step)*step
  a,b=(pc-rc)/step
  pos=np.array([[0.,0.],[1.,0.],[0.,1.],[1.,1.]])*step+rc
  w=np.array([(1-a)*(1-b),a*(1-b),(1-a)*b,a*b])
  out.append(map_coordinates(h,20+((pos-shift)@mat).T[::-1],order=3)@w)
 return np.array(out)
def generate():
 d,q=data()
 h=control(d)
 h.to_csv('static.csv',index=False)
 d=d.merge(h[['key','static_z','flux']],how='left',on='key')
 d['sample']='aside'
 for tag,a,b in dates:d.loc[d.date.between(a,b),'sample']=tag
 d['gain']=efficiency(d)
 a,b=offsets();x=np.array([.4,0]);y=np.array([-1.8,0])
 r=project(d,q,x,y,a,b)
 for j,label in enumerate(['candidate','nominal']):
  d[label]=r[:,j,0]
  f=pd.DataFrame(np.rint(r[:,j,:]*1000).astype(int),columns=['p'+str(k)for k in range(len(a))]);f.insert(0,'key',d.key)
  for i,idx in enumerate(np.array_split(np.arange(len(f)),2)):
   f.iloc[idx].to_csv(label+str(i)+'.csv',index=False)
 d.to_csv('frames.csv',index=False)
 return d,r
def assess(d,r):
 scores=[];inject=[]
 for label in ['search','late','early','both','season','preceding','all']:
  m=d['sample']==label
  if label=='season':m=d['sample'].isin(['search','late'])
  if label=='both':m=d['sample'].isin(['late','early'])
  if label=='all':m=d['sample']!='aside'
  if label=='preceding':m=d['sample']=='aside'
  for mode in ['base','static','norm']:
   a=m&(d.bad<=.08)
   if mode=='static':a&=abs(d.static_z)<=2
   if not a.sum():continue
   g=d[a]
   q=r[a,1 if mode=='norm' else 0,:]
   y=sumz(q,g.w.to_numpy())
   z=stat(y)
   contrib=g.w*np.where(abs(q[:,0])<=4,np.clip(q[:,0],-2,2),0)
   nights=contrib.groupby(g.date).sum()
   scores.append(dict(sample=label,mode=mode,frames=a.sum(),nights=len(nights),positive=sum(nights>0),score=z[0],exceed=sum(z[1:]>=z[0]),halfwidth=mad(z[1:]),expected=np.linalg.norm(g.w)))
   if mode=='base':
    off=np.median(y[1:]);sc=mad(y[1:])
    for ratio in [0,.5,1,1.5,2]:
     v=q[:,1:]+ratio*(g.w*g.gain).to_numpy()[:,None]
     u=(sumz(v,g.w.to_numpy())-off)/sc
     inject.append(dict(sample=label,flux=ratio,count=len(u),median=np.median(u),low=np.quantile(u,.05),high=np.quantile(u,.95),above3=int(sum(u>=3)),above4=int(sum(u>=4)),above_obs=int(sum(u>=z[0]))))
 return pd.DataFrame(scores),pd.DataFrame(inject)
if __name__=='__main__':
 d,r=generate()
 s,g=assess(d,np.rint(r*1000)/1000)
 s.to_csv('checks.csv',index=False);g.to_csv('injections.csv',index=False)
 print(s.round(3).to_string(index=False));print(g.round(3).to_string(index=False))
