"""Own eclipse times in TESS: smooth dip with shared length per kind, free time and depth per eclipse, straight line below."""
import numpy as np,json
from scipy.optimize import least_squares
P,T0=4.526148,58689.7306;O={};CAD={14:1800,41:600,54:600}
for col in('psf','ap1.0','ap1.6'):
    D=[]
    for s in CAD:
        z=np.load(f's{s}.npz');t=z['t']+56999.5;y=z[col];bg=z['bg'];ok=bg<np.median(bg)*1.8+30
        for k,ph in((0,0.),(1,.4967)):
            for n in range(int((t[0]-T0)/P)-1,int((t[-1]-T0)/P)+2):
                c=T0+P*(n+ph);m=(abs(t-c)<.26)&ok;f=.52*86400/CAD[s]
                if m.sum()<.8*f:continue
                D.append((s,k,n,t[m]-c,y[m]/np.median(y[m]),c))
    def dip(x,H,q,cad):
        o=(np.arange(7)-3)/7*cad/86400;u=np.clip(1-((x[:,None]+o)/H)**2,0,1);return (u**q).mean(1)
    def res(p,raw=0):
        r=[]
        for i,(s,k,n,x,f,c) in enumerate(D):
            d=dip(x-p[4+i],p[k],p[2+k],CAD[s]);A=np.c_[np.ones(len(x)),x,-d];q=np.linalg.lstsq(A,f,rcond=None)[0];r.append(f-A@q)
        return r if raw else np.concatenate(r)
    q=least_squares(res,np.r_[.097,.097,1.3,1.3,np.zeros(len(D))],x_scale=np.r_[.01,.01,.2,.2,np.full(len(D),.002)]);C=np.linalg.inv(q.jac.T@q.jac)*np.var(q.fun);E=np.diag(C)[4:]**.5*1440;T=q.x[4:]*1440;L=[]
    for s in CAD:
        for k in(0,1):
            i=[j for j,d in enumerate(D) if d[0]==s and d[1]==k]
            if i:w=1/np.hypot(E[i],.3)**2;L.append([s,k,float(np.mean([D[j][5] for j in i])),float((T[i]*w).sum()/w.sum()),float(max(w.sum()**-.5,np.std(T[i],ddof=1)/len(i)**.5 if len(i)>1 else 0)),len(i)])
    O[col]=L;print(col,'length h',(q.x[:2]*48).round(2));[print('  S%d %s  %.2f  late by %.2f +- %.2f min, %d eclipses'%(a[0],'main' if a[1]==0 else 'second',a[2],a[3],a[4],a[5])) for a in L]
json.dump(O,open('times.json','w'))
