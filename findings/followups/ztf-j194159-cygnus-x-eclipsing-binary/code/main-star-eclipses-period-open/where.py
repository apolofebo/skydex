"""Which star dims? Images in eclipse are compared with the clear images; the missing light is located on the sky."""
import numpy as np,pandas as pd,json,glob
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
import phot as P
d=pd.read_csv('phot.csv');E=json.load(open('period.json'))['eph'];d=d[(d.field==686)&(d.err>0)&(d.fwhm<4)]
ph=((d.bjd-2457000-E[0])/E[1]*2)%1;ph=np.minimum(ph,1-ph);c=np.cos(np.radians(P.DE));O={}
NB={'main star':(0,0),'Gaia 1.24 arcsec':((295.49752570-P.RA)*c*3600,(32.67270694-P.DE)*3600),'Gaia 2.05 arcsec':((295.49793150-P.RA)*c*3600,(32.67277275-P.DE)*3600),'Gaia 4.7 arcsec':((295.49860433-P.RA)*c*3600,(32.67371019-P.DE)*3600),'PS1 5.7 arcsec':((295.49888778-P.RA)*c*3600,(32.67383937-P.DE)*3600)}
import functools
def grid(r):return _g(int(r.pid),r.bg,r.dx,r.dy,r.zp)
@functools.lru_cache(None)
def _g(pid,bg,dx,dy,zp):   # image resampled to a 1 arcsec grid centred on the star (east, north), scaled to the same throughput
    h=fits.open(f'cut/{pid}.fits')[0];w=WCS(h.header);g=np.arange(-10,11.);e,n=np.meshgrid(g,g);x,y=w.all_world2pix(P.RA+e/3600/c,P.DE+n/3600,0);from_=__import__('scipy.ndimage',fromlist=['x']).map_coordinates(h.data.astype(float)-bg,[y+dy,x+dx],order=3,mode='nearest');return from_/np.exp(zp)
def run(inn,out):
    Zo=np.array([grid(r) for r in out.itertuples()]);D=0;V=0;nn=0;dip=[]
    for r in inn.itertuples():
        q=np.argsort(abs(out.fwhm.values-r.fwhm)+abs(out.beta.values-r.beta)*.05)[:25];ref=Zo[q].mean(0);D=D+(ref-grid(r));nn+=1;dip.append(1-r.rel)
    return D/nn,np.median(Zo,0),nn
g=np.arange(-10,11.);e,n=np.meshgrid(g,g);w=np.hypot(e,n)<7
def loc(D,s0,box=2.5):
    f=lambda p:((p[0]*np.exp(-.5*((e-p[1])**2+(n-p[2])**2)/p[3]**2)+p[4]-D))[w];r=least_squares(f,[D[10,10],0,0,s0,0],x_scale=[abs(D).max(),.1,.1,.2,abs(D).max()*.1]);return r.x
rng=np.random.default_rng(3)
if __name__=='__main__':
    for b in 'rg':
        q=d[d.band==b];p=ph[q.index];inn=q[(p<.04)];out=q[(p>.09)];D,S,k=run(inn,out);a=loc(D,1.1);B=np.array([loc(run(inn.iloc[rng.integers(0,len(inn),len(inn))],out)[0],1.1)[1:3] for _ in range(60)]);sd=B.std(0)
        # control: clear images against clear images
        ctl=[abs(run(out.iloc[rng.choice(len(out),len(inn),False)],out)[0][10,10]) for _ in range(20)]
        print(b,'in eclipse',len(inn),'clear',len(out),'missing light at east %.3f+-%.3f north %.3f+-%.3f arcsec'%(a[1],sd[0],a[2],sd[1]),'signal',D[10,10],'control rms',np.std(ctl)+np.mean(ctl));O[b]=dict(n_in=len(inn),n_out=len(out),east=a[1],north=a[2],err=sd.tolist(),signal=D[10,10],control=float(np.sqrt(np.mean(np.square(ctl)))))
        for nm,(x,y) in NB.items():O[b][nm]=float((((a[1]-x)/np.hypot(sd[0],.05))**2+((a[2]-y)/np.hypot(sd[1],.05))**2)**.5);print('   ',nm,'(%.2f,%.2f)'%(x,y),'off by %.1f sigma'%O[b][nm])
    json.dump(O,open('where.json','w'),indent=1,default=float)
