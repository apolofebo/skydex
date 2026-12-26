from nisp import *
def one(row):
 f=Path('vis',str(row.id))
 if f.with_suffix('.json').exists():return
 try:
  url='https://irsa.ipac.caltech.edu/'+row.uri
  a=get(url,0,11520);b=io.BytesIO(a);k=fits.Header.fromfile(b);off=b.tell()
  assert k['OBS_ID']==row.id and k['EXTNAME']=='SCI' and k['BITPIX']==-32
  w=WCS(k);x,y=w.all_world2pix([[row.ra,row.dec]],0)[0]
  n=k['NAXIS1'];n0=min(84,int(y)-1,int(x)-1,k['NAXIS2']-int(y)-2,n-int(x)-2)
  assert n0>=40,n0
  start=off+(int(y)-n0)*n*4;end=start+(2*n0+1)*n*4
  v=get(url,start,end)
  a0=np.frombuffer(v,dtype='>f4').reshape(-1,n)
  np.save(f,a0[:,int(x)-n0:int(x)+n0+1].copy())
  f.with_suffix('.hdr').write_bytes(a[:off])
  m=dict(id=row.id,vis=row.utc,raVIS=row.ra,decVIS=row.dec,x=x,y=y,n=n,width=n0,url=url,offset=start,stop=end,sha256=hashlib.sha256(v).hexdigest(),headerhash=hashlib.sha256(a[:off]).hexdigest())
  f.with_suffix('.json').write_text(json.dumps(m))
  print(f.stem,round(x),round(y),flush=True)
 except Exception as e:print(f.stem,'ERR',str(e)[:95],flush=True)
