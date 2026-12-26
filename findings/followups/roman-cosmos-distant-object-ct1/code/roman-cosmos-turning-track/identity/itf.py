import gzip,sys,numpy as np,pandas as pd
from pathlib import Path
from datetime import datetime
rows=[]
with gzip.open("itf.gz","rb") as fh:
 for i,l in enumerate(fh):
  if l[32:34] not in [b'09',b'10'] or l[15:19] not in [b'2024',b'2025',b'2026'] or l[44:45] not in [b'+',b'-']:continue
  try:
   ra=15*(int(l[32:34])+int(l[35:37])/60+float(l[38:44])/3600)
   dec=(int(l[45:47])+int(l[48:50])/60+float(l[51:56])/3600)*(-1 if l[44:45]==b'-' else 1)
   if not 141<ra<159 or not -6<dec<10:continue
   y,m,d=l[15:32].split()
   t=(datetime(int(y),int(m),int(float(d)))-datetime(1858,11,17)).days+float(d)%1
   rows.append([i+1,l[5:12].decode().strip(),l[77:80].decode().strip(),t,ra,dec,l[65:70].decode().strip(),l[70:71].decode()])
  except:continue
d=pd.DataFrame(rows,columns='line name site t ra dec mag band'.split());d.to_csv('field.csv',index=False)
print('ITF',i+1,len(d),len(d[d.site=='289']),d.t.max())
print(d[d.t>61310].groupby('site').size())
