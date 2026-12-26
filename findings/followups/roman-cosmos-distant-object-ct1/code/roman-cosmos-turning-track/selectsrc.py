from info import *
from gather import jobs
import time
def combine(v):
 out=Path('visit%d.parquet'%v)
 if out.exists():return pd.read_parquet(out)
 files=[s/Path(q['key']).name for q in jobs(str(v))]
 good=[f for f in files if f.exists()];print(v,len(good),flush=True)
 data=[]
 for f in good:
  a=record(f)
  # use all reliable PSF positions; flag potential extended-source detections
  a=a[np.isfinite(a.px+a.py)&(a.psf_flags.isin([0,1]))&(a.psf_flux>0)&(a.det_significance>5)&(a.fwhm<.64)].copy()
  data.append(a)
 a=pd.concat(data,ignore_index=True)
 a['epoch']=a.file.str.slice(0,25).map({v:j for j,v in enumerate(sorted(a.file.str[:25].unique()))})
 a['hr']=(a.mjd-a.mjd.mean())*24
 print('size',len(a),a.epoch.nunique(),a.groupby(['field','band']).size().to_dict(),flush=True)
 if len(good)==len(files): a.to_parquet(out,index=False)
 return a
if __name__=='__main__':
 for v in [1,3,2]: combine(v)
