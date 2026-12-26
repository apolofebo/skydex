"""Gaia visits: one bright star with a faint companion (3.03 d) against two equal stars (6.05 d, +-72 km/s; a visit may catch either star or their blend). Bayesian evidence ratio."""
import numpy as np,pandas as pd,json
d=pd.read_csv('targets_rv.csv');t=d.t.values+2455197.5-2457000;v=d.v.values;e=d.e.values;P,T=3.0270769,3581.9188;O={}
g=np.arange(-60,141,2.5);j=np.array([0,5,10,20.]);f=np.array([.2,.35,.5,.65,.8]);N=lambda x,s2:np.exp(-.5*x*x/s2)/np.sqrt(2*np.pi*s2)
def ev(m,kind,P=P):
    if kind=='single':
        K=np.arange(0,101,2.);KK,G,J,F=np.meshgrid(K,g,j,f,indexing='ij');l=0;s=-np.sin(2*np.pi*(t-T)/P)
        for i in np.where(m)[0]:l=l+np.log(F*N(v[i]-G-KK*s[i],e[i]**2+J**2)+(1-F)/2000)
    elif kind=='constant':
        G,J,F=np.meshgrid(g,j,f,indexing='ij');l=0
        for i in np.where(m)[0]:l=l+np.log(F*N(v[i]-G,e[i]**2+J**2)+(1-F)/2000)
    else:
        K=np.array([68,72,76.]);mid=np.array([0,.2,.4,.6,.8,1.]);KK,G,J,F,B=np.meshgrid(K,g,j,f,mid,indexing='ij');l=0;s=-np.sin(np.pi*(t-T)/P)
        for i in np.where(m)[0]:s2=e[i]**2+J**2;l=l+np.log(F*((1-B)/2*N(v[i]-G-KK*s[i],s2)+(1-B)/2*N(v[i]-G+KK*s[i],s2)+B*N(v[i]-G,s2))+(1-F)/2000)
    a=l.max();return a+np.log(np.exp(l-a).mean()),a
for nm,m in(('valid',d.valid.values),('flagged only',~d.valid.values),('all',np.ones(25,bool))):
    r={k:ev(m,k) for k in('single','constant','twin')};print(nm,{k:np.round(x,2).tolist() for k,x in r.items()},'single vs twin: evidence x%.1f'%np.exp(r['single'][0]-r['twin'][0]),'single vs constant x%.1f'%np.exp(r['single'][0]-r['constant'][0]));O[nm]={k:list(x) for k,x in r.items()}
json.dump(O,open('veltwin.json','w'),indent=1)
