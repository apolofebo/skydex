"""Plot data: transit and eclipse, folded, with the joint model."""
import json
from joint import *
C=np.load('ch_base_asas.npy');x=np.median(C,0);P=x[0];to=np.median([tocc(*c) for c in C[::50,:4]]);J=lambda a,b:[[round(float(u),3),round(float(v),2)] for u,v in zip(a,b)]
f=lambda t,m:(t-m+P/2)%P-P/2
g=np.arange(-3.5,3.5,.05);L=lambda m,F,u:light(m+g,*x[:4],x[6],x[7],x[8],F,u);o={}
s=tt-3482.3;o['tess']=J(tt-x[1],(ft/(x[12]+x[13]*s+x[14]*s*s)-1)*100);o['mt']=J(g,(L(x[1],x[9],UT)-1)*100);o['me']=J(g,(L(to,x[10]*1.12,UV)-1)*100-6)
for n,t,y in(('gaia',tg,mg),('asas',ta,10**(-.4*ma))):
    q=f(t,x[1]);k=abs(q)<3.5;a=J(q[k],(y[k]-1)*100) if n=='gaia' else [];q=f(t,to);k=abs(q)<3.5;o[n]=a+J(q[k],(y[k]-1)*100-6)
json.dump(o,open('plot.json','w'));print(o['gaia'],o['asas'])
from astropy.time import Time
print([Time(2457000+a,format='jd').iso for a in(1373.91,1801.29,2736.86-7000,4580.85-7000,3482.31)])
