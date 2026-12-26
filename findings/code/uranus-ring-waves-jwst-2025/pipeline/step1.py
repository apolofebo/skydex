"""raw groups -> linearised, reference-corrected group differences (float16), one file per exposure and channel"""
import sys,time,numpy as np,os,json
sys.path.insert(0,os.path.expanduser('work/code')); from ramp import *
import numba; numba.set_num_threads(2)
RF={('nrcb1','06379'):dict(linearity='jwst_nircam_linearity_0057.fits',saturation='jwst_nircam_saturation_0106.fits',superbias='jwst_nircam_superbias_0282.fits',gain='jwst_nircam_gain_0090.fits',readnoise='jwst_nircam_readnoise_0315.fits',mask='jwst_nircam_mask_0086.fits'),
('nrcb1','09482'):dict(linearity='jwst_nircam_linearity_0057.fits',saturation='jwst_nircam_saturation_0106.fits',superbias='jwst_nircam_superbias_0317.fits',gain='jwst_nircam_gain_0090.fits',readnoise='jwst_nircam_readnoise_0315.fits',mask='jwst_nircam_mask_0106.fits'),
('nrcblong','06379'):dict(linearity='jwst_nircam_linearity_0049.fits',saturation='jwst_nircam_saturation_0115.fits',superbias='jwst_nircam_superbias_0284.fits',gain='jwst_nircam_gain_0089.fits',readnoise='jwst_nircam_readnoise_0320.fits',mask='jwst_nircam_mask_0087.fits'),
('nrcblong','09482'):dict(linearity='jwst_nircam_linearity_0049.fits',saturation='jwst_nircam_saturation_0115.fits',superbias='jwst_nircam_superbias_0354.fits',gain='jwst_nircam_gain_0089.fits',readnoise='jwst_nircam_readnoise_0320.fits',mask='jwst_nircam_mask_0107.fits')}
# order: sw 1-16, lw 1-16
NAMES=['jw06379001001_%s'%e for e in ('02101_00001','02101_00002','02101_00003','02101_00004','02101_00005','02103_00001','02103_00002','02103_00003','02103_00004','02103_00005')]+['jw09482001001_02101_0000%d'%e for e in range(1,7)]
KEYS=['DATE-BEG','EXPSTART','EXPMID','EXPEND','TFRAME','TGROUP','PA_APER','XOFFSET','YOFFSET','FILTER','DETECTOR','TARG_RA','TARG_DEC']
SK=['JWST_X','JWST_Y','JWST_Z','JWST_DX','JWST_DY','JWST_DZ','MJD-AVG','RA_REF','DEC_REF','ROLL_REF','PA_APER','CRPIX1','CRPIX2','CRVAL1','CRVAL2','PC1_1','PC1_2','PC2_1','PC2_2','CDELT1','CDELT2','PA_V3','VA_SCALE']
def one(j,det,R):
    t=time.time(); n=NAMES[j]; f=H+'uncal/%s_%s_uncal.fits'%(n,det); out=H+'diff/%s_%02d'%('sw' if det=='nrcb1' else 'lw',j+1)
    if os.path.exists(out+'.json'): return
    with fits.open(f) as h:
        raw=h['SCI'].data; p=h[0].header; s=h['SCI'].header; it=h['INT_TIMES'].data; m=h['MOVING_TARGET_POSITION'].data
        meta={k:p.get(k) for k in KEYS}; meta.update({k:s.get(k) for k in SK}); meta['int_start']=[float(x) for x in it['int_start_MJD_UTC']]
        mt=np.stack([np.asarray(m['mt_sci_x'],'f8'),np.asarray(m['mt_sci_y'],'f8')]); meta['mt_med']=[float(x) for x in np.median(mt,1)]
        q=mt.shape[1]//40; meta['mt_track']=np.median(mt[:,:q*40].reshape(2,40,q),2).tolist()
        raw=np.asarray(raw)
    a=raw.astype('f4'); a-=R['sb'][None,None]; refpix(a); ni=a.shape[0]
    sg=np.zeros((ni,2048,2048),'i1'); linearise(raw,R['sat'],R['lin'],a,sg); del raw
    d=np.diff(a,axis=1); del a
    np.save(out+'.npy',np.clip(d,-6e4,6e4).astype('f2')); np.save(out+'_sg.npy',sg); json.dump(meta,open(out+'.json','w')); print(out.split('/')[-1],'%.0f s'%(time.time()-t),flush=True)
if __name__=='__main__':
    os.makedirs(H+'diff',exist_ok=True); det=sys.argv[1]; last=None
    for j in range(16):
        k='06379' if j<10 else '09482'
        if k!=last: R=refs(RF[(det,k)]); last=k
        one(j,det,R)
