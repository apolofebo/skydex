import numpy as np,pandas as pd
d=pd.read_csv('rv.csv');d=d[d.valid.astype(str).str.lower()=='true'];t=d.t.values+2455197.5-2457000;v=d.v.values;e=np.hypot(d.e.values,4)
def fit(ps,y=v):
    A=np.array([np.ones(len(t))]+[f(2*np.pi*t/p) for p in ps for f in(np.cos,np.sin)]).T;b=np.linalg.lstsq(A/e[:,None],y/e,rcond=None)[0];r=y-A@b;return ((r/e)**2).sum(),[np.hypot(b[1+2*i],b[2+2*i]).round(1) for i in range(len(ps))],r.std()
Pi=2.929411
for ps in([],[Pi],[Pi/2],[1526.5],[Pi,1526.5],[Pi/2,1526.5],[Pi,Pi/2,1526.5]):print(ps,fit(ps))
f=1/np.arange(1/1000,1/.6*1,1/2000/6) if 0 else None
fr=np.arange(.02,1.2,1/2000/6);c=np.array([fit([1526.5,1/x])[0] for x in fr]);o=np.argsort(c)[:10];print([(round(1/fr[i],4),round(c[i],1)) for i in o])
Po=np.exp(np.linspace(np.log(100),np.log(6000),300));c=np.array([fit([Pi,x])[0] for x in Po]);o=np.argsort(c)[:8];print([(round(Po[i]),round(c[i],1)) for i in o])
