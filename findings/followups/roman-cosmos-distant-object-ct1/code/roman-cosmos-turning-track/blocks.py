from rangeget import *
from concurrent.futures import ThreadPoolExecutor
import pandas as pd,numpy as np,lz4.block,hashlib,json,sys
out=Path('pixels');out.mkdir(exist_ok=True)
def get(row):
 k=row.file
 f=out/(k[:31]+'.npz')
 if f.exists():return
 try:
  b=fetch(k,0,81920);i=b.index(b'\xd3BLK')
  r=requests.get(base+'roman/public/1049/L2/'+k.replace('_cat.parquet','_cal.asdf'),headers={'Range':'bytes=-512'},timeout=25)
  assert r.status_code==206
  idx=r.content.split(b'#ASDF BLOCK INDEX')[-1]
  offs=[int(q) for q in re.findall(br'- (\d+)',idx)]
  assert offs[0]==i
  header=fetch(k,offs[9],offs[9]+54)
  fmt,sz,flags,comp,alloc,used,total,md=struct.unpack('>4sHI4sQQQ16s',header)
  print(k,offs[9:12],comp,used,total,flush=True)
  if 'probe' in sys.argv:return
  raw=fetch(k,offs[9]+54,offs[11])
  raw=raw[:used]
  if comp==b'lz4\0':
   pos=0;buf=bytearray()
   while pos<used:
    n=struct.unpack('>I',raw[pos:pos+4])[0];buf+=lz4.block.decompress(raw[pos+4:pos+4+n]);pos+=4+n
   raw=bytes(buf)
  assert len(raw)==total
  image=np.frombuffer(raw,dtype='<f4').reshape(4088,4088)
  x,y=int(round(row.x_psf)),int(round(row.y_psf))
  a=image[y-60:y+61,x-60:x+61]
  np.savez(f,stamp=a,x=x,y=y,sha=hashlib.sha256(raw).hexdigest(),key=k)
  print('data',k,a.shape,np.nanmedian(a),np.nanmax(a[57:64,57:64]),flush=True)
 except Exception as e:print('FAIL',k,repr(e)[:170],flush=True)
if __name__=='__main__':
 a=pd.read_csv('two.csv').iloc[:9]
 if 'probe' in sys.argv:a=a.iloc[:1]
 with ThreadPoolExecutor(3) as ex:list(ex.map(get,a.itertuples()))
