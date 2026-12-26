from analyze import *
cat=pd.read_csv('stars.csv')
rows=[]
holds=[]
codes=[]
(D/'pixels').mkdir(exist_ok=True)
for f in sorted(Path('.').glob('*.npz')):
 if f.stem.startswith('UK'):key=f.stem
 elif f.stem.startswith('frame'):key=('A' if '4107' in f.name else 'B')+f.name[6]
 else:continue
 p,t,dxy,dp,normal,idx,refs,rot,yr=prepare(f,cat,m)
 df=pd.DataFrame(dict(template=p.ravel(),target=t.ravel()))
 df.to_csv(D/'pixels'/f'{key}.csv',index=False,float_format='%.13g')
 rows.append([key,f.stem,yr,len(t),*rot.ravel(),*dxy.ravel()])
 codes.extend([[key,j,role] for role,indices in [('template',refs),('holdout',idx)] for j in indices])
print('extracted',len(rows),flush=True)
z=pd.DataFrame(rows,columns='key image yr n r00 r01 r10 r11 x1 y1 x2 y2'.split())
z.to_csv(D/'frames.csv',index=False)
pd.DataFrame(codes,columns=['key','star','role']).to_csv(D/'roles.csv',index=False)
pd.DataFrame([fitrow(f) for f in z.itertuples()]).to_csv(D/'results.csv',index=False,float_format='%.11g')
pd.DataFrame([r for f in z.itertuples() for r in scaled(f)]).to_csv(D/'source_fraction.csv',index=False,float_format='%.10g')
for f in z.itertuples():
 p,t,dxy,dp,normal,idx,refs,rot,yr=prepare(f.image+'.npz',cat,m)
 fac,t,rot=fitdata(f)
 for j,a in zip(idx,normal):
  holds.append([f.key,j,*injection(fac,a)])
 print('tested',f.key,len(idx),flush=True)
d=pd.DataFrame(holds,columns=['key','star','alone','null','fake03','fake11'])
d.to_csv(D/'injections.csv',index=False,float_format='%.11g')
print(clean_control_table(d).round(4))
