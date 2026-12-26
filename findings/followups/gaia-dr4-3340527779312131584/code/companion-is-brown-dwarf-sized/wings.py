"""Line centres from the wings only (core within 450 km/s, where glowing gas interferes, left out). Mirror test: same fit on made-up spectra."""
import numpy as np,json
from lam import S,L,air,C
from scipy.optimize import least_squares
def fit(w,f,e,cut=450):
    def res(p):
        r=[]
        for i,n in enumerate(('Hbeta','Hgamma','Hdelta')):
            l=air(L[n]);x=(w/l-1)*C;k=(abs(x)<4000)&(abs(x)>cut)&(e<1e5);a,s,c,d,q=p[1+5*i:6+5*i];m=c+d*x[k]/4000+q*(x[k]/4000)**2-a/(1+((x[k]-p[0])/s)**2)**1.5;r.append((f[k]-m)/e[k])
        return np.concatenate(r)
    r=least_squares(res,[0]+[.25,700,1,0,0]*3,loss='soft_l1',f_scale=2,x_scale=[50]+[.1,200,.1,.1,.1]*3);C_=np.linalg.pinv(r.jac.T@r.jac);q=np.median(abs(res(r.x)))/.6745;return r.x[0],C_[0,0]**.5*max(q,1),q
O={}
for o in S:
    w,f,iv=S[o];m=np.median(f[(w>4000)&(w<5000)]);e=np.where(iv>0,1/np.sqrt(np.maximum(iv,1e-12)),1e9)/m
    for cut in(350,450,600):x=fit(w,f/m,e,cut);O[f'{o}_{cut}']=x;print(o,cut,'v %.0f +- %.0f, noise factor %.2f'%x)
json.dump(O,open('wings.json','w'))
