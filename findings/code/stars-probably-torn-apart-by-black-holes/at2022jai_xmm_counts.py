"""AT 2022jai: counts by band in the public XMM-Newton spectra of observation 0901870201 (folder given as argument)."""
import sys
import glob,numpy as np
from astropy.io import fits
P=sys.argv[1]; ra,de=141.55188,4.83063
for f in sorted(glob.glob(P+'/*SRSPEC0*.FTZ')):
    h=fits.open(f); s=h['SPECTRUM']; H=s.header
    if np.hypot((H['SRC_RA']-ra)*np.cos(np.radians(de)),H['SRC_DEC']-de)*3600>8: continue
    b=fits.open(P+'/'+H['BACKFILE'])['SPECTRUM']; a=fits.open(P+'/'+H['ANCRFILE'])['SPECRESP'].data
    c=s.data['COUNTS'].astype(float); bc=b.data['COUNTS'].astype(float); r=H['BACKSCAL']/b.header['BACKSCAL']*H['EXPOSURE']/b.header['EXPOSURE']
    pn='PNS' in f; w=5. if pn else 12000/len(c) if len(c)<4000 else 5.
    E=(s.data['CHANNEL']+.5)*w/1000; em=.5*(a['ENERG_LO']+a['ENERG_HI']); A=np.interp(E,em,a['SPECRESP'])
    print(f.split('/')[-1],'exp %.0f'%H['EXPOSURE'],'src',c.sum(),'chan',len(c))
    for lo,hi in ((.2,.5),(.5,1),(1,2),(2,4.5),(4.5,10)):
        k=(E>=lo)&(E<hi); n=c[k].sum(); m=bc[k].sum()*r; e=np.sqrt(n+bc[k].sum()*r*r); g=k&(A>20); F=((c[g]-bc[g]*r)/A[g]*E[g]).sum()/H['EXPOSURE']*1.602e-9; print('   %.1f-%.1f src %d bkg %.1f net %.1f+-%.1f flux %.2e'%(lo,hi,n,m,n-m,e,F))
