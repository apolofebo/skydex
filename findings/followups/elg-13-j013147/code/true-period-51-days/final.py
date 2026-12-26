"""Velocity test on both clocks, wrong-period controls, absolute sizes for normal K dwarfs, Gaia brightness, dates, plotted points."""
import numpy as np,json
from multiprocessing import Pool
from astropy.time import Time
from weigh import fast,unit,t0,v0,e0,J,h0,k0,ctl
P,TA,TB=J['P'],J['TA'],J['TB'];O={};K=np.arange(0,100,4.);L0=fast(unit(t0,P,TA,h0,k0),v0,e0,K)
O['new_clock']=float(L0.max()-L0[0]);x=fast(unit(t0,30.60925,58360.8898-56999.5,.0036,0.),v0,e0,K);O['entry_clock']=float(x.max()-L0[0])
rng=np.random.default_rng(8);C=[(P,TA+y) for y in rng.uniform(3,P-3,400)]+[(q,TA+rng.uniform(0,q)) for q in rng.uniform(35,48,400)]
with Pool(8) as p:c=np.array(p.map(ctl,C))-L0[0]
O['controls']=dict(n=800,shifted_max=float(c[:400].max()),other_period_max=float(c[400:].max()),share_ge=float((c>=O['new_clock']).mean()),n_ge=int((c>=O['new_clock']).sum()));print(O)
s=json.load(open('shape.json'));MG=12.772-5*np.log10(241.7/10);lr=s['light_ratio'][2];O['M_G']=[MG+2.5*np.log10(1+lr),MG+2.5*np.log10(1+1/lr)]
for m in(.68,.73,.78):
    a=4.2083*P**(2/3)*(2*m)**(1/3);q=s['ratio'][2];O[f'radii_for_{m}']=[a*s['s'][2]/(1+q),a*s['s'][2]*q/(1+q)];O[f'speed_for_{m}']=float(212.9*m/(2*m)**(2/3)*P**(-1/3)/np.sqrt(1-s['e'][2]**2))
f=lambda j:Time(j+2457000,format='jd').iso[:16]
O['next']=[(n,f(TA+n*P),f(TB+n*P)) for n in range(59,64)]
print(json.dumps({k:v for k,v in O.items()},indent=1));json.dump(O,open('final.json','w'),indent=1)
R=[]
for s_,n in((2,0),(30,15),(69,36),(105,56),(107,57)):
    d=np.load(f's{s_}.npz');R+=[('A',24*(a-TA-n*P),100*b) for a,b in zip(d['t'],d['ap1.6']/np.median(d['ap1.6'])) if abs(a-TA-n*P)<.22]
for s_,n in((2,0),(29,14),(30,15),(104,55),(107,57)):
    d=np.load(f's{s_}.npz');R+=[('B',24*(a-TB-n*P),100*b) for a,b in zip(d['t'],d['ap1.6']/np.median(d['ap1.6'])) if abs(a-TB-n*P)<.22]
o=[]
for l in 'AB':
    q=np.array([(x,y) for k,x,y in R if k==l])
    for c in np.arange(-5,5.01,.2):
        w=abs(q[:,0]-c)<.1
        if w.sum()>2:o.append((l,c,np.median(q[w,1])))
for a,b,t0_,PP in(('entry miss',1392.0,0,0),('entry miss',2096.01,0,0),('entry miss',2111.39,0,0),('entry miss',4208.05,0,0),('entry miss',4223.43,0,0),('entry miss',4238.66,0,0)):
    for s_ in(3,29,105,106):
        d=np.load(f's{s_}.npz');w=abs(d['t']-b)<.21
        if w.sum()>10:o+=[(a,24*(x-b),100*y) for x,y in zip(d['t'][w],(d['ap1.6']/np.median(d['ap1.6'][abs(d['t']-b)<1]))[w])][::max(1,w.sum()//25)]
open('folded.csv','w').write('group,hours,flux_percent\n'+'\n'.join(f'{a},{b:.2f},{c:.2f}' for a,b,c in o))
