"""Expected turning rate: general relativity + tides + rotation (Sterne/Kopal formulas as in Baroch et al. 2021), against the measured one."""
import numpy as np,json
r=np.random.default_rng(3);n=200000;g=lambda a,s:r.normal(a,s,n)
P=6.516494;e=g(.344,.004);M1=g(1.52,.08);fm=1.036149e-7*g(60.84,.41)**3*P*(1-e**2)**1.5/.9977**1.5
M2=.6*M1
for _ in range(40):M2=(fm*(M1+M2)**2)**(1/3)
r1,r2=g(.0860,.0005),g(.0455,.0005);k1=10**g(-2.50,.08);k2=10**g(-1.88,.12)   # log k2 of similar stars in Baroch et al. (2021), Table 9
a=(M1+M2)**(1/3)*(P/365.25)**(2/3)*215.03;vs=2*np.pi*r1*a*695700/(P*86400);R1,R2=r1*a,r2*a
GR=3*(2*np.pi/(P*86400)*4.925491e-6*(M1+M2))**(2/3)/(1-e**2)
ps=(1+7.5*e**2+45/8*e**4+5/16*e**6)/((1+3*e**2+3/8*e**4)*(1-e**2)**1.5)   # spin that matches the closest approach (Hut 1981)
o1=g(17.7,1.5)/vs/.9977;T=lambda r,q:15*r**5*q*(1+1.5*e**2+.125*e**4)/(1-e**2)**5;S=lambda r,q,o:r**5*(1+q)*o**2/(1-e**2)**2
c=dict(relativity=GR,tides1=k1*T(r1,M2/M1),tides2=k2*T(r2,M1/M2),spin1=k1*S(r1,M2/M1,o1),spin2=k2*S(r2,M1/M2,ps));u=360*365.25/P;tot=sum(c.values());ob=g(.0297,.0007)
O={k:[float(np.mean(v)*u),float(np.std(v)*u)] for k,v in c.items()};O['total']=[float(tot.mean()*u),float(tot.std()*u)];O['classical']=[float((tot-GR).mean()*u),float((tot-GR).std()*u)]
rel=ob/u-(tot-GR);O['measured minus classical over relativity']=[float((rel/GR).mean()),float((rel/GR).std())]
k=(ob/u-GR-c['tides2']-c['spin2'])/((c['tides1']+c['spin1'])/k1);O['log k2 star1 needed']=np.log10(np.percentile(k,[16,50,84])).tolist()
O['M1 M2 R1 R2 a']=[[float(x.mean()),float(x.std())] for x in(M1,M2,R1,R2,a)];O['logg2']=[float(np.mean(4.438+np.log10(M2/R2**2))),float(np.std(np.log10(M2/R2**2)))];O['pseudo-synchronous speed']=[float((ps*vs).mean()),float(vs.mean())];O['full turn (yr)']=360/.0297
for a_,b in O.items():print(a_,np.round(b,5).tolist())
json.dump(O,open('theory.json','w'),indent=1)
