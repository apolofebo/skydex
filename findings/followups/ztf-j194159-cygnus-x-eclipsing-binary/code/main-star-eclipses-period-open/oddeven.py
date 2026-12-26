"""Are the dips at 0 and 0.5 of 2.07 days equally deep in TESS? (and what the light does in between)"""
import numpy as np,json
from scipy.optimize import least_squares
d=np.genfromtxt('tess_raw.csv',delimiter=',')[1:];P0=2.06999;T0=58198.6065-56999.5
def series(col):
    X=[];Y=[];E=[];S=[]
    for s in np.unique(d[:,0]):
        q=d[d[:,0]==s];q=q[q[:,2]<np.percentile(q[:,2],80)];t,y=q[:,1],q[:,col];ph=((t-T0)/P0*2)%1;o=np.minimum(ph,1-ph)>.09;med=np.array([np.median(y[o&(abs(t-a)<.9)]) if (o&(abs(t-a)<.9)).sum()>8 else np.nan for a in t]);k=np.isfinite(med);t,y=t[k],(y-med)[k];sd=1.4826*np.median(abs(y));k=abs(y)<4.5*sd;X.append(t[k]);Y.append(y[k]);E.append(np.full(k.sum(),sd));S.append(np.full(k.sum(),s))
    return map(np.concatenate,(X,Y,E,S))
t,y,e,S=series(3)
def mod(p,t):
    P=P0+p[3];x=((t-T0-p[2])/P+.5)%1-.5;x2=((t-T0-p[2])/P)%1-.5;g=lambda x:np.exp(-.5*(x/p[4])**2);return -p[0]*g(x)-p[1]*g(x2)+p[5]+p[6]*np.cos(4*np.pi*x)
r=least_squares(lambda p:(y-mod(p,t))/e,[1.8,1.6,0,0,.02,0,0],x_scale=[.2,.2,.01,1e-5,.004,.1,.1],loss='soft_l1');cv=np.linalg.inv(r.jac.T@r.jac);er=cv.diagonal()**.5
print('A,B,dt,dP,width,c,ellip',r.x.round(5),er.round(5));D=r.x[0]-r.x[1];sD=(cv[0,0]+cv[1,1]-2*cv[0,1])**.5;print('difference',D,sD,D/sD)
