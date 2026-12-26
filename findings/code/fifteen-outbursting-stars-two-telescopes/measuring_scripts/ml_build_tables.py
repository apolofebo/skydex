# Raw public files -> the small tables shipped with the entry. usage: ml_build_tables.py RAWDIR OUTDIR
import csv,sys,os,numpy as np
from astropy.io import fits
H,O=sys.argv[1]+'/',sys.argv[2]+'/'
rd=lambda f:np.genfromtxt(f,comments='#',invalid_raise=False)
def out(n,h,rows):
    with open(O+n,'w',newline='') as f: w=csv.writer(f,lineterminator='\n'); w.writerow(h); w.writerows(rows)
    print(n,len(rows))
def nightly(f,site):
    d=rd(f); d=d[(d[:,2]<3*np.median(d[:,2]))&(d[:,5]<7)&np.isfinite(d[:,1])]; n=np.floor(d[:,0]); r=[]
    for q in np.unique(n):
        j=d[n==q]; m=np.median(j[:,1]); s=1.4826*np.median(abs(j[:,1]-m)); j=j[abs(j[:,1]-m)<=5*np.maximum(j[:,2],s)]
        w=j[:,2]**-2.; F=-(w*j[:,1]).sum()/w.sum(); e=w.sum()**-.5; k=np.isfinite(j[:,3])
        r.append([site,'%.4f'%((w*j[:,0]).sum()/w.sum()),'%.1f'%F,'%.1f'%e,'%.3f'%np.median(j[k,3]) if k.any() else '',len(j)])
    return r
h=['telescope_field','hjd_minus_2450000','difference_flux','error','i_mag_median','images']
for ev,fl,nm in(('KB171653',('C01','C42','S01','S42','A01','A42'),'ml_kmt1653_kmtnet_2017.csv'),('KB212678',('C01','C42','S01','S42','A01','A42'),'ml_kmt1653_kmtnet_2021.csv'),('KB191896',('C14','S14','A14'),'ml_cx154_kmtnet_2019.csv')):
    R=[]
    for s in fl: R+=nightly(f'{H}raw/web/{ev}/KMT{s}_I.pysis',s)
    for r in R: r[1]='%.4f'%(float(r[1])%2450000)
    out(nm,h,R)
a=rd(H+'raw/web/phot1231.dat'); out('ml_cx154_ogle.csv',['hjd_minus_2450000','i_mag','error'],[['%.5f'%(r[0]-2450000),'%.3f'%r[1],'%.3f'%r[2]] for r in a])
a=rd(H+'raw/q/sc4_193.dat'); a=a[(a[:,2]>0)&(a[:,2]<30)&(a[:,3]<30)]; out('ml_kmt1653_ogle2.csv',['hjd_minus_2450000','difference_flux','error','i_mag_with_reference_star','i_error'],[['%.5f'%r[0],'%.2f'%r[1],'%.2f'%r[2],'%.3f'%r[3],'%.3f'%r[4]] for r in a])
g=[r for r in csv.DictReader(open(H+'ep/EPOCH_PHOTOMETRY_Gaia_DR4_4056189418262360192_DATAMODEL_GAIA.csv'))]
out('ml_kmt1653_gaia_dr4.csv',['jd_tcb_minus_2450000','g_flux','g_flux_error','g_mag'],[['%.4f'%(float(r['g_obs_time'])+5197.5),r['g_flux'],r['g_flux_error'],'%.3f'%float(r['g_mag'])] for r in g])
K={}
for n,l in(('v1653','star'),('vn1','neighbour1'),('vn2','neighbour2'),('vn3','neighbour3')):
    for r in csv.DictReader(open(f'{H}raw/q/{n}.csv')):
        if r['filter']=='Ks' and r['ambiguous_match']=='0': K.setdefault((l),[]).append((float(r['mjdobs']),float(r['mag']),float(r['emag'])))
out('ml_kmt1653_vvv_ks.csv',['object','mjd','ks_mag','error'],[[l,'%.5f'%t,'%.3f'%m,'%.3f'%e] for l in K for t,m,e in sorted(K[l])])
import glob; R=[]
for f in sorted(glob.glob(H+'swift/*po_cl.evt.gz')):
    x=fits.open(f)['EVENTS']; q=x.header; d=x.data; i=[c for c in range(1,60) if q.get(f'TTYPE{c}')=='X'][0]; ra,de=264.66131,-28.59428
    px=q[f'TCRPX{i}']+(ra-q[f'TCRVL{i}'])*np.cos(np.radians(de))/q[f'TCDLT{i}']; py=q[f'TCRPX{i+1}']+(de-q[f'TCRVL{i+1}'])/q[f'TCDLT{i+1}']; s=np.hypot(d['X']-px,d['Y']-py)*abs(q[f'TCDLT{i}'])*3600; g=(d['PI']>=30)&(d['PI']<1000)
    R.append([q['OBS_ID'],q['DATE-OBS'][:19],'%.0f'%q['EXPOSURE'],int((g&(s<47)).sum()),int((g&(s>60)&(s<300)).sum())])
out('ml_cx154_swift.csv',['observation','start_ut','exposure_s','counts_within_47arcsec','counts_60_to_300arcsec'],R); print(*R,sep='\n')
