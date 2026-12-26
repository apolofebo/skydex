import numpy as np
from scipy.stats import norm
L=np.loadtxt('lnL_D.txt')
def q(x,w,p=(.025,.16,.5,.84,.975)):
    i=np.argsort(x); c=np.cumsum(w[i]); c/=c[-1]; return np.round(np.interp(p,c,x[i]),2)
c=[np.load(f'chains/{a}_a.npz')['ch'].astype(float) for a in 'cn']
iM,iD=1,4
def run(tag,f):
    X=[];W=[];E=[]
    for z in c:
        D=z[:,iD]; w=np.exp(f(D)-np.interp(D,L[:,0],L[:,1])); X.append(z); W.append(w/w.sum()); E.append(int(w.sum()**2/(w**2).sum()))
    X=np.concatenate(X); W=np.concatenate(W); M=X[:,iM]; print('%-22s'%tag,'M',q(M,W),'R',q(X[:,2],W),'D',q(X[:,iD],W),'P<1 %.2f P<1.17 %.2f'%(W[M<1].sum()/W.sum(),W[M<1.17].sum()/W.sum()),'n',E)
run('main',lambda D:np.interp(D,L[:,0],L[:,1])); run('flat',lambda D:0*D)
for nm,m,s,x in (('NW wall, X-ray 5.4',1.96,.08,5.4),('NW wall, X-ray 2',1.96,.08,2.),('dark half, 5.4',1.83,.11,5.4),('dense cloud 5.4',2.01,.085,5.4)):
    run(nm,lambda D:np.log(np.exp(-x)+(1-np.exp(-x))*norm.cdf(D,m,s)))
run('contact 1.96+-.08',lambda D:-.5*((D-1.96)/.08)**2)
