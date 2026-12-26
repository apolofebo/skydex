"""Refit under alternative measurement assumptions. Run from the script directory."""
from integrate import *
import dynamics as dyn
r=pd.read_csv('rubin.csv',float_precision='round_trip')
p=pd.read_csv('complete.csv',float_precision='round_trip').query('used')
f=pd.read_csv('frozen.csv',float_precision='round_trip').query('used')
assert (len(r),len(p),len(f))==(10,7,5)
s=dyn.seeds()['2026EK137']
def prepare():
 entries=[]
 def save(cat,label,q):
    x,rs,j=dyn.fit(q,s,.10)
    entries.append([cat,label,8,3,*ecliptic(x)])
 t=pd.concat([p,r],ignore_index=True)
 save('nominal','seven+Rubin',t)
 save('nominal','five+Rubin',pd.concat([f,r]))
 save('nominal','seven',p)
 save('nominal','five',f)
 for date in p.date:save('omit',date,t.loc[t.date!=date])
 rng=np.random.default_rng(937474)
 group,dates=np.unique(np.floor(t.mjd),return_inverse=True)
 for k in range(32):
    q=t.copy()
    e=rng.normal(0,.1,(len(t),2))+rng.normal(0,.12,(len(group),2))[dates]+rng.normal(0,.10,(2,2))[(t.site=='X05').astype(int)]
    q.ra += e[:,0]/(3600*np.cos(np.radians(t.dec)))
    q.dec += e[:,1]/3600
    save('shared',str(k),q)
 return pd.DataFrame(entries,columns='case variant p q x y z vx vy vz'.split())
def compute(d):
 past=integrate(d,-.5,500000,100);future=integrate(d,.5,500000,100)
 t,a,phi=[np.concatenate([u[:0:-1],v]) for u,v in zip(past,future)]
 ang=np.degrees(np.unwrap(phi,axis=0))
 d['a0']=a[len(t)//2];d['width_a']=np.ptp(a,axis=0)
 d['span']=np.ptp(ang,axis=0);d['step']=abs(np.diff(ang,axis=0)).max(axis=0)
 d['confined']=d.span<360
 assert d.step.max()<90
 return d
if __name__=='__main__':
 d=compute(prepare())
 d.to_csv('test.csv',index=False)
 print(d[['case','variant','a0','span','confined']].iloc[:11].round(4))
 print(d.groupby('case').agg({'confined':['sum','size'],'span':['min','max'],'step':'max'}))
