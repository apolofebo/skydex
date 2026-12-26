from binary import *
from shadow import calc
def offset():
 x=pd.read_csv('used.csv');q=pd.read_csv('reserve.csv')
 im=np.load('reserve.npy');A=np.load('cube.npy')
 ref=np.median(A[x.visit!='ifoo02'],axis=0)
 from scipy.ndimage import gaussian_filter,map_coordinates
 rows=[];deltas=[]
 sols=pd.read_csv('excluded.csv').iloc[:6,1:6].values
 for j,row in q.iterrows():
  i=j+6
  a=im[j];res=gaussian_filter(a-ref*(a[38,38]/ref[38,38]),.65)
  # The detector orientation in the fifth exposure differs slightly.
  f=row[['xx','xy','yx','yy']].to_numpy(dtype=float).reshape(2,2)
  for m,z in enumerate(sols):
   u=orbit(z,dates=np.array([row.mjd-d[i]*.0057755183]),rot=G[i:i+1],dist=d[i:i+1])[0]
   X,Y=np.linalg.solve(f,u/1000)
   sep=np.hypot(X,Y)
   deltas.append([m,row.visit,u[0],u[1],sep,np.linalg.norm(u)*AU*d[i]/MAS])
   if m!=0 or i not in clear:continue
   angles=np.deg2rad(np.arange(0,360,5))
   px=np.cos(angles)*X-np.sin(angles)*Y;py=np.sin(angles)*X+np.cos(angles)*Y
   scores=map_coordinates(res,[38+py,38+px],order=1)
   for k,s in enumerate(scores):rows.append([row.visit,k*5,s,px[k],py[k]])
 return pd.DataFrame(rows,columns='visit angle_deg counts_per_second x y'.split()),pd.DataFrame(deltas,columns='model visit east_mas north_mas radius_pixel separation_km'.split())
def testmodels():
 out=[]
 for j,z in enumerate(pd.read_csv('circular.csv').iloc[:6,1:6].values):
  for test,z0 in [('circular',z),('eccentric',np.r_[z,0.,0.])]:
   w=fit(z0,upper=False)
   q=orbit(w[1:])
   out.append([j,test,w[0],w[1],w[2],np.linalg.norm(w[6:]),mass(w[2],w[1]),np.linalg.norm(q[7])*AU*d[7]/MAS])
 return pd.DataFrame(out,columns='branch model score period a_km ecc mass_1e20_kg km_at_visit2'.split())
if __name__=='__main__':
 z,u=offset()
 z.to_csv('angles.csv',index=False,float_format='%.9g');u.to_csv('forecasts.csv',index=False,float_format='%.9g')
 for name,g in z.groupby('visit'):
  print(name,g.iloc[0].counts_per_second,g.nlargest(1,'counts_per_second').angle_deg.iloc[0],g[g.angle_deg.between(40,320)].counts_per_second.max())
 f=testmodels();print(f.round(3).to_string(index=False));f.to_csv('sensitivity.csv',index=False,float_format='%.10g')
