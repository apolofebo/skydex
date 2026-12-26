import requests,struct,re
from pathlib import Path
from index import base
def fetch(k,lo,hi):
 url=base+'roman/public/1049/L2/'+k.replace('_cat.parquet','_cal.asdf')
 r=requests.get(url,headers={'Range':f'bytes={lo}-{hi-1}'},timeout=50)
 if r.status_code!=206:raise IOError(str(r.status_code))
 assert len(r.content)==hi-lo
 return r.content
if __name__=='__main__':
 import csv
 a=next(csv.DictReader(open('two.csv')))
 b=fetch(a['file'],0,262144);i=b.find(b'\xd3BLK')
 Path('header.asdf').write_bytes(b[:i])
 print(i,b[i:i+58]);print(struct.unpack('>4sHI4sQQQ16s',b[i:i+54]))
