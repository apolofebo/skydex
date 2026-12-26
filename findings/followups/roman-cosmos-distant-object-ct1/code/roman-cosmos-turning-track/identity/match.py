import os,sys,glob
from full import *
root=Path('repo/findings/code').resolve()
from roman_orbit import fit, d as pair, A, O, T, predict,xyz,angle
def sky():
 w=[]
 for g in ['*live-rubin*/residuals.csv','*live-rubin*/rubin_obs.csv','euclid-dr1-cosmos-18-tnos/*epochs.csv']:
  for f in root.glob(g):
   m=pd.read_csv(f).rename(columns={'ra_deg':'ra','dec_deg':'dec','mjd_utc':'t','trkSub':'name'})
   m['source']=f.parent.name
   w.append(m)
 b=pd.concat(w,ignore_index=True)
 b=b[b.t>60500].copy()
 s=pd.read_csv('field.csv')
 s=s.loc[s.t>60500].copy()
 s['source']='ITF'
 df=pd.concat([b,s],ignore_index=True)
 print('ITF and published positions',len(df));return df
def search():
 c=sky()
 t=Time(c.t.values,format='mjd',scale='utc').tdb.mjd
 e=(eph[0,3].compute(t+2400000.5)+eph[3,399].compute(t+2400000.5)).T/au
 m=c.euclid_ssb_x_au.notna().to_numpy()
 e[m]=c.loc[m,['euclid_ssb_x_au','euclid_ssb_y_au','euclid_ssb_z_au']].to_numpy()
 obs=xyz(c.ra.to_numpy(),c.dec.to_numpy())
 j=np.ones(len(c))*np.inf;vr=j.copy()
 for r in np.arange(-4.5,4.51,.25):
  z,_=fit(pair,r);p=predict(z,A,O[0],t,e,T[0]);sep=norm(obs-p)*206264.8
  vr[sep<j]=r;j=np.minimum(j,sep)
 c['sep']=j;c['vr']=vr
 h=c.sort_values('sep').drop_duplicates(['source','name'])[['name','source','t','ra','dec','sep','vr']]
 print(h.groupby('source').first().round(3).to_string())
 h.to_csv('other_catalogs.csv',index=False)
 print('n',c.groupby('source').size())
if __name__=='__main__':search()
