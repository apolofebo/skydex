import pandas as pd,numpy as np
a=pd.read_csv('pairs.csv');m=pd.read_csv('tracks.csv',dtype={'tag':str,'site':str});d=pd.read_csv('bodies.csv')
x=a.join(m,on='track').join(d[['name','cat','a','e','inc']],on='body')
x['sep']=np.hypot(x.east,x.north)
x['dv']=np.hypot(x.v-x.pv,x.w-x.pw)
x=x.sort_values('sep')
x.to_csv('result.csv',index=False)
import pandas as pd,numpy as np,gzip
from pathlib import Path
a=pd.read_csv('result.csv',dtype={'tag':str,'site':str})
a=a[(a.obsok)&(a.sep<550)&(a.h*a.dv<1.4)&(a.t<60500)&(a.name.str.match('202[56]'))&(a.dist>18)&(a.mag>15)].drop_duplicates('track')
a.to_csv('short.csv',index=False)
print('Shortlisted',len(a),'tracks and',a.name.nunique(),'designations')
print(a[a.name=='2026 DY92'][['tag','t','dv','sep']])
