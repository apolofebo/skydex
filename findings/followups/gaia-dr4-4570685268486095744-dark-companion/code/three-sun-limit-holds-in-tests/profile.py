"""The target: how much worse each companion mass fits than the best one (star of 0.85 suns), with all data and without Gaia's first and last months."""
import numpy as np,json,bayes as B,limit as L
from multiprocessing import Pool
d=np.loadtxt('gaia_transits.csv',delimiter=',',skiprows=1);t=d[:,0];C={'all':t>0,'neither':(t>2015.3)&(t<2019.6)};MM=[1.2,1.4,1.6,1.8,2,2.3,2.6,3,3.5,4,5,6,8,10,15,20,30,50,80,120,200]
def one(a):
    n,P=a;s=B.Star(d[C[n]]);rng=np.random.default_rng(3);out=[];e=np.repeat([.02,.15,.3,.45,.6,.75,.88],48);tp=np.tile(np.arange(48)/48-.5,7)*P;z=s.solve(np.full(len(e),P*1.),e,tp);i=z[0].argsort()[[0,2,6,14,30]];st=[np.r_[np.log(P),e[j],tp[j],max(z[1][j,0]/z[3][j,0],.05),(z[1][j]/z[3][j])[1:]] for j in i];c0,x0=min((L.loc(s,q) for q in st),key=lambda q:q[0]);out.append((n,P,0,c0));
    x=[q for q in st]+[x0]
    for m in MM[::-1]:   # walk down in mass from good fits
        k=np.log(m**3/(m+.85)**2);r=sorted((L.loc(s,q,k) for q in x),key=lambda q:q[0]);out.append((n,P,m,r[0][0]));x=[q[1] for q in r[:4]]
    return out
if __name__=='__main__':
    J=[(n,P) for n in C for P in(3.,3.6,4.2,4.8,5.5,6.5,8,10,13,17,23,32)]
    with Pool(6) as p:R=sum(p.map(one,J,chunksize=1),[])
    O={}
    for n in C:
        c=min(r[3] for r in R if r[0]==n);O[n]=dict(chi=c,prof=[(m,min(r[3] for r in R if r[0]==n and r[2]==m)-c) for m in MM]);p=np.array(O[n]['prof']);print(n,round(c,1),[(m,round(x,1)) for m,x in O[n]['prof']]);lm=lambda D:float(np.exp(np.interp(-D,-p[:12,1],np.log(p[:12,0]))));O[n]['lim16'],O[n]['lim9']=lm(16),lm(9);print('lowest mass at 16 and 9:',lm(16),lm(9))
    json.dump(O,open('profile.json','w'),indent=1)
