"""Secondary check on six exposures spanning UTC midnight. All 2015 exposures omitted from prediction."""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from dynamics import *
from pixels import *
d=pd.read_csv('complete.csv');q=pd.read_csv('rubin.csv')
train=d[d.used & (d.date>'2017')]
x,r,j=fit(pd.concat([q,train]),seeds()['2026EK137'],sig=.1)
k=d[d.date.isin(['2015-04-11','2015-04-12'])]
u,e,n=axes(k.pred_ra.values,k.pred_dec.values)
pred=calc(x,k.tdb.values,k[['ox','oy','oz']].values)
de=np.c_[((pred-u)*e).sum(1),((pred-u)*n).sum(1)]*sec
a=np.arange(-10,11)*1.8
grid=np.array([[0,0]]+[(i,j) for i in a for j in a if np.hypot(i,j)>3.5])
table=[];out=[]
for o,r in zip(de,k.itertuples()):
 t=np.load('det/'+r.file+'.npz')
 im=t['stamp'];uv=project(r,grid+o)+len(im)//2
 y=scores(im,uv,t['tpl'],np.zeros_like(im))[0];z=(y-np.nanmedian(y[1:]))/mad(y[1:])
 out.append(z)
 table.append([r.file,r.band,r.score,z[0],o[0],o[1],np.hypot(r.east-o[0],r.north-o[1]),r.used])
f=pd.DataFrame(table,columns='file filter frozen_score revised_score shift_east shift_north revised_offset frozen_pass'.split())
print(f.to_string(index=False))
f.to_csv('april.csv',index=False)
y=np.nanmedian(out,axis=0)
print('median over six exposures',y[0],'>= center',sum(y[1:]>=y[0]),'of',sum(np.isfinite(y[1:])),'maximum control',np.nanmax(y[1:]))
