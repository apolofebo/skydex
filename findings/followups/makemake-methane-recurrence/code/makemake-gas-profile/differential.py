"""Remove common IFU structure by subtracting the dither mean in each channel."""
import numpy as np
import pandas as pd
from measure import clipper,SHIFTS,IO
from scipy.ndimage import shift
from geometry import centroid,growth,models,apertures
from planes import ROOT,load
from spectrum import filt,LINES,Q

def demean(y):
    # Last dimensions are dither and pixel.
    u=y-y.mean(axis=-2,keepdims=True)
    v=u-u.mean(axis=-1,keepdims=True)
    return v.reshape(*v.shape[:-2],-1)
def projection(target,other,images):
    # Remove a separate nuisance amplitude of the alternative shape at each pointing.
    n=len(target)
    if not isinstance(other,list):
        other=[other]
    M=np.hstack([demean(np.eye(n)[:,:,None]*v[None,:,:]).T for v in other])
    p=demean(target)
    v=p-M@np.linalg.lstsq(M,p,rcond=None)[0]
    assert np.allclose(M.T@v,0,atol=1.e-10)
    return images@v/(v@p)
def calc(g):
    shapes=[]
    cubes=[]
    regions=[]
    angles=[]
    location=pd.read_csv(ROOT/'distance.csv').set_index('visit').loc[int(g.visit.iloc[0])]
    for r in g.itertuples():
        a,w,pa=load(r)
        angles.append(pa)
        cx,cy=centroid(a)
        yy,xx=np.indices(a.shape[1:])
        x,y=xx-cx,yy-cy
        d=np.hypot(x,y)
        regions.append(d)
        raw,med,bound,missing=clipper(a,(d>=6)&(d<10),7)
        ap,sky=apertures(x,y)
        m=models(x,y,med)
        norm={name:image/growth(image,ap)[0,IO] for name,image in m.items()}
        # Additional sensitivity check with the HST-predicted moon location.
        kernel=np.where(d<5.5,norm['continuum'],0.)
        norm['moon']=shift(kernel,(location.north/100.,-location.east/100.),order=3)
        shapes.append(norm)
        cubes.append((raw,np.clip(raw,med-bound,med+bound)))
    assert np.ptp(angles)<.001
    mask=np.min(regions,axis=0)<=5.5
    F=np.vstack([filt(w,Q+SHIFTS*.001),filt(w,LINES)])
    source={key:np.stack([d[key][mask] for d in shapes]) for key in shapes[0]}
    rows=[]
    for j,mode in enumerate(['raw','clipped']):
        images=np.stack([F@c[j][:,mask] for c in cubes],axis=1)
        a=demean(images)
        cf=demean(source['continuum'])
        wf=demean(source['wind'])
        matrix=dict(visit=int(g.visit.iloc[0]),mode=mode,
             index=np.arange(len(F)),alone_c=a@cf/(cf@cf),alone_w=a@wf/(wf@wf))
        for key,other in [('continuum','wind'),('wind','continuum'),('continuum','unblurred'),('continuum','r04'),('continuum','airy')]:
            b=projection(source[key],source[other],a)
            matrix[key+'_minus_'+other]=b
        matrix['primary_after_wind_moon']=projection(source['continuum'],[source['wind'],source['moon']],a)
        matrix['moon_after_wind_primary']=projection(source['moon'],[source['wind'],source['continuum']],a)
        rows.append(pd.DataFrame(matrix))
    return pd.concat(rows)
if __name__=='__main__':
    t=pd.read_csv(ROOT/'input.csv')
    records=[calc(g) for _,g in t[t.sky.notna()].groupby('visit')]
    result=pd.concat(records,ignore_index=True)
    result.to_csv(ROOT/'differential.csv',index=False,float_format='%.9g')
    print(result[result['index']==90].round(3))
    for mode,d in result.groupby('mode'):
        print(mode)
        for key in ['continuum_minus_wind','wind_minus_continuum','continuum_minus_unblurred','continuum_minus_r04']:
            g=d.groupby('index')[key].mean()
            control=g.iloc[:181].values[abs(SHIFTS)>=6]
            print(key,round(g.iloc[90],3),'others',np.delete(g.iloc[181:].values,5).mean().round(3),'ctrl',np.round(np.quantile(control,[.025,.5,.975]),3),sum(control>=g.iloc[90]))
