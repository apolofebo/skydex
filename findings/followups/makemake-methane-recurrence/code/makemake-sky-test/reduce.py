"""Extract detector contrasts, sky defects and instrument-grid images."""
from download import ROOT,CACHE,cube,data
from spectrum import Q,filt,LINES
import numpy as np,pandas as pd,warnings
from scipy.ndimage import gaussian_filter,map_coordinates,gaussian_filter1d
warnings.filterwarnings('ignore',message='All-NaN slice encountered')
IN=pd.read_csv(ROOT/'input.csv')
def save(rows,name):
    pd.DataFrame(rows).to_csv(ROOT/(name+'.csv'),index=False,float_format='%.10g')
def rate_rows():
    extracts=[]
    for visit,tab in IN[IN.sky.notna()].groupby('visit',sort=False):
        raw=np.stack([data(n,'rate')[:,700:1200] for n in tab.file])
        dq=np.stack([data(n,'dq')[:,700:1200] for n in tab.file])
        for cut in [7,1]:
            a=np.where((dq&cut)==0,raw,np.nan)
            for j,r in enumerate(tab.itertuples()):
                w=data(r.file,'wave')[:,700:1200].astype(float)
                ref=np.nanmedian(np.delete(a,j,axis=0),axis=0)
                diff=a[j]-ref
                dx=abs(w-Q)
                z=np.where((dx>.008)&(dx<.035),diff,np.nan)
                m=np.nanmedian(z,axis=1)
                m[np.isfinite(z).sum(1)<48]=np.nan
                rows=np.argsort(np.nan_to_num(m,nan=-100))[::-1][:3 if cut==7 else 1]
                for k,y in enumerate(rows):
                    ii=np.flatnonzero(np.isfinite(diff[y])&(dx[y]<.065))
                    extracts.append(pd.DataFrame(dict(cut=cut,visit=visit,dith=r.dith,rank=k+1,y=y,x=ii+700,
                        cont=m[y],um=w[y,ii],raw=a[j,y,ii],reference=ref[y,ii],signal=diff[y,ii])))
    t=pd.concat(extracts,ignore_index=True)
    save(t[(t.cut==7)&(t['rank']==1)],'bright')
    save(t[(t.cut==7)&(t['rank']==2)],'second')
    save(t[(t.cut==7)&(t['rank']==3)],'third')
    save(t[t.cut==1],'inclusive')
def defects():
    rows=[]
    for r in IN[IN.visit.isin([13,16])].itertuples():
        v={n:data(r.file,n) for n in ('rate','dq','cal','caldq','wave')}
        for x in range(934,945):
            for y in range(799,814):
                vals={n:float(a[y,x]) for n,a in v.items()}
                for k in ['dq','caldq']:vals[k]=int(vals[k]+2**31)
                rows.append(dict(visit=r.visit,dith=r.dith,x=x,y=y,**vals))
    save(rows,'detector')
    name=IN[IN.visit==16].file.item()
    wave=data(name,'wave').astype(float)
    rate=data(name,'rate')
    y,x=np.where((abs(wave-Q)<.002)&np.isfinite(rate))
    flags=data(name,'dq')[y,x].astype('int64')+2**31
    save(dict(x=x,y=y,rate=rate[y,x],wave=wave[y,x],dq=flags),'sky_core')
def solar():
    wn,f=np.loadtxt(CACHE/'ace.txt',skiprows=1,delimiter=',').T
    z=(wn>2920)&(wn<3105)
    lam=(1e4/wn[z])[::-1]
    spec=f[z][::-1]
    ln=np.linspace(np.log(lam.min()),np.log(lam.max()),len(lam))
    interp=np.interp(np.exp(ln),lam,spec)
    rows=[]
    wave=np.arange(-110,111)*.000665+Q
    for R in [2000,2700,3500]:
        sm=gaussian_filter1d(interp,1/(R*2.35482*(ln[1]-ln[0])))
        for v in range(-60,61,2):
            for sub in [-.5,-.25,0.,.25,.5]:
                w=wave+sub*.000665
                sig=np.interp(np.log(w/(1+v/299792.458)),ln,sm)
                values=filt(w,LINES)@sig
                rows.append(dict(R=R,velocity=v,pixel=sub,Q=values[5],other=np.delete(values,5).mean()))
    save(rows,'sun')
if __name__=='__main__':
    rate_rows()
    solar()
    defects()
def solar_rates():
    # Replicate the detector sampling and missing samples of the kept rows.
    from spectrum import filt
    wn,f=np.loadtxt(CACHE/'ace.txt',skiprows=1,delimiter=',').T
    z=(wn>2920)&(wn<3105)
    lam=(1e4/wn[z])[::-1]
    spec=f[z][::-1]
    ln=np.linspace(np.log(lam.min()),np.log(lam.max()),len(lam))
    interp=np.interp(np.exp(ln),lam,spec)
    rows=[]
    for R in [2000,2700,3500]:
        sm=gaussian_filter1d(interp,1/(R*2.35482*(ln[1]-ln[0])))
        for (visit,dith),tab in pd.read_csv(ROOT/'bright.csv').groupby(['visit','dith']):
            w=tab.um.to_numpy()
            q=filt(w,Q)[0]
            if not np.isfinite(q).all(): continue
            vel=np.arange(-60.,61.,2.)
            sampled=np.interp(np.log(w[None,:]/(1+vel[:,None]/299792.458)),ln,sm)
            dx=abs(w-Q)
            contrast=sampled@q/np.median(sampled[:,(dx>.008)&(dx<.035)],axis=1)
            for i,v in enumerate(vel):rows.append(dict(visit=visit,dith=dith,R=R,v=v,Q=contrast[i]))
    save(rows,'sun_rows')
if __name__=='__main__':solar_rates()
