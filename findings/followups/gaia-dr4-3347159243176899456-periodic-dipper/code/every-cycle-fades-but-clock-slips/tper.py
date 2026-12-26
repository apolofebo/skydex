"""TESS: blind period and phase in each sector, for the dipper and for each neighbour fitted with it."""
import numpy as np,json,glob,os
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from per import power
from clock import ph
C=json.load(open('clock.json'));P=C['P'];S=[s for s in(6,33,43,44,45,71,72) if os.path.exists(f'l{s}.npz')];fig,ax=plt.subplots(len(S),1,figsize=(15,3*len(S)));O=[]
F=np.arange(.1,3,.002)
for a,s in zip(np.atleast_1d(ax),S):
    z=np.load(f'l{s}.npz');t=z['t'];bg=z['bg'];ok=bg<np.median(bg)*1.6+20
    b=np.floor(t/.0834);u=np.unique(b[ok]);T=np.array([t[ok&(b==k)].mean() for k in u])
    for i,n in enumerate(z['near']):
        y=np.array([np.median(z['q'][i][ok&(b==k)]) for k in u]);x=(T-T.mean())/13;sl=np.polyval(np.polyfit(x,y,2),x);r=(y-sl).argsort().argsort()/len(y)-.5;p=power(T,r,F,1);j=p.argmax()
        if n.endswith('899456'):
            q,am=ph(T,-r,P);sh=(q-C['t0']/P+.5)%1-.5;Z=[]
            for c in np.array_split(np.arange(len(T)),4):Z.append(round(float((ph(T[c],-r[c],P)[0]-C['t0']/P+.5)%1-.5),2))
            O.append([s,float(T.mean()),float(1/F[j]),float(p[j]),float(sh),Z]);a.plot(T,y,'k.-',ms=3,lw=.5);a.set_title(f'S{s}')
            for k in range(int(T[0]/P),int(T[-1]/P)+2):
                c=C['t0']+k*P-np.floor(C['t0']/P)*P
                if T[0]<c<T[-1]:a.axvline(c,color='r',lw=.5)
        print(s,n[-6:],'period %.3f power %.2f'%(1/F[j],p[j]),'at 1.593: %.2f'%power(T,r,np.array([1/P]),1)[0],('faintest at phase %.2f, quarters %s'%(O[-1][4],O[-1][5])) if n.endswith('899456') else '')
plt.tight_layout();plt.savefig('t.png',dpi=50);json.dump(O,open('tper.json','w'))
