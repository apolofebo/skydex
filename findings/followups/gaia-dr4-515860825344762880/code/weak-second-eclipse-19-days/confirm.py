"""Mid-cycle eclipse: Gaia photometry, halves of the data, fine phase scan, and how often TESS and ZTF r agree by chance."""
import numpy as np,pandas as pd,json,half
from half import ev,zt,P,T0,sh
from multiprocessing import Pool
O={};g=pd.read_csv('gaia_epoch.csv');ph=((g.g_obs_time+2455197.5-2457000-T0)/P)%1
main=abs((ph+.5)%1-.5)*P<.8;u=(ph-.5)*P
for b in('g','rp','bp'):
    f=g[b+'_flux']/g[b+'_flux'][~main].median();ok=~main&np.isfinite(f);sd=1.4826*np.median(abs(f[ok]-1));i=ok&(abs(u)<.35);print(b,'scatter',round(sd,4),'points near mid-cycle',[(round(a,2),round(c,3)) for a,c in zip(u[i],f[i])]);O['gaia_'+b]=dict(scatter=sd,points=[(float(a),float(c)) for a,c in zip(u[i],f[i])],wider=[(float(a),float(c)) for a,c in zip(u[ok&(abs(u)<1)],f[ok&(abs(u)<1)])])
fine=np.arange(.46,.5601,.005);ctl=np.r_[np.arange(.07,.44,.01),np.arange(.57,.931,.01)]
def comb(r):
    r=np.array(r)
    if len(r)<3:return np.nan,np.nan
    w=1/np.maximum(r[:,3],.4)**2;return (r[:,2]*w).sum()/w.sum(),w.sum()**-.5
with Pool(6) as p:F=p.map(ev,fine);C=p.map(ev,ctl);M=comb(ev(0.))[0]
tf=np.array([comb(r)[0] for r in F])/M;tc=np.array([comb(r)[0] for r in C])/M
rf=np.array([zt(c,'zr')[0] for c in fine]);rc=np.array([zt(c,'zr')[0] for c in ctl]);gf=np.array([zt(c,'zg')[0] for c in fine]);gc=np.array([zt(c,'zg')[0] for c in ctl])
k=np.isfinite(tc);st,sr=np.std(tc[k]),np.std(rc);S=lambda a,b:(a/st+b/sr)/2**.5;sf,sc=S(tf,rf),S(tc[k],rc[k]);j=sf.argmax()
print('fine',[(round(a,3),round(b,3),round(c,3),round(d,2)) for a,b,c,d in zip(fine,tf,rf,sf)]);print('best phase',fine[j],'combined sigma',sf[j],'controls max',sc.max(),'at',ctl[k][sc.argmax()],'at .5',sf[abs(fine-.5).argmin()])
O.update(best_phase=float(fine[j]),combined_best=float(sf[j]),combined_half=float(sf[abs(fine-.5).argmin()]),control_max=float(sc.max()),control_n=int(k.sum()),tess_ratio=(float(tf[j]),float(st)),r_depth=(float(rf[j]),float(sr)),g_depth=(float(gf[j]),float(np.std(gc))),fine=[list(map(float,x)) for x in zip(fine,tf,rf,gf,sf)])
print('TESS each',[(int(r[1]),round(r[2],2),round(r[3],2)) for r in F[j]]);O['tess_each']=[list(map(float,r[1:])) for r in F[j]]
z0=half.z.copy();mid=z0.hjd.median()
for nm,m in(('first half',z0.hjd<mid),('second half',z0.hjd>=mid),('field 808',z0.field==808),('field 809',z0.field==809)):half.z=z0[m];a=zt(fine[j],'zr');print(nm,np.round(a,3));O['r_'+nm]=list(map(float,a))
half.z=z0
main_r=zt(0,'zr');main_g=zt(0,'zg');O['main_r'],O['main_g']=list(map(float,main_r)),list(map(float,main_g));O['ratios']=dict(g=O['g_depth'][0]/main_g[0],r=O['r_depth'][0]/main_r[0],tess=O['tess_ratio'][0],errs=[O['g_depth'][1]/main_g[0],sr/main_r[0],st]);print(O['ratios'])
from scipy.optimize import brentq
B=lambda T,lo,hi:(lambda l:(1/l**4/(np.exp(1.4388e7/l/T)-1)).sum())(np.linspace(lo,hi,200));O['T2']={}
for T1 in(5660,7000,9000):O['T2'][T1]={b:[brentq(lambda T:B(T,lo,hi)/B(T1,lo,hi)-max(1e-4,O['ratios'][b]+s*O['ratios']['errs'][i]),1200,T1) for s in(-1,0,1)] for b,i,lo,hi in(('r',1,560,720),('tess',2,600,1000))};print(T1,O['T2'][T1])
for m in(1.5,2.5,4):a=4.2083*P**(2/3)*m**(1/3);print('total mass',m,'a',a,'R1+R2 at least',a*2*np.pi*.41/P);O[f'Rsum_min_{m}']=a*2*np.pi*.41/P
fz=[]
for c in np.arange(-.97,.98,.06):
    for b in('zr',):
        q=z0[z0.filtercode==b];v=(((q.hjd-2457000-T0)/P-.5+.5)%1-.5)*P-(fine[j]-.5)*P;w=abs(v-2*c)<.12
        if w.sum()>3:fz.append((2*c,q.f[w].mean(),q.f[w].std()/w.sum()**.5))
np.savetxt('zr_half_fold.csv',np.array(fz),'%.4f',',',header='days,flux,err',comments='')
json.dump(O,open('confirm.json','w'),indent=1,default=float)
