"""Leave entire visits out, including their use as reference skies."""
from nanalysis import *
paths=sorted(Path('nir').glob('*.json'))
zs=[openf(k)for k in paths];ids=sorted(set(z[0]['id'] for z in zs))
sel=(R>=2)&(R<=7)&(np.indices(R.shape)%2==0).all(axis=0)
bank=[]
for i,z in enumerate(zs):
 a,p=z[:2];others=[(b[0]['id'],project(b,p)) for b in zs if b is not z and b[0]['band']==a['band'] and np.max(abs((b[1]-p)*3600))<15]
 bank.append((a['id'],project(z,p),others))
rows=[]
for k in range(13):
 b=[]
 for id0,sky,others in bank:
  if id0==ids[k]:continue
  good=[o for j,o in others if j!=ids[k]]
  if len(good)<2:continue
  q=aperture(sky-np.nanmedian(good,axis=0),.3)
  b.append(np.r_[q[N,N],q[sel]]-np.nanmedian(q[sel]))
 r=np.nanmedian(b,axis=0);rows.append([ids[k],len(b),r[0],(r[0]-np.nanmedian(r[1:]))/mad(r[1:]),sum(r[1:]>=r[0])])
print(rows)
pd.DataFrame(rows,columns=['excluded','n','median','score','higher']).to_csv('omissions.csv',index=False)
