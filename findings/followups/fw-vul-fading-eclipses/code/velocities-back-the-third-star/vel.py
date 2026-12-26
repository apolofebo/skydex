"""FW Vul: 33 Gaia velocities. Each visit measured one of the two stars (which one is not told). Does the pair's average velocity follow the 589-day orbit?"""
import numpy as np,pandas as pd,json
from scipy.optimize import minimize
P,T0=4.526148,58689.7306
v=pd.read_csv('rv.csv');v=v[v.valid].copy();v['m']=v.t+55197.;ph=((v.m.values-T0)/P)%1;S=np.sin(2*np.pi*ph);y,e=v.v.values,v.e.values;tj=v.m.values-57936.375
P3,E3,W3,T3=588.928,.52878,np.radians(206.0611),270.219;PLX,A3,I3=.791246,.351488,np.radians(97.6176)
def kep(M,e):
    E=M+e*np.sin(M)
    for _ in range(40):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
K3=2*np.pi*A3/PLX*np.sin(I3)/(P3/365.25)*4.74047/np.sqrt(1-E3**2)
def out(t,p=P3,e=E3,w=W3,tp=T3):E=kep(2*np.pi*(t-tp)/p,e);f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return np.cos(f+w)+e*np.cos(w)   # 1 = half range
def nll(p,y,S,e,O,use):
    """mean, K1, K2, strength of the outer swing (km/s), log extra scatter, share of star 1; 3% strays"""
    g,k1,k2,a,ls,q=p;s=np.hypot(e,np.exp(ls));f=1/(1+np.exp(-q));N=lambda m:np.exp(-.5*((y-m)/s)**2)/s/2.5066;b=g+a*O;L=.97*(f*N(b-k1*S)+(1-f)*N(b+k2*S))+.03/400
    return -np.log(L[use]).sum()+.5*((k1-110)/60)**2*0
def fit(y,O,use,free=True,S=S,e=e,a0=(0,9,-9)):
    best=None
    for a in(a0 if free else(0,)):
        for k1,k2 in((95,95),(80,115),(115,80)):
            for g in(0,10):
                f=(lambda p:nll(p,y,S,e,O,use)) if free else (lambda p:nll(np.r_[p[:3],0,p[3:]],y,S,e,O,use))
                x0=[g,k1,k2]+([a] if free else[])+[1.5,0]
                r=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=2500,maxfev=2500,xatol=.01,fatol=.005))
                if best is None or r.fun<best.fun:best=r
    return best
if __name__=='__main__':
    print('Gaia orbit predicts a half range of %.2f km/s'%K3);O=out(tj);R={}
    for nm,use in(('all',np.ones(len(y),bool)),('away from the eclipses',abs(S)>.35)):
        n=fit(y,O,use,False);f=fit(y,O,use);print(nm,use.sum(),'no swing: -lnL %.2f'%n.fun,n.x.round(1),'| free swing: -lnL %.2f'%f.fun,f.x.round(1))
        G=np.arange(-24,24.1,2);pr=[min(minimize(lambda p:nll(np.r_[p[:3],a,p[3:]],y,S,e,O,use),np.r_[x[:3],x[-2:]],method='Nelder-Mead',options=dict(maxiter=1500)).fun for x in(n.x,f.x)) for a in G];print('  strength against -lnL',[(int(a),round(b-min(pr),1)) for a,b in zip(G,pr)]);R[nm]=dict(none=[n.fun,n.x.tolist()],free=[f.fun,f.x.tolist()],profile=[G.tolist(),pr])
    x=np.array(R['all']['free'][1]);b=x[0]+x[3]*O;r1,r2=y-b+x[1]*S,y-b-x[2]*S;print(pd.DataFrame(dict(m=v.m.values,ph=ph,v=y,star=np.where(abs(r1)<abs(r2),1,2),left=np.where(abs(r1)<abs(r2),r1,r2),O=O)).round(2).to_string());json.dump(R,open('vel.json','w'))
