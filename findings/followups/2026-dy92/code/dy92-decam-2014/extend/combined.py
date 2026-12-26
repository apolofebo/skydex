from geometry import *
orig=pd.read_csv('../observations.csv')
m=orig[orig.label.isin(['H359706','H360027','DY92'])].iloc[:,:6].copy()
x=pd.read_csv('../measured.csv').sort_values('mjd')
z=x[x.band.eq('VR')&x.date.str[:4].isin(['2017','2024'])]
strict=z[(z.z>5)&(z.snr_proxy>5)&z.width.between(.70,1.30)&(z.offset<.80)&(z.key!='c4d_170323_052704')]
print(strict[['key','offset']])
rows=[]
for r in strict.itertuples():rows.append([r.mjd,'W84','raw'+r.key[4:10],r.ra_fit,r.dec_fit,'VR'])
for y in ('2017','2024'):
 a=pd.read_csv('../static_'+y+'.csv')
 for r in a[a.frame==a.position].itertuples():
  t=z[z.key==r.frame].iloc[0]
  rows.append([t.mjd,'W84','dif'+r.frame[4:],t.ra+r.east/3600/np.cos(np.radians(t.dec)),t.dec+r.north/3600,'VR'])
for r in x[x.date.str.startswith('2014-03')].itertuples():
 rows.append([r.mjd,'W84','test'+r.key[4:],r.ra,r.dec,r.band])
d=pd.concat([m,pd.DataFrame(rows,columns=m.columns)],ignore_index=True)
prepare(d)
