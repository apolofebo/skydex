"""Build the fresh sample. Prints counts and calibration numbers only. The velocities along the line of sight are made in make_velocities.py."""
import numpy as np,pandas as pd,csv
from scipy.spatial import cKDTree
P=pd.read_pickle('raw/pairs0.pkl'); D=pd.read_pickle('raw/near.pkl')
flag=set()
for t in('NssAccelerationAstro','NssNonLinearSpectro','NssTwoBodyOrbit'): flag|=set(pd.read_pickle(f'raw/nss/{t}.pkl').source_id)
# mass from the magnitudes and masses of Chae et al.'s own 75 pairs
R=pd.read_csv('raw/gaia_purewb_3D_valueadded_basic75_corrected.csv')
x=np.r_[R['absMagG_A'],R['absMagG_B']]; y=np.log10(np.r_[R['M_A[Msun]'],R['M_B[Msun]']]); k=x>3; pc=np.polyfit(x[k],y[k],4); print('mass fit scatter dex',np.std(y[k]-np.polyval(pc,x[k])).round(4),x.min(),x.max())
mass=lambda MG:10**np.polyval(pc,np.clip(MG,3,11.5))
P['M']=mass(P.MG_A)+mass(P.MG_B)
# ridge line for main sequence
c,m=D.bp_rp.values,(D.phot_g_mean_mag-D.ag.fillna(0)+5*np.log10((D.parallax-D.tentative_parallax_bias.fillna(0))/100)).values
b=np.arange(.4,3.2,.1); mid=[]; 
for z in b:
    q=m[(np.abs(c-z)<.05)&(m>1.5+3.0*z-1.0)&(m<13)&(m<4+3.2*z+1)]; mid.append(np.median(q))
rid=lambda C:np.interp(C,b,mid)
P['dMS_A']=P.MG_A-rid(P.bp_rp_A); P['dMS_B']=P.MG_B-rid(P.bp_rp_B)
G,Ms,au=6.6743e-11,1.9884e30,1.496e11
P['lg']=np.log10(G*Ms*P.M/(P.s*au)**2); P['vc']=29.7847*np.sqrt(P.M/P.s)
P['nss']=P.source_id_A.isin(flag)|P.source_id_B.isin(flag)|(P.radial_velocity_origin_A!='all_source_rvs')|(P.radial_velocity_origin_B!='all_source_rvs')
n=pd.concat([P.source_id_A,P.source_id_B]).value_counts(); P['multi']=(P.source_id_A.map(n)>1)|(P.source_id_B.map(n)>1)
# crowding: co-moving stars within 1 pc projected
D=D[D.pmra_error<1].reset_index(drop=True); D['plx']=D.parallax-D.tentative_parallax_bias.fillna(0)
r,d=np.radians(D.ra),np.radians(D.dec); X=np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]; T=cKDTree(X)
ix=pd.Series(D.index.values,index=D.source_id); i=ix.loc[P.source_id_A].values
nb=T.query_ball_point(X[i],np.minimum(1*D.plx.values[i]/1000,.2),workers=4)
pm=D[['pmra','pmdec']].values; pl=D.plx.values
P['ncom']=[int(((np.hypot(*(pm[j]-pm[a]).T)*4.74/pl[a]<3)&(np.abs(1000/pl[j]-1000/pl[a])<5)).sum())-2 for a,j in zip(i,nb)]
# 306 published pairs, by DR3 id and by position
C=pd.read_csv('raw/gaia_wb_RV_com2026.csv'); nbh=pd.read_pickle('raw/nb75.pkl'); mp=dict(zip(nbh.dr3_source_id,nbh.source_id))
old=set(C.source_id_A)|set(C.source_id_B)|set(nbh.source_id); P['old']=P.source_id_A.isin(old)|P.source_id_B.isin(old)
# relative velocity: subtract space motions at a common distance, project on the mean triad (perspective handled exactly)
def tri(ra,de):
    r,d=np.radians(ra),np.radians(de); return (np.c_[-np.sin(r),np.cos(r),0*r],np.c_[-np.sin(d)*np.cos(r),-np.sin(d)*np.sin(r),np.cos(d)],np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)])
