"""outer search: chance level of pairs, visit 2 peak radii shifted by deliberately wrong amounts"""
import sys,os,json,numpy as np
sys.path.insert(0,os.path.expanduser('work/wA/code')); import iso; iso.O=os.path.expanduser('work/out/')
P={v:iso.peaks(v,'circular',3.6) for v in (1,2)}; print({v:len(P[v]['Z']) for v in P})
def best(sh,n=1):
    p,q=P[1],P[2]; a2=(q['a']-125000+sh)%495000+125000; R=[]
    for i in range(len(p['Z'])):
        m=(np.abs(a2-p['a'][i])<900)&(q['f']/p['f'][i]>.6)&(q['f']/p['f'][i]<2)
        if m.any(): k=np.flatnonzero(m)[np.argmax(q['Z'][m])]; R.append((float(np.hypot(p['Z'][i],q['Z'][k])),float(p['Z'][i]),float(q['Z'][k]),float(p['a'][i]),float(q['a'][k])))
    R.sort(reverse=True); return R[:n]
print('true pairing',[tuple(np.round(r,2)) for r in best(0,4)]); rng=np.random.default_rng(4); B=np.array([best(s)[0][0] for s in rng.uniform(3000,490000,1500)]); print('wrong pairing: median %.2f 90%% %.2f 95%% %.2f 99%% %.2f max %.2f'%tuple(np.percentile(B,[50,90,95,99,100]))); json.dump(dict(true=best(0,10),pct=np.percentile(B,[50,90,95,99,100]).tolist()),open(os.path.expanduser('work/wA/out/fapairs_outer.json'),'w'))
