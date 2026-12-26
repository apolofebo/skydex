"""TESS on its own: period search, fold, odd against even orbits."""
import numpy as np,json
P=0.0466468378;T0=2458777.94543-2457000;EX={6:1800,43:600,44:600,45:600}
def load(s,key='psfraw'):
    z=np.load(f's{s}.npz');t=z['t'];f=z[key];bg=z['bg'];k=np.isfinite(f)&(bg<np.quantile(bg,.93));t,f=t[k],f[k];o=[]
    for u in np.unique(np.floor(t/.5)):
        m=np.floor(t/.5)==u
        if m.sum()<15:continue
        x=t[m]-t[m].mean();r=f[m]-np.polyval(np.polyfit(x,f[m],1),x);o.append((t[m],r))
    t=np.concatenate([a for a,_ in o]);r=np.concatenate([b for _,b in o]);sd=1.4826*np.median(abs(r));k=abs(r)<4.5*sd;return t[k],r[k],1.4826*np.median(abs(r[k])),EX.get(s,200)/86400
if __name__=='__main__':
    D={s:load(s) for s in(6,43,44,45,71,72,98)}
    for s,(t,r,sd,ex) in D.items():
        A=np.stack([np.cos(2*np.pi*k*(t-T0)/P)*np.sinc(k*ex/P) for k in(1,2,3)]+[np.sin(2*np.pi*k*(t-T0)/P)*np.sinc(k*ex/P) for k in(1,2,3)],1);x=np.linalg.lstsq(A,r,rcond=None)[0];C=np.linalg.inv(A.T@A)*sd**2;print(s,len(t),'sd %.2f'%sd,'cos1-3 sin1-3 (% of 27 e/s)',(100*x/27).round(2),'+-',(100*C.diagonal()**.5/27).round(2))
    H=[71,72,98];t=np.concatenate([D[s][0] for s in H]);r=np.concatenate([D[s][1] for s in H]);e=np.concatenate([np.full(len(D[s][0]),D[s][2]) for s in H])
    # periodogram on sectors 71+72 together, two harmonics
    k=t<3400;f=np.arange(2,100,1/60/4);w=1/e[k]**2;pw=np.zeros(len(f))
    for i,ff in enumerate(f):a=2*np.pi*ff*t[k];pw[i]=abs((w*r[k]*np.exp(1j*a)).sum())**2/w.sum()
    o=np.argsort(pw)[::-1][:8];print('peaks',[(f[i].round(3),pw[i].round(1)) for i in o],'median',np.median(pw))
    for per,n in((P,24),(2*P,24)):
        ph=((t-T0)/per+.5/n)%1;b=(ph*n).astype(int);w=1/e**2;m=np.bincount(b,r*w)/np.bincount(b,w);se=np.bincount(b,w)**-.5;print('fold',round(per*1440,2),'min',[(round(i/n,3),round(100*m[i]/27,1)) for i in range(n)],'+-',(100/27*se.mean()).round(2))
        if per>P:d=m[:12]-m[12:];c=((d/np.hypot(se[:12],se[12:]))**2).sum();print('odd-even chi2 %.1f of 12'%c)
