import sys,numpy as np
from astropy.io import fits
def pair(tic,s,out='qlp'):
    a=fits.getdata(f'{out}/{tic}_{s}_QLP.fits',1);b=fits.getdata(f'{out}/{tic}_{s}_SPOC.fits',1)
    c,i,j=np.intersect1d(a['CADENCENO'],b['CADENCENO'],return_indices=True);q,t,k=a['TIME'][i],b['TIME'][j],b['TIMECORR'][j];g=np.isfinite(q)&np.isfinite(t)&(q>0)&(t>0);return c[g],q[g].astype(float),t[g].astype(float),k[g].astype(float)*86400,a['ORBITID'][i][g]
if __name__=='__main__':
    for s in map(int,sys.argv[2].split(',')):
        c,q,t,k,o=pair(int(sys.argv[1]),s);d=(q-t)*86400
        print('S%d n=%d  QLP-SPOC s: median %.2f'%(s,len(c),np.median(d)))
        for z in np.unique(o):
            i=np.where(o==z)[0];i=i[np.linspace(0,len(i)-1,6).astype(int)];print('   orbit',z,'t',t[i].round(1),'diff',d[i].round(1),'corr',k[i].round(1))
