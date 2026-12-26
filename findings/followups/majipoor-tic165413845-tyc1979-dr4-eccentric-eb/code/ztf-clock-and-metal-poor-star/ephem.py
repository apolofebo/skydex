"""Eclipse clock from TESS (two eclipses) and ZTF (2018-2025 nights)."""
import numpy as np,pandas as pd,json
from astropy.io import fits
P0,T0=16.65418,2459618.13235;O={}
d=fits.open('q48.fits')[1].data;t,f=d['TIME'].astype(float)+2457000,d['SAP_FLUX'].astype(float);g=np.isfinite(t)&np.isfinite(f);t,f=t[g],f[g]/np.nanmedian(f[g])
X,Y=[],[]
for k in(0,1):
    x=t-T0-k*P0;w=abs(x)<.3;o=w&(abs(x)>.085);c=np.polyfit(x[o],f[o],2);X.append(x[w]);Y.append(f[w]/np.polyval(c,x[w]))
def shape(x,p):   # smooth symmetric eclipse template: 1-d*exp(-(|x|/w)^n)
    return 1-p[0]*np.exp(-(abs(x)/p[1])**p[2])
from scipy.optimize import least_squares
r=least_squares(lambda p:np.r_[shape(X[0]-p[3],p)-Y[0],shape(X[1]-p[4],p)-Y[1]]/.001,[.082,.045,3,0,0],x_scale=[.01,.01,1,.001,.001]);s=np.sqrt(2*r.cost/(sum(map(len,X))-5));e=np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac)))*s
print('template',r.x,e,'scatter',s*.001);tm=[T0+r.x[3],T0+P0+r.x[4]];O['tess']=dict(mid=tm,err=e[3:].tolist(),period=tm[1]-tm[0])
z=pd.read_csv('ztf_raw.csv');z=z[(z.catflags==0)].copy();z['y']=10**(-.4*(z.mag-z.groupby(['oid']).mag.transform('median')))
z['s']=np.maximum(1.4826*(z.y-1).abs().groupby(z.filtercode).transform('median'),z.magerr);z=z[z.groupby('oid').mag.transform('size')>20]
def chi(P,Tc,sig=z.s.values,y=z.y.values,h=z.hjd.values):
    x=((h-Tc)/P+.5)%1-.5;m=shape(x*P,r.x);u=(y-m)/sig;return np.minimum(u*u,25).sum()       # one bad point can cost at most 25
if __name__=='__main__':
    G=np.arange(16.640,16.668,.00001);C=np.array([chi(p,tm[0]) for p in G]);flat=np.minimum(((z.y-1)/z.s)**2,25).sum();b=G[C.argmin()];print('best',b,'gain over no eclipse',flat-C.min());i=np.argsort(C);pk=[]
    for j in i:
        if all(abs(G[j]-p[0])>.0006 for p in pk):pk.append((G[j],flat-C[j]))
        if len(pk)>5:break
    print(pk);O['ztf']=dict(best=b,gain=flat-C.min(),others=pk[1:4],n=len(z))
    ok=G[C<C.min()+1];print('1 sigma',ok.min(),ok.max(),'3 sigma',G[C<C.min()+9].min(),G[C<C.min()+9].max());O['ztf']['range1']=(ok.min(),ok.max())
    x=((z.hjd-tm[0])/b+.5)%1-.5;w=abs(x*b)<.07;q=z[w].assign(hours=x[w]*b*24,model=shape(x[w]*b,r.x),cyc=((z.hjd[w]-tm[0])/b).round());print(q[['hjd','filtercode','y','model','s','hours','cyc']].round(4).to_string())
    # control: same search with the clock started at random moments, and at random period windows
    rng=np.random.default_rng(1);ct=[flat-min(chi(p,tm[0]+u) for p in np.arange(b-.0014,b+.0014,.00004)) for u in rng.uniform(.3,16.3,300)];O['control']=dict(max=max(ct),p95=float(np.percentile(ct,95)));print('controls max',max(ct),np.percentile(ct,95))
    q[['hjd','filtercode','y','model','s','hours','cyc']].to_csv('ztf_eclipse_points.csv',index=False);O['shape']=r.x[:3].tolist();json.dump(O,open('ephem.json','w'),indent=1,default=float)
