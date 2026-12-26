"""Companion mass and tilt of Gaia DR4 3719202126535830912 when starspots are allowed to add to the half-orbit wave. Needs results.json (audit.py) and spots_out.csv (spots.py)."""
import numpy as np,json,pandas as pd
R=json.load(open('results.json'));rng=np.random.default_rng(12);N=400000;O={};P=R['orbit']['P'];K=rng.normal(R['orbit']['K'],R['orbit']['K_err'],N);fm=1.0361e-7*K**3*P
c=np.array([-R['sectors'][s]['ap1_6']['cos2'] for s in('23','50')]);A1=np.array([np.hypot(R['sectors'][s]['ap1_6']['cos1'],R['sectors'][s]['ap1_6']['sin1']) for s in('23','50')])
d=pd.read_csv('spots_out.csv');d=d[(d.neighbour_light<.1)&(d.A1>15)&(d.rms<10)];d['r']=d.A2/d.A1
O['controls']=dict(n_sectors=len(d),n_stars=int(d.source_id.nunique()),A1_range=(d.A1.min(),d.A1.max()),ratio=[float(x) for x in d.r.quantile([.16,.5,.84])],A2=[float(x) for x in d.A2.quantile([.16,.5,.84])],A2_above_8=float((d.A2>8.0).mean()),rms_ratio=float((d.r**2).mean()**.5))
b=d[d.A1.between(30,80)];O['controls_30_80']=dict(n=len(b),n_stars=int(b.source_id.nunique()),A2=[float(x) for x in b.A2.quantile([.16,.5,.84])],A2_above_8=float((b.A2>8).mean()))
sp=np.median(d.r)/1.1774*A1;O['spot_noise_ppt_per_sector']=sp.tolist()   # Rayleigh: median amplitude = 1.177 sigma of one component
T=np.array([R['sectors'][s]['ap1_6']['amp2'] for s in('23','50')]);O['target_ratio']=(T/A1).tolist();O['controls_ratio_at_least']=[float((d.r>=x).mean()) for x in T/A1];O['n_at_least']=[int((d.r>=x).sum()) for x in T/A1];O['controls_max_A2']=float(d.A2.max());d.to_csv('controls_used.csv',index=False)
print(json.dumps(O,indent=1));print('A1',A1,'c2',-c)
def m2(m1,f,si):
    lo,hi=np.full(len(m1),.05),np.full(len(m1),60.)
    for _ in range(50):
        m=.5*(lo+hi);k=(m*si)**3/(m1+m)**2<f;lo=np.where(k,m,lo);hi=np.where(k,hi,m)
    return m
def run(sig,label):
    m1=.77*(1+.05*rng.normal(size=N));r=.725*(1+.04*rng.normal(size=N));ci=rng.uniform(0,1,N);si=np.sqrt(1-ci**2);u=rng.normal(.42,.06,N);g=rng.normal(.35,.08,N);th=1+.05*rng.normal(size=N);M=m2(m1,fm,si)
    a=4.2083*(P**2*(m1+M))**(1/3);w=1e3*.15*(15+u)*(1+g)/(3-u)*(M/m1)*(r/a)**3*si**2*th
    L=np.exp(-.5*sum(((w-x)/s)**2 for x,s in zip(c,sig)));k=rng.choice(N,40000,p=L/L.sum());q=np.percentile(M[k],[2.5,16,50,84,97.5]);i=np.percentile(np.degrees(np.arccos(ci[k])),[2.5,16,50,84,97.5]);chi=float(min(sum(((x0-x)/s)**2 for x,s in zip(c,sig)) for x0 in np.linspace(5,16,1101)))
    O[label]=dict(M2=q.tolist(),i=i.tolist(),above_1p38=float((M[k]>1.38).mean()),chi2_two_sectors=chi,sig=list(map(float,sig)),edge_on_wave=[float(x) for x in np.percentile(w[ci<.05],[16,50,84])],M2_min=[float(x) for x in np.percentile(M[ci<.02],[16,50,84])]);print(label,{k:np.round(v,2) for k,v in O[label].items()})
run((.2,.2),'no spots (0.2 ppt error, as in the entry)');run(sp,'with spots');run((1e3,1e3),'velocities only')
json.dump(O,open('mass.json','w'),indent=1)
ph=[float(abs(np.degrees(np.arctan2(R['sectors'][s]['ap1_6']['sin2'],-R['sectors'][s]['ap1_6']['cos2'])))) for s in('23','50')];w=max(ph);O['half_wave_phase_offset_deg']=ph;O['chance_both_phases_this_close']=(2*w/360)**2;print(ph,O['chance_both_phases_this_close'])
json.dump(O,open('mass.json','w'),indent=1)
