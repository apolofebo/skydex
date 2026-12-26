import requests,json,concurrent.futures as cf
from pathlib import Path
url='https://astroarchive.noirlab.edu/api/adv_search/find/?limit=100000'
body={'outfields':['archive_filename','proposal','md5sum','dec_center','exposure','dateobs_center','ra_center','ifilter','depth','G-SEEING','AIRMASS'],'search':[['instrument','decam'],['obs_type','object'],['proc_type','instcal'],['prod_type','image'],['ra_center',165,190],['dec_center',-5,8],['exposure',35,2000]]}
from propagate import *
import json
if not Path('noir.json').exists():
 response=requests.post(url,json=body,timeout=180)
 response.raise_for_status()
 Path('noir.json').write_bytes(response.content)
raw=json.load(open('noir.json'))[1:]
assert len(raw)<100000
d=pd.DataFrame(raw).rename(columns={'ra_center':'ra','dec_center':'dec'})
print(len(d),flush=True)
d['mjd']=pd.to_datetime(d.dateobs_center,format='mixed',utc=True).map(lambda t:t.timestamp()/86400.0+40587)
d['date']=d.dateobs_center.str[:10]
d['band']=d.ifilter.str.split().str[0]
d['key']=d.archive_filename.str.split('/').str[-1].str[:17]
d=d[d.mjd.notna()&(d.mjd<61800)]
d['sep']=norm(axes(d.ra,d.dec)[0]-geocenter(d.mjd.to_numpy()))*sec
e=d[d.sep<4100].copy().sort_values('mjd')
print('filtered',len(e),len(set(e.key)),flush=True)
e['pta'],e['ptd']=ang(obs(e.mjd.values,'W84'))
e.to_csv('pointings.csv',index=False)
print(e.groupby(['date','band']).agg({'key':'size','exposure':'median','depth':'mean','sep':'min'}).round(2).to_string())
d=e[[k for k in e.columns if not k.startswith("file:")]]
x=d[d.key.str.startswith('c4d_')].sort_values('archive_filename').drop_duplicates('key',keep='last').sort_values('mjd')
print(len(x),flush=True)
r=x[(x.proposal=='2017A-0367')]; g=x[(x.proposal=='2014A-0608')]
y=x[~x.index.isin(pd.concat([r,g]).index)].sort_values('exposure',ascending=False)
df=pd.concat([r,g,y])
df.to_csv('new_selection.csv',index=False)
