"""Fetch QLP and TESS-SPOC light curves of one star straight from MAST (the file names follow from the TIC number)."""
import sys,requests,os
def fetch(tic,s,prov,out='qlp'):
    f=f'{out}/{tic}_{s}_{prov}.fits'
    if os.path.exists(f):return f
    t='%016d'%tic;d='/'.join(t[i:i+4] for i in(0,4,8,12))
    if prov=='QLP':U=[f'mast:HLSP/qlp/s{s:04d}/{d}/hlsp_qlp_tess_ffi_s{s:04d}-{t}_tess_{v}_llc.fits' for v in(('v02','v01') if 74<=s<=79 else ('v01',))]
    else:U=[f'mast:HLSP/tess-spoc/s{s:04d}/target/{d}/hlsp_tess-spoc_tess_phot_{t}-s{s:04d}_tess_v1_lc.fits']
    for u in U:
        try:r=requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params=dict(uri=u),timeout=90)
        except Exception as e:print('error',type(e).__name__,u);continue
        if r.ok and r.content[:6]==b'SIMPLE':open(f,'wb').write(r.content);return f
        print(r.status_code,u)
if __name__=='__main__':
    for s in map(int,sys.argv[2].split(',')):
        for p in('QLP','SPOC'):print(fetch(int(sys.argv[1]),s,p),flush=True)
