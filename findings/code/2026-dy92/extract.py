"""Recreate the two fields from ITF reports. Centers chosen AFTER fitting both nights."""
import pandas as pd, gzip
fields={'2016 03 09':(57456,172.60249439,1.30494442),'2019 02 05':(58519,177.49255570,2.05145356)}
rows=[]
for i,s in enumerate(gzip.open('itf.gz','rt',errors='ignore'),1):
 if s[15:25] not in fields:continue
 day,r,d=fields[s[15:25]]
 try:
  ra=15*(int(s[32:34])+int(s[35:37])/60+float(s[38:44])/3600)
  dec=(int(s[45:47])+int(s[48:50])/60+float(s[51:56])/3600)*(-1 if s[44]=='-' else 1)
  t=day+float('0'+s[25:32].strip())
 except ValueError:continue
 if abs(ra-r)<=.5 and abs(dec-d)<=.5:
  rows.append([i,t,ra,dec,s[77:80],s[5:12],s[65:71]])
x=pd.DataFrame(rows,columns='line mjd ra dec station tag mag'.split())
x.to_csv('extracted.csv',index=False)
pd.testing.assert_frame_equal(pd.read_csv('field.csv'),pd.read_csv('extracted.csv'))
print('Verified',len(x),'rows')
