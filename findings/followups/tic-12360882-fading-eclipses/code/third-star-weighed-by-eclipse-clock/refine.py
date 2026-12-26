# nbody_starts.json and first_solutions.json hold rough earlier solutions used as starting points
"""Best three-body solutions from many starting points."""
from nbody import *
import time
if __name__=='__main__':
    p=np.array(json.load(open('nbody_starts.json'))[0][2]);a=time.time();o1,i1=model(p,1);b=time.time();o2,i2=model(p,1,exact=True);print('fast %.3fs exact %.2fs'%(b-a,time.time()-b),'time difference min: max',abs((o1-o2)-(o1-o2).mean()).max()*1440,'tilt',abs(i1-i2).max())
    n=round((T0/4.97319159)-.4442);tc=(n+.4442)*4.97319159;S=[(x,f,60) for c,f,x in json.load(open('first_solutions.json'))[:60]]+[(x[:7]+[340.4]+x[8:11]+[TP],a[1],100) for c,a,x in json.load(open('nbody_starts.json'))]
    rng=np.random.default_rng(4)
    for dn in range(-170,190,20):
        for f in(0,1):
            for m in(84.3,95.7):
                for mu in(.12,.25):S.append(([4.9732,tc,-.3141,-.1024,m,dn,mu,340.4,.44,75.,354.3,TP],f,80))
    with Pool(14) as q:R=sorted(q.map(job,S,chunksize=1),key=lambda x:x[0])
    print('seconds',time.time()-a);json.dump(R,open('solutions.json','w'))
    for c,f,x in R[:25]:print(round(c,1),f,'mutual tilt %.1f'%mutual(x),dict(zip(NM,np.round(x,3).tolist())))
