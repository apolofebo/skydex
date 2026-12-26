from orbit import *
x=pd.read_csv('step3.csv');g=pd.read_parquet('visit3.parquet')
f=g.iloc[list(map(int,x[x.n==0].ids.iloc[0].split(',')))].sort_values('mjd').reset_index(drop=True)
print(f[['file','ra_psf','dec_psf','det_significance','ab']])
print(f.epoch.values)
f['new']=f.file.copy()
f['file']=f.file.map(lambda s:next((k for k in d.file if s[:25]==k[:25]),None))
print(f.file)
if f.file.notna().all():
 for m in [0,-4,4]:
  p,res=fit(pd.concat([d.iloc[:4],f]),m);print(p,elements(p),np.sqrt(np.mean(res*res)))
f.to_csv('alt.csv',index=False)
