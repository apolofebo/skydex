"""Times of the eight eclipses in TESS sector 46: shared shape (smooth dip), free time and free depth each; local straight line."""
import numpy as np,json
from scipy.optimize import least_squares
P=3.172496;O={}
for col in('ap1.6','ap2.3','psf'):
    z=np.load('s46.npz');t=z['t']+56999.5;y=z[col];D=[]
    c0=53845.3124+.00485*((59570-56000)/3652.5)**2
    for n in range(int((t[0]-c0)//P),int((t[-1]-c0)//P)+2):
        c=c0+n*P;m=abs(t-c)<.21
        if m.sum()>45 and (abs(t-c)<.03).sum()>6:D.append((n,t[m]-c,y[m]/np.median(y[m])))
    k=len(D);sm=(np.arange(5)-2)/5*600/86400
    def dip(x,w,g):u=(x[:,None]+sm)/w;return np.exp(-np.abs(u)**g).mean(1)
    def res(p,raw=0,free=1):
        r=[]
        for i,(n,x,f) in enumerate(D):
            A=np.c_[np.ones(len(x)),x,x*x,-dip(x-p[2+i],p[0],p[1])];q=np.linalg.lstsq(A,f,rcond=None)[0];r.append(f-A@q)
        return r if raw else np.concatenate(r)
    q=least_squares(res,np.r_[.025,2,np.zeros(k)],x_scale=np.r_[.01,1,np.full(k,.003)],bounds=(np.r_[.008,1,np.full(k,-.03)],np.r_[.08,6,np.full(k,.03)]))
    s=1.05*np.median(abs(np.diff(np.concatenate(res(q.x,1)))));C=np.linalg.inv(q.jac.T@q.jac)*np.std(q.fun)**2
    T=q.x[2:]*1440;E=np.diag(C)[2:]**.5*1440;N=np.array([d[0] for d in D]);w=1/E;A=np.c_[np.ones(k),N-N.mean()];b=np.linalg.lstsq(A*w[:,None],T*w,rcond=None)[0];r=T-A@b
    print(col,'width h',q.x[0]*24,'shape',q.x[1],'noise',np.std(q.fun),'times (min)',T.round(1),'+-',E.round(1),'chi2 on own clock %.1f of %d, on fixed period %.1f of %d'%(((r*w)**2).sum(),k-2,(((T-np.average(T,weights=w**2))*w)**2).sum(),k-1),'slope min/cycle %.2f'%b[1])
    O[col]=dict(n=N.tolist(),t=T.tolist(),e=E.tolist())
json.dump(O,open('times.json','w'))
