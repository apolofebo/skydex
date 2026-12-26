from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
import orbit as o
from orbit import np,pd
q=o.q
g=q.label
masks={'2016':g=='H359706','2019':g=='H360027','2026':g=='DY92','2017':g.str.startswith('raw17'),'2024':g.str.startswith('raw24'),'diff17':g.str.startswith('dif17'),'diff24':g.str.startswith('dif24'),'2014':g.str.startswith('test')}
def rms(x):return np.sqrt(np.mean((x*x).sum(1)))
def run(write):
 rows=[];vectors=[]
 for model in ['2016 2019 2026','2016 2026','2019 2026','2017 2024 2026','2017 2026','2024 2026','diff17 diff24 2026','2016 2017 2019 2024 2026']:
  mask=np.any([masks[k] for k in model.split()],0)
  for err in [.1,.2,.35]:
   v=o.solve(mask,np.where(masks['2026'],.1,np.where(q.site=='T09',.2,err)))
   r=o.res(v)
   rows.append([model,err,*[rms(r[m]) for m in masks.values()],*o.elements(v).values()])
   if err==.20:
    for id,(e,n) in enumerate(r):
     vectors.append([model,g[id],q.mjd[id],mask[id],e,n])
 x=pd.DataFrame(rows,columns=['model','per_axis',*masks.keys(),*o.elements(v)])
 u=pd.DataFrame(vectors,columns='model tag mjd used east north'.split())
 if write:
  x.to_csv('fits.csv',index=False,float_format='%.11g')
  u.to_csv('residuals.csv',index=False,float_format='%.10g')
 print(x[x.per_axis==.2].iloc[:,:11].round(4).to_string(index=False))
 return x,u
if __name__=='__main__':run(True)
