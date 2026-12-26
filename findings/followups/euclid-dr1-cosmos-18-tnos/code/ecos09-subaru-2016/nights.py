from ingest import *
def fetch():
 import gzip
 rows=[];raw=[]
 with gzip.open('itf.gz','rb') as f:
  for j,s in enumerate(f,1):
   if s[77:80]!=b'T09' or s[15:25] not in [b'2016 03 04',b'2016 03 07'] or s[44:45] not in [b'+',b'-']:continue
   if s[5:12]==b"H364715":raw.append([j,s.decode().rstrip()])
   t=57447+float(s[23:32])
   a=15*(int(s[32:34])+int(s[35:37])/60+float(s[38:44])/3600)
   d=(int(s[45:47])+int(s[48:50])/60+float(s[51:56])/3600)*(-1 if s[44:45]==b'-' else 1)
   rows.append([j,s[5:12].decode().strip(),t,a,d,float(s[65:70].strip() or b'0'),s[70:71].decode()])
 pd.DataFrame(raw,columns=['line','record']).to_csv('raw.csv',index=False)
 q=pd.DataFrame(rows,columns='line tag t a d mag band'.split())
 q.to_csv('march.csv',index=False)
 return q
def centers(q):
 rows=[]
 for (tag,day),g in q.groupby(['tag',q.t.astype(int)]):
  if len(g)<2:continue
  t=g.t.to_numpy();span=np.ptp(t)*24
  if span==0:continue
  h=(t-t.mean())*24
  P=g[['a','d']].to_numpy();X=(P-P.mean(axis=0))*[3600*np.cos(np.deg2rad(P[:,1].mean())),3600]
  m=h@X/(h@h)
  rms=np.sqrt(np.mean(np.sum((X-h[:,None]*m)**2,axis=1)))
  rows.append([tag,day,g.line.min(),len(g),t.mean(),span,*P.mean(axis=0),*m,np.linalg.norm(m),rms,g.mag.mean()])
 x=pd.DataFrame(rows,columns='tag day line n t span a d ve vn sp rms mag'.split())
 x.to_csv('centers.csv',index=False)
 return x
def pairs(x):
 from scipy.spatial import cKDTree
 a=x[x.day==57451].reset_index(drop=True);b=x[x.day==57454].reset_index(drop=True)
 diff=lambda d:d[['a','d']].to_numpy()*[3591,3600]
 u,w=diff(a),diff(b)
 z=cKDTree(u).sparse_distance_matrix(cKDTree(w),410.,output_type='ndarray')
 i=z['i'];j=z['j'];dt=24*(b.t.values[j]-a.t.values[i])
 rate=(w[j]-u[i])/dt[:,None]
 discrepancy=lambda d,k:np.linalg.norm(rate-d[['ve','vn']].values[k],axis=1)
 return pd.DataFrame(dict(i=a.tag.values[i],j=b.tag.values[j],line1=a.line.values[i],line2=b.line.values[j],a=a.a.values[i],d=a.d.values[i],x=rate[:,0],y=rate[:,1],d1=discrepancy(a,i),d2=discrepancy(b,j),n1=a.n.values[i],n2=b.n.values[j],m1=a.mag.values[i],m2=b.mag.values[j]))
if __name__=='__main__':
 from pathlib import Path
 d=fetch() if not Path('march.csv').exists() else pd.read_csv('march.csv')
 x=centers(d);good=x[x.sp<10]
 p=pairs(good)
 print(len(d),len(x),len(good),len(p),len(p.query('d1<1.5 and d2<1.5')))
 print(p.query('d1<1.5 and d2<1.5').round(3).head(18).to_string(index=False))
 p.to_csv('pairing.csv',index=False)
