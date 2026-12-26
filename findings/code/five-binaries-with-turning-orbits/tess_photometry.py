"""TESS full-frame cut-outs -> tess_eclipses.csv rows for one star.
usage: python3 tess_photometry.py KEY CUTOUT.zip [CUTOUT.zip ...]     (needs numpy, astropy)
Cut-outs: https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=RA&dec=DEC&y=7&x=7&units=px&sector=N
Steps: images with a quality flag dropped; mean of the ten faintest pixels taken off as sky; every pixel levelled on 0.6-day medians
of the points outside the eclipses; the nine central pixels added with weights = eclipse signal / noise^2 and scaled so that the
eclipses have the depth ZTF r gives; medians in 10-minute steps from the fixed clock. A sector where the star lies off the light-sensitive area is
left out (ZTF J220228 in sector 76, ZTF J193906 in sectors 41 and 81)."""
import sys,io,re,zipfile,csv; sys.dont_write_bytecode=True
import numpy as np; from astropy.io import fits; from turning import *
def sh(u,d,g): x=np.clip(np.abs(u/d),0,12); return 1-(1-np.exp(1-np.cosh(x)))**g
def wr(x): return (x+.5)%1-.5
def sector(s,path):
    P=float(SH[s]['period_d']); z=zipfile.ZipFile(path); name=[x for x in z.namelist() if x.endswith('.fits')][0]; sec=int(re.search(r'-s(\d{4})-',name).group(1)); d=fits.open(io.BytesIO(z.read(name)))[1].data
    t=np.array(d['TIME'],float); F=np.array(d['FLUX'],float).reshape(len(t),-1); ex=np.nanmedian(np.diff(t)); k=np.isfinite(t)&(np.array(d['QUALITY'])==0)&np.isfinite(F).all(1); t,F=t[k],F[k]
    m=t+57000-.5-69.184/86400; ph=(m-TREF)/P; L=[(e,)+par(s,e) for e in ('main','second')]; ecl=np.zeros(len(m),bool)
    for e,c,w,g,_ in L: ecl|=np.abs(wr(ph-c))<min(.12,5*w/P/1440)
    A=F-F[:,np.argsort(np.median(F,0))[:10]].mean(1)[:,None]; ed=np.arange(m[0],m[-1]+.6,.6)
    for i in range(49):
        c,v=[],[]
        for a,b in zip(ed[:-1],ed[1:]):
            q=~ecl&(m>=a)&(m<b)
            if q.sum()>=5: c.append(m[q].mean()); v.append(np.median(A[q,i]))
        A[:,i]-=np.interp(m,c,v)
    def model(shift):
        x=np.zeros(len(m))
        for (e,c,w,g,_),q in zip(L,shift):
            for j in np.linspace(-.5,.5,7)*ex*1440: x+=(1-10**(-.4*float(SH[s]['depth_%s_r'%e])*sh(wr(ph-c)*P*1440-q+j,w,g)))/7
        return x
    pix=[r*7+c for r in (2,3,4) for c in (2,3,4)]; y=A[:,pix].sum(1); best=None
    for a in range(-60,61,10):
        for b in range(-60,61,10):
            X=np.c_[model((a,b)),np.ones(len(m))]; r=y-X @ np.linalg.lstsq(X,y,rcond=None)[0]; c=np.minimum((r/(1.4826*np.median(np.abs(r))+1e-9))**2,16).sum()
            if best is None or c<best[0]: best=(c,a,b)
    X=np.c_[model(best[1:]),np.ones(len(m))]; amp=-np.linalg.lstsq(X,A,rcond=None)[0][0]; s0=1.4826*np.median(np.abs(A),0); w=np.zeros(49); w[pix]=np.maximum(amp[pix],0)/s0[pix]**2; y=(A*w).sum(1)/(amp*w).sum(); sg=1.4826*np.median(np.abs(y-np.median(y)))
    if sg>.3: print('left out',s,sec,file=sys.stderr); return
    for e,c,*_ in L:
        u=wr(ph-c)*P*1440
        for l in range(-300,300,10):
            q=(u>=l)&(u<l+10); n=int(q.sum())
            if n>1: yield s,sec,'%.3f'%m.mean(),'%.1f'%(ex*1440),e,'%.1f'%u[q].mean(),'%.4f'%-(np.median(y[q]) if n>4 else y[q].mean()),'%.4f'%(1.25*sg/n**.5),n
if __name__=='__main__':
    w=csv.writer(sys.stdout); w.writerow('star sector mjd exposure_min eclipse minutes light_lost error images'.split())
    for f in sys.argv[2:]: w.writerows(sector(sys.argv[1],f))
