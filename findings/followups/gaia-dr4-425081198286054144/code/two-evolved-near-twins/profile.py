"""The size ratio is poorly fixed by partial eclipses: best fit at each fixed ratio, with what it implies for the light shares."""
import numpy as np,json,orbit as o
from scipy.optimize import least_squares
from multiprocessing import Pool
D=o.load()
def one(k):
    best=None;I=[i for i in range(o.ND) if i!=3]
    for ci in(.02,.055):
        for L in(.5,.65):
            q=o.p0.copy();q[3]=k;q[4]=ci;q[7:14]=L
            def full(y):x=q.copy();x[I]+=y*o.sc[I];return x
            r=least_squares(lambda y:np.r_[o.resid(full(y),D),o.prior(full(y))],np.zeros(o.ND-1),loss='soft_l1',f_scale=2.,bounds=((o.lo-q)[I]/o.sc[I],(o.hi-q)[I]/o.sc[I]))
            if best is None or r.cost<best[0]:C=np.linalg.pinv(r.jac.T@r.jac);best=(r.cost,full(r.x),C*np.outer(o.sc[I],o.sc[I]))
    ix=[I.index(i) for i in [2]+list(range(7,14))];return [k,2*best[0]]+best[1][[2,4]+list(range(5,14))].tolist(),best[2][np.ix_(ix,ix)].tolist()
if __name__=='__main__':
    K=np.r_[.4,.5,.6,.7,.8,.9,1.,1.1,1.2,1.35,1.5,1.7,1.9,2.1,2.4,2.8]
    with Pool(8) as p:R=p.map(one,K)
    for r,_ in R:print(np.round(r,4))
    json.dump(dict(cols=['k','chi2','s','cosi','h','kk']+['L_'+b for b in o.B],rows=[r for r,_ in R],cov=[c for _,c in R]),open('profile.json','w'))
