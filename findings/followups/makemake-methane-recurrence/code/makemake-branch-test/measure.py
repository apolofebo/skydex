"""Rebuild independently observed and reference spectra from public Webb IFU cutouts."""
import warnings
import numpy as np
import pandas as pd
from geometry import centroid,area
from planes import load
from filters import ROOT,sample,filters,grid_for,save

warnings.filterwarnings('ignore',message='All-NaN slice encountered')
UNIT=1e12*np.deg2rad(.1/3600)**2

def flatten(z):
    u=z-z.mean(-2,keepdims=True)
    return u-u.mean(-1,keepdims=True)

def spectrum(file):
    a,w,pa=load(file)
    # Ignore a bright edge defect in one 2023 pointing when finding the centre.
    px,py=centroid(a[:,6:-6,6:-6])
    px+=6
    py+=6
    yy,xx=np.indices(a.shape[1:])
    x,y=xx-px,yy-py
    dist=np.hypot(x,y)
    sky=(dist>=6)&(dist<10)
    raw=(a-np.nanmedian(a[:,sky],axis=1)[:,None,None])*UNIT
    med=np.nanmedian(raw,axis=0)
    scatter=np.nanmedian(abs(raw-med),axis=0)*1.4826
    bound=np.nan_to_num(np.maximum(.07,np.maximum(8*scatter,abs(med))))
    med=np.nan_to_num(med)
    raw=np.where(np.isfinite(raw),raw,med)
    clipped=np.clip(raw,med-bound,med+bound)
    m=area(x,y,[1.5,2.2,3.,4.,6.,10.],ns=16)
    sky=m[-1]-m[-2]
    m-=m.sum(axis=(1,2))[:,None,None]*sky/sky.sum()
    profile=np.where(dist<5.5,med,0)/np.sum(m[3]*med)
    use=(abs(x)<6.5)&(abs(y)<6.5)
    image=pd.DataFrame(dict(target=file.target,dither=file.dither,x=x[use],y=y[use],median=med[use]))
    return w,profile,clipped,raw,m,image

def project(data,profile):
    use=profile!=0
    weight=profile[use]
    return data[:,use]@weight/(weight@weight)

def visit(tab,grid):
    files=list(tab.itertuples())
    data=[spectrum(file) for file in files]
    name=files[0].target
    w=data[0][0]
    assert all(np.allclose(item[0],w,atol=1.e-6,rtol=0) for item in data)
    pick=np.any(np.stack([a[1]!=0 for a in data]),axis=0)
    profile=np.stack([a[1][pick] for a in data])
    cube=np.stack([a[2][:,pick] for a in data],axis=1)
    projection=flatten(profile)
    diff=np.sum(flatten(cube)*projection,axis=(1,2))/np.sum(projection**2)
    # Program 1254 uses the opposite nod as sky in each of its two cubes.
    if name=='M0':
        diff/=2
    curves=pd.DataFrame(dict(target=name,w=w,difference=diff))
    blanks=[]
    for j,(_,mask,clipped,raw,ap,img) in enumerate(data):
        curves[f'spot{j+1}']=project(clipped,mask)
        curves[f'unclip{j+1}']=project(raw,mask)
        for k,m in enumerate(ap[:4]):
            curves[f'ap{k}_{j+1}']=np.einsum('ijk,jk->i',clipped,m)
    curves['compact']=curves.filter(regex='^spot').mean(axis=1)
    curves['raw']=curves.filter(regex='^unclip').mean(axis=1)
    for k,aperture in enumerate(['r150','r220','r300','r400']):
        curves[aperture]=curves.filter(regex='^ap'+str(k)+'_').mean(axis=1)
    curves=curves[[k for k in curves if not k.startswith(('ap','unclip'))]]
    if name.startswith('M') or name=='Chiron':
        # Shift all the profiles in a visit together, retaining the same offsets on every date.
        for radius in (9.,12.):
            for theta in np.arange(24)*np.pi/12:
                dx,dy=np.rint(radius*np.array([np.cos(theta),np.sin(theta)])).astype(int)
                values=[]
                for _,mask,cube,raw,_,_ in data:
                    shifted=np.roll(mask,(dy,dx),axis=(0,1))
                    if dx>0: shifted[:,:dx]=0
                    elif dx<0: shifted[:,dx:]=0
                    if dy>0: shifted[:dy]=0
                    elif dy<0: shifted[dy:]=0
                    if np.sum(shifted**2)<.95*np.sum(mask**2):
                        break
                    values.append(project(cube,shifted))
                if len(values)==len(data):
                    y=sample(w,np.mean(values,axis=0),grid)
                    groups=filters(grid)@y
                    blanks.append(dict(target=name,dx=dx,dy=dy,
                        **{f'b{i}':v for i,v in enumerate(groups)}))
    return curves,pd.concat([a[-1] for a in data]),pd.DataFrame(blanks)

if __name__=='__main__':
    table=pd.read_csv(ROOT/'observations.csv')
    grid=grid_for(load(next(table[table.target=='M0'].itertuples()))[1])
    measurements=[]
    for name,tab in table.groupby('target'):
        measurements.append(visit(tab,grid))
        print(name,len(tab),flush=True)
    for name,tables in zip(['spectra','stamps','offsets'],zip(*measurements)):
        save(pd.concat(tables,ignore_index=True),name)
