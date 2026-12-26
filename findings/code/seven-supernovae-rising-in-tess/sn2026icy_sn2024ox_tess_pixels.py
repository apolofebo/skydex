"""SN 2026icy and SN 2024ox: two-hour means of the public TESS images.
Usage: python3 sn2026icy_sn2024ox_tess_pixels.py TESSCUT.zip RA DEC QUIET_FROM QUIET_TO OUT.npz   (31 x 31 pixels, sectors 102 and 73)"""
import sys
import zipfile,io,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
zf,ra,de,tref0,tref1,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),sys.argv[6]
z=zipfile.ZipFile(zf); n=z.namelist()[0]; h=fits.open(io.BytesIO(z.read(n))); d=h[1].data; w=WCS(h[2].header)
x0,y0=w.all_world2pix(ra,de,0); print(n,'xy',x0,y0,'shape',d['FLUX'].shape, h[1].columns.names)
t=d['TIME'].astype(float); q=d['QUALITY']; F=d['FLUX'].astype(float); pc=np.c_[d['POS_CORR1'],d['POS_CORR2']].astype(float) if 'POS_CORR1' in h[1].columns.names else np.zeros((len(t),2))
ok=np.isfinite(t)&np.isfinite(F).all((1,2))&(q==0)&(t>0); print('cad',len(t),'good',ok.sum(),'range',t[ok].min(),t[ok].max()); 
g=np.diff(t[ok]); print('gaps>0.15d',[(round(a,2),round(b,2)) for a,b in zip(t[ok][:-1][g>.15],t[ok][1:][g>.15])])
t,F,pc=t[ok],F[ok],pc[ok]
W=1/12; e=np.arange(t.min(),t.max(),W); T,C,E=[],[],[]
for a in e:
    m=(t>=a)&(t<a+W)
    if m.sum()<12: continue
    T.append(t[m].mean()); C.append(np.median(F[m],0)); E.append(F[m].std(0)/np.sqrt(m.sum()))
T,C=np.array(T),np.array(C); ref=np.median(C[(T>tref0)&(T<tref1)],0)
np.savez_compressed(out,T=T,C=C,ref=ref,x0=x0,y0=y0); print('bins',len(T))
