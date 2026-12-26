from pathlib import Path
import requests,xml.etree.ElementTree as ET, csv
base="https://stpubdata.s3.amazonaws.com/"
def listkeys(pfx):
 params={'list-type':'2','prefix':pfx}
 rows=[]
 while True:
  r=requests.get(base,params=params,timeout=45); r.raise_for_status()
  t=ET.fromstring(r.content)
  for elem in t.findall('{*}Contents'):rows.append([elem.findtext('{*}Key'),elem.findtext('{*}Size'),elem.findtext('{*}LastModified'),elem.findtext('{*}ETag')])
  k=t.findtext('{*}NextContinuationToken')
  print(pfx,len(rows),flush=True)
  if k is None:break
  params['continuation-token']=k
 return rows
if __name__=="__main__":
 rows=listkeys("roman/public/1049/L4/")
 with open('all.csv','w') as f:
  w=csv.writer(f);w.writerow('key bytes changed etag'.split());w.writerows(rows)
