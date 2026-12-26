"""Test four-component image models on the archived pixels."""
from psf import *
from types import SimpleNamespace
D=Path(__file__).resolve().parent
paths=pd.read_csv(D/'paths.csv')
nom=paths[paths.fs==.89].iloc[0]
m=nom[['x','y','vx','vy']].to_numpy()
def predict(yr,b=nom):
    return -(np.array([b.x,b.y])+np.array([b.vx,b.vy])*(yr-2010-b.t0/365.25))/(1-b.fs)/1000
def fitdata(f):
    z=pd.read_csv(D/'pixels'/f'{f.key}.csv')
    dxy=np.array([[f.x1,f.y1],[f.x2,f.y2]])
    rot=np.array([[f.r00,f.r01],[f.r10,f.r11]])
    scale=np.sqrt(abs(np.linalg.det(rot)))
    dp=np.linalg.solve(rot,predict(f.yr))
    p,t=[z[c].to_numpy().reshape((f.n,f.n)) for c in ['template','target']]
    fac=Fit(p,dxy,dp,scale,4.9)
    return fac,t,rot
def fitrow(f):
    fac,t,rot=fitdata(f)
    c,b,r=fac.solve(t,verbose=True)
    ratio=b/b[:2].sum()
    null=fac.solve(t,fix=0)[1]
    other=fac.solve(t,fix=.11)[1]
    alt=Fit(fac.psf,fac.dxy,fac.dp,fac.scale,2.55).solve(t)[0]
    alt2=fac.solve(t,-fac.dp)[0]
    eye=2*np.sqrt((fac.psf>.5).sum()/np.pi)*fac.scale
    return dict(key=f.key,yr=f.yr,scale=fac.scale,fwhm_proxy=eye,sep=np.linalg.norm(predict(f.yr)),east=predict(f.yr)[0],north=predict(f.yr)[1],fraction=ratio[1],neighbor_1=ratio[3],neighbor_2=ratio[4],radius255=alt,opposite=alt2,free_rms=np.sqrt(np.mean(r**2))/b[:2].sum(),zero_rms=null,eleven_rms=other)
def scaled(f):
    fac,t,rot=fitdata(f)
    for b in paths.itertuples():
        sep=predict(f.yr,b)
        pix=np.linalg.solve(rot,sep)
        free=fac.solve(t,pix)[0]
        yield dict(key=f.key,fs=b.fs,sep=np.linalg.norm(sep),fraction=free,rms_alternative=fac.solve(t,pix,fix=1-b.fs)[1])
def drawfits(f):
    fac,t,rot=fitdata(f)
    for i,draw in enumerate(pd.read_csv(D/'draws.csv').itertuples()):
        v=np.array([draw.x,draw.y,draw.vx,draw.vy])
        sep=offset(v,f.yr)
        pix=np.linalg.solve(rot,sep)
        value,rms=fac.solve(t,pix)
        yield dict(key=f.key,draw=i,sep=np.linalg.norm(sep),fraction=value)
def injection(fac,a):
    cz,bz,rz=fac.solve(a,fix=0,neighbors=False,verbose=True)
    p0=(a-bz[2])/bz[0]
    broad=np.exp(-(fac.r*fac.scale/2.5)**8)
    fakes=[shift(p0*broad,s[::-1],order=3) for s in [*fac.dxy,fac.dp]]
    new=p0+.17*fakes[0]+.032*fakes[1]
    return [fac.solve(k)[0] for k in [p0,new,new+.03/.97*fakes[2],new+.11/.89*fakes[2]]]
def clean_control_table(d):
    # Retain individual fits, no clipping of the holdouts.
    return d.groupby('key').agg(n=('star','size'),low=('null',lambda x:x.quantile(.05)),
         mid=('null','median'),high=('null',lambda x:x.quantile(.95)),
         signal3=('fake03','median'),signal11=('fake11','median'),
         small11=('fake11','min')).reset_index()
def distribution(r):
    return r.groupby('key').fraction.agg(['min','median','max'])
if __name__=='__main__':
    import sys
    z=pd.read_csv(D/'frames.csv')
    rows=[]
    for f in z.itertuples():
        if f.key.startswith('A'):continue
        rows.extend(drawfits(f))
        print(f.key,distribution(pd.DataFrame(rows)).loc[f.key].to_dict(),flush=True)
    pd.DataFrame(rows).to_csv(D/'grid.csv',index=False,float_format='%.9g')
