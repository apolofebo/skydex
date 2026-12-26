"""Downloads public raw VIRCAM frames, keeps only the detector containing the target (cut to npy + header), deletes the raw file."""
from vn import *
import numpy as np, os, warnings; warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from concurrent.futures import ThreadPoolExecutor as P
RA,DE=263.65298,-32.73967; O=W+'/raw/'; os.makedirs(O,exist_ok=True)
def one(dp):
    out=O+dp.replace(':','_')+'.npz'
    if os.path.exists(out): return dp,'cached'
    f=O+dp.replace(':','_')+'.fz'
    try:
        with requests.get('https://dataportal.eso.org/dataPortal/file/'+dp,stream=True,timeout=120) as r:
            if r.status_code!=200: return dp,r.status_code
            with open(f,'wb') as h:
                for b in r.iter_content(1<<20): h.write(b)
        with fits.open(f) as h:
            p=h[0].header
            for k in range(1,len(h)):
                H=h[k].header
                x,y=WCS(H).all_world2pix(RA,DE,0)
                if 20<x<2028 and 20<y<2028:
                    a=h[k].data.astype('f4'); H.pop('COMMENT',None)
                    np.savez(out,a=a,x=float(x),y=float(y),hdr=H.tostring(),ext=k,mjd=p.get('MJD-OBS'),dit=p.get('HIERARCH ESO DET DIT'),ndit=p.get('HIERARCH ESO DET NDIT'),filt=str(p.get('HIERARCH ESO INS FILT1 NAME')),seeing=str(p.get('HIERARCH ESO TEL AMBI FWHM START'))); return dp,(k,round(float(x)),round(float(y)),float(np.median(a)))
            return dp,'not on a detector'
    except Exception as e: return dp,repr(e)[:120]
    finally:
        if os.path.exists(f): os.remove(f)
if __name__=='__main__':
    t=pd.read_pickle(W+'/raw_sel.pkl').sort_values('exp_start'); t['day']=t.exp_start.str[:10]; g=t.groupby('ob_name'); D=[]
    for day in ('2022-04-16','2022-05-13','2022-05-30','2022-06-12','2022-07-06','2022-08-15'):
        q=t[t.day==day]; ob=q.ob_name.iloc[0] if len(q) else None; D+=list(q[q.ob_name==ob].dp_id.head(4)); print(day,ob,len(q))
    with P(4) as p: [print(*x,flush=True) for x in p.map(one,D)]
