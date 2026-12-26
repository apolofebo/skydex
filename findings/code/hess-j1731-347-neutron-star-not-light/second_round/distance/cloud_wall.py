import sys; sys.path.insert(0,'work/absorption_map/scripts')
from geom import *; import pandas as pd; from scipy.spatial import cKDTree; from scipy.optimize import minimize
B='work/break_wall/data/'; x0,y0=tan(263.01421,-34.75461)
v=pd.read_csv(B+'vvv.csv',usecols=['ra','de','phot_j_mean_mag','phot_h_mean_mag','phot_ks_mean_mag','ks_n_det','h_n_det']); v=v[(v.ks_n_det>10)&np.isfinite(v.phot_h_mean_mag)]; vx,vy=tan(v.ra.values,v.de.values); K=v.phot_ks_mean_mag.values-.05; H=v.phot_h_mean_mag.values-.04; hk=H-K
step=.5; g=np.arange(-20,20.01,step); X,Y=np.meshgrid(g+x0,g+y0); inn=np.hypot(X-x0,Y-y0)<19.5
s=(K>12)&(K<15.5)&(hk>0)&(hk<4); tr=cKDTree(np.c_[vx[s],vy[s]]); h=hk[s]
idx=tr.query_ball_point(np.c_[X.ravel(),Y.ravel()],.75); T=np.array([np.percentile(h[i],60) if len(i)>4 else np.nan for i in idx]).reshape(X.shape); N=np.array([len(i) for i in idx]).reshape(X.shape)
AT=(T-.17)/.053; print('A_tot map percentiles',np.nanpercentile(AT[inn],[5,25,50,75,90,95,99]).round(1),'stars per aperture',np.percentile(N[inn],[5,50]))
pts=np.c_[X.ravel(),Y.ravel()]; Lp=np.full(len(pts),-1)
for q in sorted(polys): Lp[Path(polys[q]).contains_points(pts)&(Lp<0)]=q
Lp=Lp.reshape(X.shape); NW=(14,19,20); EA=(3,4,12,16,17,18)
for q in range(22): print(q,'NH pub',TAB[q][1],'A_tot median',np.nanmedian(AT[Lp==q]).round(1),'16-84',np.nanpercentile(AT[Lp==q],[16,84]).round(1),'area',round((Lp==q).sum()*step**2,1))
np.savez(B+'atot.npz',X=X,Y=Y,AT=AT,L=Lp,N=N)
d=pd.read_pickle(B+'stars.pkl'); full=pd.read_csv(B+'dr4p.csv')
def pix(x,y,M): i=np.clip(np.round((y-y0+20)/step).astype(int),0,M.shape[0]-1); j=np.clip(np.round((x-x0+20)/step).astype(int),0,M.shape[1]-1); return M[i,j]
full['x'],full['y']=tan(full.ra.values,full.dec.values); full['p']=full.parallax-full.tentative_parallax_bias; full['ep']=full.parallax_error; full=full[(full.ruwe<1.4)&(np.hypot(full.x-x0,full.y-y0)<19.5)]
full['AT']=pix(full.x.values,full.y.values,AT); full['L']=pix(full.x.values,full.y.values,Lp); full.to_pickle(B+'full.pkl')
ed=np.array([.5,.8,1.1,1.3,1.45,1.6,1.75,1.9,2.05,2.2,2.4,2.7,3.2,4.])
for sn in (6,10):
    f=full[full.p/full.ep>sn]; dd=1/f.p
    print('S/N',sn,'Gaia only (no colours). bins',ed)
    ref=(AT<np.nanpercentile(AT[inn],50))&inn; Ar=ref.sum()*step**2; hi=np.nanpercentile(AT[inn],50); nr=np.histogram(dd[f.AT<hi],ed)[0]; print('ref area',Ar,'n',nr)
    for nm,mp,ms in [(f'AT {a}-{b}',inn&(AT>=a)&(AT<b),(f.AT>=a)&(f.AT<b)) for a,b in ((hi,14),(14,18),(18,24),(24,99))]+[('NW regs',np.isin(Lp,NW),f.L.isin(NW)),('NW & AT<14',np.isin(Lp,NW)&(AT<14),f.L.isin(NW)&(f.AT<14)),('NW & AT>=14',np.isin(Lp,NW)&(AT>=14),f.L.isin(NW)&(f.AT>=14)),('r14',Lp==14,f.L==14),('r19',Lp==19,f.L==19),('r20',Lp==20,f.L==20),('East',np.isin(Lp,EA),f.L.isin(EA))]:
        A=mp.sum()*step**2; n=np.histogram(dd[ms],ed)[0]; print(f'{nm:14s} area {A:6.1f} n',n,'rel',(n/A/(nr/Ar)).round(2))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,a=plt.subplots(1,3,figsize=(17,5.5)); f=full[(full.p/full.ep>6)]; dd=1/f.p
for k,(lo,hi_) in enumerate(((1.3,1.7),(1.7,2.1),(2.1,3.0))):
    im=a[k].pcolormesh(X-x0,Y-y0,AT,vmin=5,vmax=30,cmap='Greys'); m=(dd>lo)&(dd<hi_); a[k].plot(f.x[m]-x0,f.y[m]-y0,'r.',ms=4); a[k].set_xlim(20,-20); a[k].set_ylim(-20,20); a[k].set_title(f'{lo}-{hi_} kpc'); a[k].set_aspect('equal')
    for q in polys: p=np.vstack([polys[q],polys[q][:1]]); a[k].plot(p[:,0]-x0,p[:,1]-y0,'c-' if q in NW else 'b-',lw=1.2)
    plt.colorbar(im,ax=a[k])
plt.tight_layout(); plt.savefig(B+'../map.png',dpi=65)
