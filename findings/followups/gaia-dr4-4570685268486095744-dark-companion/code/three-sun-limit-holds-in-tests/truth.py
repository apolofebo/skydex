"""Real stars whose whole orbit Gaia has seen: hide most of it, run the same calculation, and compare with the truth."""
import numpy as np,pandas as pd,json,os,sys
import bayes as B
from red import read
from multiprocessing import Pool
o=pd.read_csv('orb_used.csv',dtype={'source_id':str}).set_index('source_id')
def one(i):
    out=[]
    try:
        r=o.loc[i];d=read(f'ast/{i}.csv');P=r.period/365.25;d[:,3]-=r.tentative_parallax_bias*d[:,2];rng=np.random.default_rng(int(i)%2**31);full=B.Star(d)
        F=B.posterior(full,rng,n=6000,rounds=5,pmin=.5,pmax=30);red=F['chi_min']/(len(d)-12);kf=(F['a']/F['plx'])**3/F['P']**2;kt=float(np.interp(.5,np.cumsum(F['w'][kf.argsort()]),np.sort(kf)));m0=float(B.mass(np.array([kt]),np.array([.85]))[0])
        if red>1.6:return [(i,'poor',red)]
        d[:,4]*=max(1,red)**.5
        for f in(.4,.6,.85):
            L=f*P;t0=rng.uniform(d[0,0],d[-1,0]-L) if d[-1,0]-d[0,0]>L else d[0,0];z=d[(d[:,0]>=t0)&(d[:,0]<=t0+L)]
            if len(z)<18:continue
            s=B.Star(z,t0=t0+L/2)
            if s.chi5-len(z)<150:continue
            p=B.posterior(s,rng,n=8000,rounds=6,pmin=.5,pmax=60);m=p['m2'];w=p['w'];out.append((i,f,P,m0,float(r.period),len(z),s.chi5,p['chi_min'],p['ess'],*B.q(p),float(w[m<m0].sum()),float(w[m>1.4].sum()),float(w[m>3].sum())))
    except Exception as e:return [(i,'fail',repr(e)[:80])]
    return out
if __name__=='__main__':
    I=[i for i in o.index if os.path.exists(f'ast/{i}.csv')];done=json.load(open('truth.json')) if os.path.exists('truth.json') else [];h={x[0] for x in done};I=[i for i in I if i not in h];print(len(I),'to do',flush=True)
    with Pool(5) as p:
        for r in p.imap_unordered(one,I):done+=r or [(None,'weak',0)];json.dump(done,open('truth.json','w'))
    g=[x for x in done if x[0] and not isinstance(x[1],str)];print(len(g),'cut orbits',len([x for x in done if isinstance(x[1],str)]))
    for x in g[:12]:print(np.round(x[1:],3).tolist())
