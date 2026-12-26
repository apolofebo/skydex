"""Inspect differential mean longitudes and sensitivity to published measurement errors."""
from run import *
import sys
Q=pd.read_csv('basis.csv')
def block(key):
 a=Q[Q.fit==key].iloc[:,2:].to_numpy()
 return np.vstack([a[0],a[0]+a[1:],a[0]-a[1:]])
def calc(step,names,n=20000):
 initial=np.vstack([block(k) if len(names)>2 else block(k)[:1] for k in names])
 s=sim(initial,dt=step,duration=n*365.25,cad=100)
 results=[]
 for j in range(len(initial)):
  a,e,i,l,p=elements(s[:,j,:])
  turns=l[-1]-l[0]
  results.append([j,np.mean(a),np.mean(e),np.mean(i),p[0],turns,(len(l)-1)*100*360/abs(turns)])
 df=pd.DataFrame(results,columns='idx mean_a mean_e mean_i P0 degrees P_eff'.split())
 tag=f'run_{step:g}'
 df.to_csv(tag+'.csv',index=False,float_format='%.13g')
 k=[0,13,26] if len(names)>2 else [0,1]
 a,e,i,l,p=elements(s[:,k,:])
 times=np.arange(len(s))*np.sign(step)*100/365.25
 y=pd.DataFrame({'yr':times})
 for j,key in enumerate(names[:-1]):
  dif=l[:,j]-l[:,-1];dif-=(np.floor(dif[0]/360)*360)
  y[key]=dif
  first=np.flatnonzero(abs(dif-dif[0])>=360)
  print(step,key,'periods',df.P_eff.iloc[k].values,'total phase',dif[-1]-dif[0], 'lap',times[first[0]] if len(first) else None,flush=True)
 y.iloc[::100].to_csv(tag+'_series.csv',index=False,float_format='%.11g')
if __name__=='__main__':
 h=float(sys.argv[1])
 calc(h,['core','extended','U1'] if abs(h)==2 else ['core','U1'])
