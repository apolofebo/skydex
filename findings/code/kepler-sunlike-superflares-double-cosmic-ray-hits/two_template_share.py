"""share of real flares among the published ones from the pixel test, with the leak of false ones measured on placebo pairs"""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd, glob
from est import load
d,P,ci,ti,R=load('pf_star')
T=[]
for f in sorted(glob.glob('loc/placstar_*.parquet')):
    x=pd.read_parquet(f); x=x[x.lag>1]; T.append(x)
T=pd.concat(T,ignore_index=True); I=np.full((len(T),12,3),np.nan)
for i,x in enumerate(T.inj):
    x=np.array(x,float).reshape(-1,3); I[i,:len(x)]=x
c=np.minimum(T.cP,T.cO).values; cj=np.fmin(I[:,:,0],I[:,:,1]); n=np.isfinite(cj).sum(1); rng=np.random.default_rng(3); T['p']=((cj>=c[:,None]).sum(1)+rng.random(len(T)))/(1+n); T['TC']=c-T.c1
ci0=ci; cd=np.minimum(d.cP,d.cO).values; nn=np.isfinite(ci).sum(1); d['p']=((ci>=cd[:,None]).sum(1)+rng.random(len(d)))/(1+nn)
for j in range(12):
    x=ci[:,j]; q=np.delete(ci,j,1); P[:,j]=np.where(np.isfinite(x),((q>=x[:,None]).sum(1)+rng.random(len(d)))/(1+np.isfinite(q).sum(1)),np.nan)
print('placebo pairs that pass the paper steps:',len(T)); b=np.array([0,.05,.1,.2,.3,.45,.6,.8,1.0001]); 
print('p histogram, published ',np.histogram(d.p,b)[0]/len(d)); print('p histogram, placebo   ',np.histogram(T.p,b)[0]/len(T)); pl=P[np.isfinite(P)]; print('p histogram, planted   ',np.histogram(pl,b)[0]/len(pl))
print('one-pixel better: published %.2f placebo %.2f planted %.3f'%((d.TC>0).mean(),(T.TC>0).mean(),(ti[np.isfinite(ti)]>0).mean()))
# 2-D template fit: p bins x sign of TC, matched in brightness of the fainter reading
def hist(p,tc): return np.array([np.histogram(p[tc<0],b)[0],np.histogram(p[(tc>=0)],b)[0]]).ravel().astype(float)
Hd=hist(d.p.values,d.TC.values); Hf=hist(T.p.values,T.TC.values)+0.3
jj=np.isfinite(P); Ht=hist(P[jj],ti[jj]); Hf/=Hf.sum(); Ht/=Ht.sum()
F=np.linspace(0,1,1001); L=np.array([(Hd*np.log(x*Ht+(1-x)*Hf+1e-12)).sum() for x in F]); k=L.argmax(); ok=F[L>L[k]-0.5]; print('share real (pixels only): %.3f (%.3f to %.3f) -> %.0f flares'%(F[k],ok[0],ok[-1],F[k]*len(d)))
np.savez('mix_tmpl.npz',Hf=Hf,Ht=Ht,b=b)
# empirical template: flares proven by the light curve alone (third and fourth readings still high)
o=pd.read_parquet('loc/pf_real.parquet').set_index('id'); Z=np.full((len(d),64),np.nan)
for i,x in enumerate(o.res.reindex(d.index)):
    if x is not None and not np.isscalar(x): Z[i]=x
z3,z4,z5=Z[:,26],Z[:,27],Z[:,28]
print('third reading above 3 sigma: published %d; share by p bin'%np.nansum(z3>3))
for lab,m in (('3rd > 3 sigma',z3>3),('3rd > 3 and 4th > 1.5',(z3>3)&(z4>1.5)),('3rd > 5 sigma',z3>5)):
    print(lab,m.sum(),'p hist',(np.histogram(d.p[m],b)[0]/m.sum()).round(2),' one-pixel better %.2f'%(d.TC[m]>0).mean(),'p<0.05 & one-pixel better:',((d.p[m]<.05)&(d.TC[m]>0)).sum())
E=hist(d.p.values[(z3>3)],d.TC.values[(z3>3)])+0.2; E/=E.sum()
L=np.array([(Hd*np.log(x*E+(1-x)*Hf+1e-12)).sum() for x in F]); k=L.argmax(); ok=F[L>L[k]-0.5]; print('share real with the template from light-curve proven flares: %.3f (%.3f to %.3f) -> %.0f'%(F[k],ok[0],ok[-1],F[k]*len(d)))
# how many of the light-curve proven flares are expected by noise alone
print('third reading below -3 sigma (noise + dips):',np.nansum(z3<-3),' fourth above 3:',np.nansum(z4>3),' below -3:',np.nansum(z4<-3))
x=d[(z3>3)&(d.p<.05)&(d.TC>0)]; print(x[['kic','quarter','t','cP','cO','c1','ndof','snr0','snr1','TC']].head(20).round(1).to_string())
