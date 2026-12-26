"""size limits for unseen moons from the ring waves (S/N 11 = the level reached by data with random phases)"""
import sys; sys.path.insert(0,'work/wC'); import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from wf import *
from scipy.interpolate import interp1d
B=np.load(W+'mf_real.npy'); ns,sn,am,lon,den=B.T; aa=np.linspace(38000,80000,200001); na=np.degrees(meanmotion(aa))*86400; a=interp1d(-na,aa,fill_value='extrapolate')(-ns)
T=11.; R=(T/np.sqrt(np.maximum(den,1e-12))/a**2/4.825e-14)**(1/3.); np.savez(W+'moon_limits.npz',a=a,ns=ns,R=R,sn=sn)
o=np.argsort(a); a,R,ns,sn=a[o],R[o],ns[o],sn[o]
print('threshold S/N',T,'; orbits',a.min().round(),'to',a.max().round())
for lo,hi in ((41500,51500),(51500,60000),(60000,70000),(46600,49300)):
    s=(a>lo)&(a<hi); print('%d-%d km: median radius limit %.1f km, 10%% of orbits better than %.1f km, best %.1f km; share of orbits where a 10 km moon would show: %.0f%%, 13 km: %.0f%%, 20 km: %.0f%%'%(lo,hi,np.median(R[s]),np.percentile(R[s],10),R[s].min(),*[100*np.mean(R[s]<x) for x in (10,13,20)]))
for nm,x,w in (('Gresh 1990 A',42900.8,2),('Gresh 1990 B',47166.0,2),('Horn 1988 no. 101',47984.1,1),('Chancia alpha',44825,20),('Chancia beta',45738,8),('S/2025 U1',56250,250),('French gamma outside 150-250',47826,50),('French gamma inside',47426,50)):
    s=np.abs(a-x)<=w; print('%-30s a=%.0f+-%.0f km: strongest S/N %.1f, radius limit best %.1f, median %.1f, worst %.1f km'%(nm,x,w,sn[s].max(),R[s].min(),np.median(R[s]),R[s].max()))
C1,INK,INK2='#257de0','#191919','#666666'; plt.rcParams.update({'font.size':11,'text.color':INK,'axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK2,'axes.edgecolor':'#cfcfcf','axes.grid':True,'grid.color':'#e6e6e6','axes.axisbelow':True,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','axes.titlelocation':'left','legend.frameon':False,'savefig.dpi':150})
fig,ax=plt.subplots(figsize=(13,5.6)); ed=np.arange(41000,70001,50); xc=(ed[:-1]+ed[1:])/2; md=[np.median(R[(a>=l)&(a<h)]) if ((a>=l)&(a<h)).any() else np.nan for l,h in zip(ed[:-1],ed[1:])]; ax.plot(xc,md,color=C1,lw=2,label='smallest moon the ring waves would reveal (1 g per cubic cm)')
for r,x in zip(RN,RA): 
    if r!='lambda': ax.axvline(x,color='#cfcfcf',lw=1,zorder=0); ax.text(x,43.3 if r=='gamma' else 41.2,r,ha={'eta':'right','6':'right','4':'left'}.get(r,'center'),va='bottom',fontsize=9,color=INK2)
for nm,x,y in (('Cordelia',49752,20.1),('Ophelia',53764,21.4),('S/2025 U1',56250,4.5),('Bianca',59165,25.7),('Cressida',61767,39.8)): ax.plot(x,y,'o',ms=9,color=INK,mec='white',mew=1.2); ax.text(x+(150 if nm=='Cordelia' else 260),y+(8 if nm=='Cordelia' else 0),nm,va='center',ha='center' if nm=='Cordelia' else 'left',fontsize=10,color=INK)
ax.plot(47381,4.6,'o',ms=9,mfc='white',mec=INK,mew=1.6); ax.text(47381,2.2,'light found between eta and gamma (candidate, too small to stir them)',va='center',ha='center',fontsize=10,color=INK); ax.set_ylim(0,41); ax.set_xlim(41000,63500); ax.set_xlabel('orbit radius of the moon (km)'); ax.set_ylabel('radius of the moon (km)'); ax.set_title('No unseen moon above the blue line stirs the rings (visits 1 and 2 together)',pad=34); ax.legend(loc='center right',bbox_to_anchor=(1.,.27)); fig.tight_layout(); fig.savefig(W+'fig7_unseen_moon_limits.png',bbox_inches='tight')
