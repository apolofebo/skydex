"""What each model means in suns, the speeds that would tell them apart, and the folded points."""
import numpy as np,json
import shape as S
from period import d
D=json.load(open('shape.json'));O={}
for nm,twin in(('twin',True),('single',False)):
    p=np.array(D[nm]['best']);P=S.eph[1]*(1 if twin else .5)
    for M1 in(1.0,1.5,2.0):
        o={}
        lq=D[nm]['lnq_or_tide_r'];
        for k,l in zip(('low','mid','high'),(lq[0],lq[2],lq[4])):
            q=np.exp(l) if not twin else {'low':.7,'mid':1.,'high':1.43}[k];a=4.2083*(M1*(1+q))**(1/3)*P**(2/3);v=50.59*a/P;o[k]=dict(q=float(q),M2=M1*float(q),a=a,K1=v*q/(1+q),K2=v/(1+q))
        o['R1']=D[nm]['r1'][2]*o['mid']['a'];o['R2']=D[nm]['r2'][2]*o['mid']['a'];O[f'{nm}_{M1}']=o;print(nm,M1,{k:({a:round(float(b),3) for a,b in v.items()} if isinstance(v,dict) else round(v,2)) for k,v in o.items()})
P=S.eph[1];ph=((S.t-S.eph[0])/P+.25)%1-.25;rows=[]
for b in 'rg':
    k=(d.band==b).values;q=np.floor(ph[k]*50);y=S.y[k];w=1/S.e[k]**2
    for u in np.unique(q):
        j=q==u;rows.append((b,ph[k][j].mean(),np.average(y[j],weights=w[j]),w[j].sum()**-.5,j.sum()))
g=np.linspace(-.25,.7499,201);S.t=S.eph[0]+g*P;S.R=np.ones(201,bool)
for nm,twin in(('twin',True),('single',False)):
    m=S.model(np.array(D[nm]['best']),twin);rows+=[(nm,x,z,0,0) for x,z in zip(g,m)]
open('folded.csv','w').write('set,phase,light,err,n\n'+'\n'.join('%s,%.4f,%.5f,%.5f,%d'%r for r in rows)+'\n');json.dump(O,open('final.json','w'),indent=1,default=float)
from astropy.time import Time
for n in range(1540,1700):
    t=Time(S.eph[0]+2457000+n*P,format='jd').iso[:16]
    if '2027-06-01'<t<'2027-06-22':print(n,t)
print(S.eph)
