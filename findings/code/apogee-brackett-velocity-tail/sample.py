"""Rebuild the VizieR cuts. Optionally check the ESA TAP pilot using exported CSV."""
import sys,io
from pathlib import Path
import numpy as np,pandas as pd,requests
H=Path(__file__).resolve().parent
def cat(direction):
 cols='APOGEE,RAJ2000,DEJ2000,HRV,s_HRV,e_HRV,TeffRV,loggRV,FlRV,GaiaEDR3,plx,e_plx,pmRA,e_pmRA,pmDE,e_pmDE,RV,e_RV,Gmag,BPmag,RPmag,Hmag,rgeo,b_rgeo,B_rgeo,rpgeo,Tel,FWHM,FWHMCC,[Fe/H]RV,SNR,Nvis,StarFlag,ASPCAPFLAG,Field,Survey'
 q={'-source':'III/286/catalog','-out':cols,'-out.max':1000000,'HRV':direction+'250'}
 name='fullpos.tsv' if direction=='>' else 'fullneg.tsv'
 if len(sys.argv)>2:
  data=(Path(sys.argv[2])/name).read_bytes()
 else:
  for server in ('vizier.cfa.harvard.edu','vizier.cds.unistra.fr'):
   try:
    r=requests.get('https://'+server+'/viz-bin/asu-tsv',params=q,timeout=75)
    r.raise_for_status(); data=r.content
    if b'APOGEE' in data[:15000] and len(data)>800000: break
   except requests.RequestException:pass
  else:raise RuntimeError('VizieR unavailable. See README for cached input option.')
 d=pd.read_csv(io.BytesIO(data),sep='\t',comment='#',dtype=str,na_filter=False).iloc[2:].copy()
 for k in d:
  d[k]=d[k].str.strip()
  if k not in ['APOGEE','GaiaEDR3','Field','Tel','Survey']:d[k]=pd.to_numeric(d[k],errors='coerce')
 return d
def choose(u):
 # Multiple fields can give the same ID. Preserve the actual original first-row choice
 # even if the archive server now returns the same matches in another order.
 x=pd.read_csv(H/'ties.csv')
 keys=list(x.columns)
 repeat=u.APOGEE.duplicated(keep=False)
 assert set(u.loc[repeat,'APOGEE'])==set(x.APOGEE)
 tied=u[repeat].merge(x,on=keys,how='inner',validate='many_to_one')
 assert len(tied)==len(x)
 return pd.concat([u[~repeat],tied],ignore_index=True).dropna(subset=['HRV'])
allrows=pd.concat([cat('>'),cat('<')],ignore_index=True)
a=choose(allrows)
assert len(a)==15460 and a.APOGEE.is_unique
assert set(map(tuple,a[['APOGEE','HRV','Field']].values))==set(map(tuple,choose(allrows.iloc[::-1])[['APOGEE','HRV','Field']].values))
t=pd.read_csv(H/'first.csv')
pilot=set(t[t.group=='pilot'].APOGEE)
if len(sys.argv)>1:
 g=a.merge(pd.read_csv(sys.argv[1],dtype={'source_id':str}),left_on='GaiaEDR3',right_on='source_id')
 sep=3600*np.hypot((g.RAJ2000-g.ra)*np.cos(np.radians(g.dec)),g.DEJ2000-g.dec)
 b=g[(abs(g.HRV)>600)&(sep<1)&(g.SNR>20)&(g.rv_expected_sig_to_noise>5)&(g.radial_velocity_error<10)]
 assert set(b.APOGEE)==pilot
hot=a[(a.TeffRV>=15000)&(a.SNR>20)&a.Tel.isin(['apo25m','lco25m'])&~a.APOGEE.isin(pilot)]
assert set(hot.loc[abs(hot.HRV)>600,'APOGEE'])==set(t[t.group=='test'].APOGEE)
assert set(hot.loc[abs(hot.HRV)<400,'APOGEE'])==set(t[t.group=='control'].APOGEE)
print('Sample verified',len(a),len(t))
