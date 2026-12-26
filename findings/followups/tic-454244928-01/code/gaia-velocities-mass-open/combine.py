"""TIC 454244928: chance of each orbit speed from the Gaia visits, the TESS tide, and both."""
import numpy as np,pandas as pd,json,vel
k=pd.read_csv('k_curves.csv');K=k.K.values;g=k['tic-454244928-01'].values;u=K>=0;K,g=K[u],g[u]/g[u].sum();O=json.load(open('phase454.json'));P,M,R=1.8944536,.90,.856
m=np.array([vel.m_of(max(x,.01),M,P) for x in K])/1047.57;a=4.2083*(P**2*(M+m))**(1/3);T=1e6*.15*15.42*1.35/2.58*(m/M)*(R/a)**3
r={}
for key in('f','p'):
    L=np.exp(-.5*((T+O[key]['cos2'])/O[key]['control_sd'][2])**2);t=L/L.sum();b=g*L;b/=b.sum();lim=lambda q,x:float(K[np.searchsorted(np.cumsum(q),x)]);r[key]={n:dict(K95=lim(q,.95),MJ95=float(vel.m_of(lim(q,.95),M,P)),K50=lim(q,.5),MJ50=float(vel.m_of(lim(q,.5),M,P)),above_80MJ=float(q[m*1047.57>80].sum()),above_13MJ=float(q[m*1047.57>13].sum()),above_30MJ=float(q[m*1047.57>30].sum())) for n,q in dict(gaia=g,tess=t,both=b).items()}
    if key=='f':pd.DataFrame(dict(K=K,gaia=100*g,tess=100*t,both=100*b)).round(4).to_csv('chance454.csv',index=False)
json.dump(r,open('combine454.json','w'),indent=1);print(json.dumps(r,indent=0))
