import numpy as np
from astropy.io import fits
from scipy.optimize import minimize
from scipy.ndimage import gaussian_filter1d
W='work/break_wing/'
def load_rmf(f):
    h=fits.open(f); m=h['MATRIX'].data; n=len(h['EBOUNDS'].data); eb=h['EBOUNDS'].data
    off=1 if eb['CHANNEL'][0]==1 else 0
    for k,c in enumerate(h['MATRIX'].columns.names):
        if c=='F_CHAN': off=h['MATRIX'].header.get('TLMIN%d'%(k+1),off)
    el=np.asarray(m['ENERG_LO'],float); eh=np.asarray(m['ENERG_HI'],float)
    return dict(m=m,n=n,el=el,eh=eh,off=off,cl=np.asarray(eb['E_MIN'],float),ch=np.asarray(eb['E_MAX'],float))
def row(R,i):
    r=R['m'][i]; o=np.zeros(R['n']); fc=np.atleast_1d(r['F_CHAN']);nc=np.atleast_1d(r['N_CHAN']);p=0
    for f,c in zip(fc[:r['N_GRP']],nc[:r['N_GRP']]):
        o[f-R['off']:f-R['off']+c]=r['MATRIX'][p:p+c]; p+=c
    return o
def line(R,E):  # interpolated unit response at E keV, on 1 eV shift interpolation
    c=0.5*(R['el']+R['eh']); i=np.searchsorted(c,E)-1; w=(E-c[i])/(c[i+1]-c[i])
    a=row(R,i);b=row(R,i+1); return a*(1-w)+b*w
def shift(v,cc,d): # move spectrum by d keV up
    return np.interp(cc-d,cc,v)
