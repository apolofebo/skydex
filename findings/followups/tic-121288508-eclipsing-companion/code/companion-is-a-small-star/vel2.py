"""All 25 Gaia visits, bad ones allowed for: each visit is either good (orbit + error) or junk (flat over +-1000 km/s). Clock control and shuffles."""
import pandas as pd,numpy as np,json
d=pd.read_csv('targets_rv.csv');t=d.t.values+2455197.5-2457000;v=d.v.values;e=d.e.values;P,T=3.0270769,3581.9188
K=np.arange(-120,121,2.);g=np.arange(-20,101,2.5);j=np.array([0,5,10,20,30.]);f=np.array([.2,.35,.5,.65,.8])   # f = share of good visits
KK,GG,JJ,FF=np.meshgrid(K,g,j,f,indexing='ij')
def L(P,T,v=v,e=e,t=t):
    s=-np.sin(2*np.pi*(t-T)/P);l=0
    for i in range(len(v)):q=e[i]**2+JJ**2;l=l+np.log(FF*np.exp(-.5*(v[i]-GG-KK*s[i])**2/q)/np.sqrt(2*np.pi*q)+(1-FF)/2000)
    return l
def summ(l):
    p=np.exp(l-l.max()).sum((1,2,3));p/=p.sum();c=np.cumsum(p);i0=np.argmin(abs(K));return [float(np.interp(x,c,K)) for x in(.025,.16,.5,.84,.975)],float(np.log(p[K>0].mean()/p[i0])),float(l.max()-l[i0].max())
if __name__=='__main__':
    O={}
    for nm,m in(('valid',d.valid.values),('all',np.ones(25,bool)),('flagged only',~d.valid.values)):
        for k in(1,2):
            a=summ(L(k*P,T,v[m],e[m],t[m]));r=[]
            for x in np.linspace(0,k*P,100,endpoint=False)[1:]:r.append(summ(L(k*P,T+x,v[m],e[m],t[m]))[1:])
            r=np.array(r);O[f'{nm} P{k}']=dict(K=a[0],lnB=a[1],gain=a[2],clock_share=float((r[:,1]>=a[2]).mean()));print(nm,m.sum(),'P x',k,'K',np.round(a[0],1),'lnB(K>0 vs 0) %.2f gain %.2f'%a[1:],'clock controls as good (either sign)',(r[:,1]>=a[2]).mean(),'(K>0)',(r[:,0]>=a[1]).mean(),flush=True)
    rng=np.random.default_rng(1);m=d.valid.values
    for nm,m in(('valid',d.valid.values),('all',np.ones(25,bool))):
        b=summ(L(P,T,v[m],e[m],t[m]))[1];c=[]
        for i in range(300):p=rng.permutation(m.sum());c.append(summ(L(P,T,v[m][p],e[m][p],t[m]))[1])
        print(nm,'shuffled velocities as good',np.mean(np.array(c)>=b),flush=True);O[f'{nm} shuffle']=float(np.mean(np.array(c)>=b))
    json.dump(O,open('vel2.json','w'),indent=1)
