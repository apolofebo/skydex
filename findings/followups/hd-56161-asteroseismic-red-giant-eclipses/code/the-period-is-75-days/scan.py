"""Best orbit of the giant at every trial period, the entry's two periods, made-up data."""
import numpy as np,json
from orb import rv,t,v1
from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor
def one(a):
    P,y,wide=a;b=None
    for e in((.05,.4,.75) if wide else(.1,.6)):
        for T in np.arange(0,1,.125 if wide else .25):
            for w in((0,1.57,3.14,4.71)):
                z=least_squares(lambda x:rv(t,x[0],x[1],min(abs(x[2]),.95),x[3],x[4])+x[5]-y,[P,T*P,e,w,30,19],x_scale=[P*1e-3,P/10,.1,.5,5,5],max_nfev=60,bounds=([P*.995,-9e3,-.95,-99,-200,-200],[P*1.005,9e3,.95,99,200,200]))
                q=(2*z.cost/52)**.5
                if b is None or q<b[0]:b=(q,z.x.tolist())
    return b
if __name__=='__main__':
    rng=np.random.default_rng(3);out={}
    with ProcessPoolExecutor(8) as p:
        L=[74.66*k for k in(.25,1/3,.5,2/3,1,1.5,2,3,4,5)]
        for P,b in zip(L,p.map(one,[(P,v1,True) for P in L])):print('P %.2f rms %.2f km/s e %.2f K %.1f'%(P,b[0],abs(b[1][2]),b[1][4]),flush=True);out['%.2f'%P]=b[0]
        c=[b[0] for b in p.map(one,[(74.66,rng.permutation(v1),False) for _ in range(40)],chunksize=4)];print('40 shuffled at 74.66: best rms %.1f'%min(c));out['shuf']=min(c)
    json.dump(out,open('scan.json','w'))
