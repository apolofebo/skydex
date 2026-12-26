"""Make per-exposure profiles and synthetic tests from single-exposure cubes."""
import numpy as np
import pandas as pd
import warnings,sys
from planes import load,ROOT
from geometry import R,IC,IO,centroid,rotated,growth,apertures,models
from spectrum import filt,Q,LINES
warnings.filterwarnings('ignore',message='All-NaN slice encountered')

# Convert MJy/sr to microjanskys per 0.1 arcsecond square.
UNIT=1.e12*np.deg2rad(.1/3600)**2
SHIFTS=np.arange(-90,91)*.665

def clipper(a,sky,k=7):
    # Subtract a per-wavelength spatial median first. Aperture masks later
    # impose the same linear annular subtraction on the data and every model.
    z=(a-np.nanmedian(a[:,sky],axis=1)[:,None,None])*UNIT
    med=np.nanmedian(z,axis=0)
    std=1.4826*np.nanmedian(abs(z-med),axis=0)
    bound=np.maximum(.07,np.maximum(k*std,.7*abs(med)))
    med=np.nan_to_num(med)
    bound=np.nan_to_num(bound)
    missing=~np.isfinite(z)
    zz=np.where(missing,med,z)
    return zz,med,bound,missing

def extract(r,s):
    im,w,pa=load(r)
    b,w0,bpa=load(s)
    assert np.allclose(w,w0,atol=1e-6,rtol=0)
    px,py=centroid(im)
    yy,xx=np.indices(im.shape[1:])
    x,y=xx-px,yy-py
    dp=np.hypot(x,y)
    back=rotated(im,b,bpa-pa)
    masks,skyweights=apertures(x,y)
    sky=(dp>=6)&(dp<10)
    wave=Q+SHIFTS*.001
    F=filt(w,wave)
    assert np.isfinite(F).all()
    group=filt(w,LINES)
    rows=[]
    def record(kind,flux):
        rows.append(dict(visit=r.visit,dither=r.dith,kind=kind,
            **{f'r{int(radius*100):03d}':v for radius,v in zip(R,flux)}))
    for key,a,k in [('pipeline',im,7),('loose',im+back,12),('tight',im+back,5),('primary',im+back,7)]:
        raw,med,bound,missing=clipper(a,sky,k)
        data=np.clip(raw,med-bound,med+bound)
        ap=growth(data,masks)
        lines=group@ap
        record(key,lines[5])
        record(key+'_others',np.delete(lines,5,axis=0).mean(0))
        if key!='primary':
            continue
        shifts=F@ap
        for idx,label in [(89,'blue'),(91,'red')]:
            record(label,shifts[idx])
        for i,line in enumerate(lines):
            record('line'+str(i),line)
        model=models(x,y,med)
        for label,image in model.items():
            record(label,growth(image,masks)[0])
        # Two adjacent continuum windows away from the Q feature.
        local=np.logical_and(abs(w-Q)>.004,abs(w-Q)<.009)
        record('nearby',np.mean(ap[local],axis=0))
    wind=model['wind']
    compact=model['continuum']
    wind=wind/growth(wind,masks)[0,IO]
    compact=compact/growth(compact,masks)[0,IO]
    line=(group[5]@data.reshape(len(w),-1)).reshape(x.shape)
    def subtract_sky(p):
        return p-np.sum(p*skyweights)
    region=(abs(y)<=6.5)&(abs(x)<=6.5)
    stamp=pd.DataFrame(dict(visit=r.visit,dither=r.dith,x=x[region],y=y[region],
        signal=subtract_sky(line)[region],compact=subtract_sky(compact)[region],
        wind=subtract_sky(wind)[region]))
    # Additional, post-pilot extraction. Integrate across several native
    # channels around the Q centre, changing both core and side bands.
    for hw in (1.7,2.4,3.):
        dw=(w-Q)*1000.
        region=(abs(dw)<hw)
        sides=(abs(dw)>=hw+.5)&(abs(dw)<hw+2.5)
        trend=np.polyfit(dw[sides],ap[sides],1)
        record('flat'+str(hw),ap[region].mean(axis=0)-trend[1]-dw[region].mean()*trend[0])
    # The injected spectrum is normalized independently at every trial.
    # Keep the original clipping thresholds and masks fixed for this test.
    records=[]
    valid=(dp<10.8)
    obs=raw[:,valid]
    low=(med-bound)[valid]
    high=(med+bound)[valid]
    fluxmask=masks[[IC,IO]][:,valid].T
    for i in np.flatnonzero(abs(SHIFTS)>=6):
        use=F[i]!=0
        weight=F[i,use]
        sig=np.exp(-.5*(((w[use]-wave[i])*1000)/.7)**2)
        sig=sig/(sig@weight)
        screen=missing[use][:,valid]
        ctrl=shifts[i,[IC,IO]]
        q=dict(visit=r.visit,dither=r.dith,offset=SHIFTS[i],inner=ctrl[0],outer=ctrl[1])
        for key,src,amp in [('wind',wind,3.),('compact',compact,3.),
                    ('matched',wind,2.32),('faint',wind,1.)]:
            synthetic=amp*sig[:,None]*src[valid][None,:]*~screen
            added=np.clip(obs[use]+synthetic,low,high)
            flux=weight@added@fluxmask
            q[key+'_inner']=flux[0]
            q[key+'_outer']=flux[1]
        records.append(q)
    meta=dict(visit=r.visit,dither=r.dith,x=px,y=py,
        missing=missing[:,dp<4].mean(),clipped=(abs(raw-med)>bound)[:,dp<4].mean())
    print(r.visit,r.dith,'Q flux',lines[5,[IC,IO]],flush=True)
    return pd.DataFrame(rows),pd.DataFrame(records),stamp,pd.DataFrame([meta])

def run(dates):
    t=pd.read_csv(ROOT/'input.csv')
    tabs=[]
    for r in t[t.visit.isin(dates)].itertuples():
        tab=t[t.key==r.sky]
        assert len(tab)==1 and tab.iloc[0].file.replace('_s3d','_rate')==r.background
        tabs.append(extract(r,next(tab.itertuples())))
    for tables,name in zip(zip(*tabs),['profiles','shifts','maps','pointings']):
        pd.concat(tables,ignore_index=True).to_csv(ROOT/(name+'.csv'),index=False,float_format='%.9g')
if __name__=='__main__':
    run([int(s) for s in sys.argv[1:]] or [2,3,1,13])