eA,nA,rA=tri(P.ra_A.values,P.dec_A.values); eB,nB,rB=tri(P.ra_B.values,P.dec_B.values)
m=rA+rB; m/=np.linalg.norm(m,axis=1)[:,None]; sep=(rB-rA); sep-=(sep*m).sum(1)[:,None]*m; px=sep/np.linalg.norm(sep,axis=1)[:,None]; py=np.cross(m,px)
f=4.740470463*P.d.values/1000
def rel(rvA,rvB):
    vA=rvA[:,None]*rA+f[:,None]*(P.pmra_A.values[:,None]*eA+P.pmdec_A.values[:,None]*nA); vB=rvB[:,None]*rB+f[:,None]*(P.pmra_B.values[:,None]*eB+P.pmdec_B.values[:,None]*nB); dv=vB-vA
    return (dv*px).sum(1),(dv*py).sum(1),(dv*m).sum(1)      # B-A along separation, across, and away from us
ext=pd.read_pickle('raw/ext.pkl'); 
for s in('AP17','AP19','GALAH'):
    q=ext[ext.src==s].set_index('source_id')
    if s!='GALAH': q=q[(q.ncomp<2)&(q.snr>20)&(q.sc.fillna(0)<.3)]
    a,b_=q.rv.reindex(P.source_id_A).values,q.rv.reindex(P.source_id_B).values
    P['dv_'+s]=b_-a; P['e_'+s]=np.hypot(q.erv.reindex(P.source_id_A).values,q.erv.reindex(P.source_id_B).values); P['mean_'+s]=(a+b_)/2
sys_=(P.radial_velocity_A/P.radial_velocity_error_A**2+P.radial_velocity_B/P.radial_velocity_error_B**2)/(1/P.radial_velocity_error_A**2+1/P.radial_velocity_error_B**2)
P['dv_G']=P.radial_velocity_B-P.radial_velocity_A; P['e_G']=P.s_rv; P['sysrv']=sys_
bx,by,bz=rel(sys_.values,sys_.values); P['vx'],P['vy'],P['pz']=bx,by,bz    # pz: perspective part of the line of sight
# pz has to be ADDED: relative velocity = (RV_B - RV_A) + pz. Until 2026-12-25 it was subtracted when vz was made (see make_velocities.py and DEVIATIONS.txt, point 13).
P['ex']=f*np.sqrt((P.pmra_error_A**2+P.pmra_error_B**2+P.pmdec_error_A**2+P.pmdec_error_B**2)/2); P['ey']=P.ex
P['zs']=-P.dz/P.s; P['ezs']=P.ez/P.s   # toward observer: -(dB-dA) sign fixed below
P['zs']=P.dz/P.s                       # dz=dA-dB, so + means B is nearer, matching z towards us
P.to_pickle('raw/pairs1.pkl')
base=(P.d<250)&(P.s>200)&(P.s<30000)&(P.ruwe_A<1.25)&(P.ruwe_B<1.25)&(P.ipd_frac_multi_peak_A<=2)&(P.ipd_frac_multi_peak_B<=2)&(P.ncom<=5)&~P.multi&P.dMS_A.between(-.6,1)&P.dMS_B.between(-.6,1)&(P.MG_A>3)
P['base']=base; P['ok']=base&~P.nss&~P.old
P.to_pickle('raw/pairs1.pkl')
q=P[P.ok]; print('ok',len(q)); lo=q.lg<-9; hi=q.lg>-8.5
for n,s,e in(('AP17','dv_AP17',.1),('AP19','dv_AP19',.1),('Gaia','dv_G',.3)):
    k=(q[s.replace('dv','e')]<e); print(n,'low',int((k&lo).sum()),'high',int((k&hi).sum()))
print('cuts, low group with Gaia<.3:'); w=(P.d<250)&(P.s>200)&(P.s<30000)&(P.lg<-9)&(P.e_G<.3)
for nme,c_ in dict(ruwe=(P.ruwe_A<1.25)&(P.ruwe_B<1.25),ipd=(P.ipd_frac_multi_peak_A<=2)&(P.ipd_frac_multi_peak_B<=2),com=P.ncom<=5,multi=~P.multi,ms=P.dMS_A.between(-.6,1)&P.dMS_B.between(-.6,1),nss=~P.nss,old=~P.old).items(): print(nme,int((w&c_).sum()),'/',int(w.sum()),end='; ')
