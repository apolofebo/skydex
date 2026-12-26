"""TIC 375035131: 2-minute PDCSAP data, spots removed by a local harmonic fit around each transit (not a sliding filter).
Imported by run.py, controls.py, hold.py and extra.py"""
import os,json,re,numpy as np,warnings;warnings.filterwarnings('ignore')
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
C=os.environ.get('TESS_CACHE','cache')+'/';os.makedirs(C,exist_ok=True)
TIC='375035131';P,T0,D=3.9620626,2560.94480,2.32/24;PR=.9281
def files():
    lst=C+f'spoc120_{TIC}.json'
    if not os.path.exists(lst):
        from astroquery.mast import Observations as O
        r=O.query_criteria(target_name=TIC,obs_collection='TESS',provenance_name='SPOC',dataproduct_type='timeseries')
        json.dump(sorted({str(x['dataURL']) for x in r if str(x['dataURL']).endswith('s_lc.fits')}),open(lst,'w'))
    def get(u):
        import requests
        o=C+u.split('/')[-1]
        if not os.path.exists(o):
            b=requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params=dict(uri=u),timeout=600);b.raise_for_status();open(o,'wb').write(b.content)
        return o
    with ThreadPoolExecutor(6) as e:return list(e.map(get,json.load(open(lst))))
def load(col='PDCSAP_FLUX',mask=0b1010100010111111):
    L=[]
    for f in files():
        h=fits.open(f);d=h[1].data;q=(d['QUALITY']&mask)==0;t,y=d['TIME'].astype(float),d[col].astype(float);ok=q&np.isfinite(t)&np.isfinite(y);t,y=t[ok],y[ok];y=y/np.median(y)
        # flares: cadences far above a 1-hour running median, with a tail
        k=31;pad=np.pad(y,k//2,'edge');md=np.median(np.lib.stride_tricks.sliding_window_view(pad,k),-1);r=y-md;sd=1.4826*np.median(abs(r));hot=np.where(r>4*sd)[0];bad=np.zeros(len(y),bool)
        for i in hot:
            if i+1<len(y) and r[i+1]>2*sd or i and r[i-1]>2*sd:bad[max(0,i-3):i+20]=True
            bad[i]=True
        t,y=t[~bad],y[~bad];n=10/1440;B=np.floor(t/n);u,i=np.unique(B,return_inverse=True);c=np.bincount(i);g=c>=3
        L.append((h[0].header['SECTOR'],(np.bincount(i,t)/c)[g],(np.bincount(i,y)/c)[g]))
    return L
def tests(L,win=1.0,nh=4,poly=2,dur=D):
    """depth of a box at every trial centre on a fine grid -> per sector (centre, depth, white error)"""
    R=[]
    for s,t,y in L:
        for c in np.arange(t[0]+.2,t[-1]-.2,.02):
            i,j=np.searchsorted(t,[c-win,c+win]);x,f=t[i:j]-c,y[i:j]
            a=abs(x);ins=a<.45*dur;pre=(x<-.55*dur)&(x>-3*dur);post=(x>.55*dur)&(x<3*dur)
            nb=dur*.9*144
            if ins.sum()<.7*nb or pre.sum()<.4*2.45*dur*144 or post.sum()<.4*2.45*dur*144 or len(x)<120:continue
            u=ins|(a>.55*dur);x,f,b=x[u],f[u],ins[u]*1.
            A=[(x/win)**k for k in range(poly+1)]
            for h in range(1,nh+1):w=2*np.pi*h*x/PR;A+=[np.sin(w),np.cos(w)]
            A=np.stack(A+[-b],1);g=np.ones(len(x),bool)
            for _ in range(3):
                co,*_r=np.linalg.lstsq(A[g],f[g],rcond=None);r=f-A@co;sd=1.4826*np.median(abs(r[g]));g=abs(r)<4*sd
            try:cv=np.linalg.inv(A[g].T@A[g])[-1,-1]
            except np.linalg.LinAlgError:continue
            R.append((s,c,co[-1]*1e6,sd*cv**.5*1e6))
    return np.array(R)
