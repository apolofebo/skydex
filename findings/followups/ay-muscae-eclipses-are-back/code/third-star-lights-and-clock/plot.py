"""Numbers and curves for the plot."""
import numpy as np,json,mc
from mc import *
y=np.r_[np.arange(1895,1950,2.5),np.arange(1955,2020,10),np.arange(2020,2060,2.)]
o={}
for nm,i in(('third',1),('none',3)):
    F=np.load(f'mc_{i}.npy');F=F[:4000];C=np.array([[depth(ci(F,np.array([a]))[:,0],F[:,4])] for a in y])[:,0];lp=mc.make(L0=None if i==1 else(.005,.005));b=F[lp(F).argmax()][None,:]
    o[nm]=[[float(a),round(float(depth(ci(b,np.array([a]))[:,0],b[:,4])[0]),4)] for a in y];o[nm+'_lo']=[[float(a),*np.percentile(c,[2.5,97.5]).round(3).tolist()] for a,c in zip(y,C)];print(nm,b.round(3),o[nm])
o['plates']=[[p[0],round(p[1],3),round(p[2],3)] for p in pl];json.dump(o,open('plot.json','w'))
Z=np.load('trip3.npy');ok=(Z[:,5]<36)&(Z[:,2]>1)&(Z[:,2]<6);print('allowed',ok.sum(),'P2',np.percentile(Z[ok,0],[2.5,16,50,84,97.5]).round(0),'mass',np.percentile(Z[ok,2],[16,50,84]).round(1),'tilt',np.percentile(Z[ok,3],[2.5,50,97.5]).round(0),'K3',np.percentile(Z[ok,10],[16,50,84]).round(0),'max P2 any mass<12',Z[:,0].max(),'rate',np.percentile(abs(Z[ok,7]),[16,50,84]).round(2))
wob=abs(Z[:,4]-Z[:,9])*Z[:,8]*.8214;print('wobble mas',np.percentile(wob[ok],[10,50,90]).round(2),'below .08:',(wob[ok]<.08).mean().round(2));k=ok&(wob<.08);print('with that P2',np.percentile(Z[k,0],[2.5,50,97.5]).round(0),'L3-mu',np.percentile(Z[k,9],[16,50,84]).round(2),k.sum(),'near 178',(k&(abs(Z[:,0]-178)<10)).sum())
json.dump(dict(P2=np.percentile(Z[ok,0],[2.5,50,97.5]).tolist(),mass=np.percentile(Z[ok,2],[16,50,84]).tolist(),tilt=np.percentile(Z[ok,3],[2.5,50,97.5]).tolist(),n=int(ok.sum())),open('trip3.json','w'))
