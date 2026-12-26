from measure import *
def held():
 rows=[];pix=[]
 for p in sorted(Path('images').glob('ifoo*.npz')):
  r=np.load(p)
  if int(r['x'])<500:continue
  a=r['im'].astype(float);a-=np.median(a)
  sm=gaussian_filter(median_filter(a,3),.70)
  k=np.argwhere((sm==maximum_filter(sm,5))&(sm>int(r['exptime'])*.42))
  vals=[]
  for y,x in k:
   xx,yy,s,A,b=gauss(a,x,y)
   vals.append([A/max(b,22)/(1+4*(s-.85)**2),xx,yy,A,b])
  if not vals:print('missing',p.stem);continue
  z,xx,yy,A,b=max(vals)
  print(p.stem,len(vals),np.round(max(vals),2),flush=True)
  pix.append(shift(a,(38-yy,38-xx),order=3)/r['exptime'])
  rows.append([p.stem,p.stem[:6],r['mjd'].item(),*r['cd'].flatten(),xx,yy,A,b,r['sha256'].item()])
 t=pd.DataFrame(rows,columns='id visit mjd xx xy yx yy cx cy peak scatter sha'.split())
 return t,np.array(pix)
if __name__=='__main__':
 t,pix=held();t.to_csv('reserve.csv',index=False);np.save('reserve.npy',pix)
 a=np.load('cube.npy');df=pd.read_csv('used.csv')
 df.visit='reference'
 w=select(np.vstack([a,pix]),pd.concat([df,t],ignore_index=True));w.to_csv('check.csv',index=False)
