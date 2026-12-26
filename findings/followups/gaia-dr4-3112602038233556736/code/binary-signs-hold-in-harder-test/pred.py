"""Binary models that give the observed main signal: expected small signals (mmag) for a grid of mass ratios, tilts and temperatures."""
import numpy as np,json
from roche import *
from multiprocessing import Pool
C=299792.458
def one(a):
    M1,q,inc,T,be=a;P=.070137728*86400;asep=(6.674e-8*1.989e33*M1*(1+q)*P*P/4/np.pi**2)**(1/3);K=2*np.pi*asep*q/(1+q)*np.sin(np.radians(inc))/P/1e5
    g=lambda x:abs(harm(lc(q,x,inc,beta=be,T=T,n=26)[0])[1])-41.3
    if g(.995)<0:return None
    x=brentq(g,.3,.995,xtol=1e-3);o=[]
    for lam in(4746e-8,6366e-8,6218e-8):
        f,R=lc(q,x,inc,beta=be,T=T,lam=lam,n=40);h=harm(f);y=1.43878/lam/T;B=y*np.exp(y)/(np.exp(y)-1);o.append([h[0],-1085.7*B*K/C,h[1],h[2],h[3]])   # beaming factor for a black body = x e^x/(e^x-1)
    return dict(M1=M1,q=q,inc=inc,T=T,beta=be,K=K,fill=x,R=R*asep/6.957e10,g=o[0],r=o[1],G=o[2])
if __name__=='__main__':
    L=[(m,m2/m,i,T,b) for m in(.35,.47) for m2 in(.4,.6,.8,1.,1.2) for i in(30,40,50,60,70,80) for T in(25000,32000) for b in(.25,)]
    with Pool(5) as p:r=[x for x in p.map(one,L) if x]
    json.dump(r,open('pred.json','w'));print(len(r),'of',len(L))
    a=np.array([x['r'] for x in r]);print('ranges cos1 sin1 cos2 cos3 cos4',a.min(0).round(2),np.median(a,0).round(2),a.max(0).round(2));print('g/r amplitude ratio',np.percentile([x['g'][2]/x['r'][2] for x in r],[0,50,100]).round(3),'K',np.percentile([x['K'] for x in r],[0,50,100]).round(),'R',np.percentile([x['R'] for x in r],[0,50,100]).round(3))
