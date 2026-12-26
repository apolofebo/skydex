"""The rival: two equal stars, 6.05 days, each dip one star crossing the other. Star from the same magnitudes with half the light each."""
import numpy as np,json,shape as S
import host as H
from scipy.optimize import least_squares
H.M=H.M+2.5*np.log10(2);o,w=H.run(spec=False);O={n:H.q(o[:,i],w) for i,n in enumerate(['MH','age','EBV','M','R','T','lnrho'])};O['mag_misfit']=o[:,7].min();print({k:np.round(v,3).tolist() for k,v in O.items()})
lr=O['lnrho'][2];sl=max(.05,(O['lnrho'][3]-O['lnrho'][1])/2);P2=2*S.P0;loss=S.loss
def res(p,free=False):   # dT dP b lnrho u1 [diff]
    r=[]
    for h,m,t,f,s,B,off in S.ev:
        x=t-S.T0-p[0]-(m+h)*(S.P0+p[1]);P=2*(S.P0+p[1])
        ar=(S.G*2*np.exp(p[3])*P*P/(4*np.pi**2))**(1/3)   # two equal masses: total mass is twice one star's
        y=1-(0 if h else np.mean([.5*loss(np.hypot(p[2],2*np.pi*ar/P*(x+u)),1.,p[4]) for u in off],0));y=y*np.ones(len(t));W=B/s[:,None];co=np.linalg.lstsq(W*y[:,None],f/s,rcond=None)[0];r.append(f/s-W@co*y)
    return np.concatenate(r)
best=None
for b in(1.5,1.7,1.85):
    r=least_squares(lambda p:np.r_[res(p),(p[3]-lr)/sl,(p[4]-.27)/.08],[0,0,b,lr,.27],x_scale=[1e-3,1e-6,.02,.05,.1],bounds=([-.05,-3e-4,0,-4,0],[.05,3e-4,2,2,.8]))
    if best is None or r.cost<best.cost:best=r
p=best.x;x=np.arange(0,2,.02)/24;ar=(S.G*2*np.exp(p[3])*P2**2/(4*np.pi**2))**(1/3);O.update(misfit=2*best.cost,best=p.tolist(),a=ar*O['R'][2],K=float(2*np.pi*ar*O['R'][2]*695700/2/(P2*86400)*np.sqrt(1-(p[2]/ar)**2)));print(O['misfit'],p.round(4),'speed of each star km/s',O['K']);json.dump(O,open('twin.json','w'),indent=1)
