"""The target: probability of the companion mass, with and without the first and last months, for light and heavy priors, star masses and larger errors."""
import numpy as np,bayes as B,json
from multiprocessing import Pool
d0=np.loadtxt('gaia_transits.csv',delimiter=',',skiprows=1);t=d0[:,0];N=np.ones(len(t),bool);mid=(t>2015.3)&(t<2019.6)
C={'all':(N,.85,0,1),'no first months':(t>2015.3,.85,0,1),'no last months':(t<2019.6,.85,0,1),'neither':(mid,.85,0,1),'odd transits':(np.arange(len(t))%2==1,.85,0,1),'even transits':(np.arange(len(t))%2==0,.85,0,1),'star of 0.6':(N,.6,0,1),'star of 1.1':(N,1.1,0,1),'extra 0.1 mas':(N,.85,.1,1),'neither, extra 0.1 mas':(mid,.85,.1,1),'errors in first and last months doubled':(N,.85,0,2)}
def one(k):
    c,m1,x,f=C[k];d=d0.copy();d[~mid,4]*=f;d[:,4]=np.hypot(d[:,4],x);d=d[c];s=B.Star(d);o=B.posterior(s,np.random.default_rng(11),m1=m1,n=16000);r=dict(n=len(d),chi5=s.chi5,chi=o['chi_min'],ess=o['ess'],P=B.q(o,'P'),e=B.q(o,'e'))
    for nm,a in(('flat in log',0.),('falling as m^-2.35',-1.35)):
        w=o['w']*o['m2']**a;w/=w.sum();z=dict(o,w=w);r[nm]=dict(M2=B.q(z),above={str(x):float(w[o['m2']>x].sum()) for x in(1.4,2.5,3,5,10)})
    if k=='all':
        i=np.random.default_rng(1).choice(len(o['w']),4000,p=o['w']);np.savetxt('draws.csv',np.c_[[o[v][i] for v in('P','e','tp','plx','a','cosi','m2')]].T,'%.5g',',',header='P_yr,e,t_peri,parallax,size_mas,cosi,mass',comments='')
        # least chi2 near each mass
        lm=np.log(o['m2']);r['chi_by_mass']=[(round(float(np.exp(b)),2),float(o['chi'][(lm>b-.12)&(lm<b+.12)].min()) if ((lm>b-.12)&(lm<b+.12)).any() else None) for b in np.arange(np.log(3),np.log(200),.25)]
    return k,r
if __name__=='__main__':
    O={}
    with Pool(4) as p:
        for k,r in p.imap(one,C):O[k]=r;print(k,r['n'],round(r['ess']),round(r['chi'],1),r['flat in log']['M2'][:5],r['flat in log']['above'],'| steep',r['falling as m^-2.35']['M2'][:5],r['falling as m^-2.35']['above'],'P',r['P'][1:],flush=True);json.dump(O,open('target.json','w'),indent=1)
