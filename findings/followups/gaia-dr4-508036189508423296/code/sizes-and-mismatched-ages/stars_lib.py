"""Temperatures of both stars and the dust, from each star's share of the light plus the total brightness in 14 filters. Castelli-Kurucz spectra (in ck/), Fitzpatrick 1999 dust. Then sizes, distance and mass."""
import numpy as np,json,os,requests
from astropy.io import fits
from scipy.interpolate import RegularGridInterpolator
from dust_extinction.parameter_averages import F99
import astropy.units as u
rng=np.random.default_rng(2);W=np.arange(3200.,24500.,20.);PCT=lambda v:np.percentile(v,[2.5,16,50,84,97.5]).tolist()
FL=['ZTF.g','ZTF.r','ZTF.i','PS1.g','PS1.r','PS1.i','PS1.z','PS1.y','2MASS.J','2MASS.H','2MASS.Ks','GAIA3.G','GAIA3.Gbp','GAIA3.Grp']
SV={'ZTF':'Palomar/','PS1':'PAN-STARRS/','2MA':'2MASS/','GAI':'GAIA/'}
AB=dict(zip(FL,[0]*8+[.91,1.39,1.85,.1136,.0155,.3561]))      # AB minus Vega
MAG=dict(zip(FL,[19.000,17.363,16.387,18.901,17.549,16.596,15.960,15.505,13.968,13.092,12.770,17.164,np.nan,np.nan]))
z=json.load(open('orbit.json'));SHARE={'ZTF.g':'L_zg','ZTF.r':'L_zr','ZTF.i':'L_zi','GAIA3.G':'L_g','GAIA3.Gbp':'L_bp','GAIA3.Grp':'L_rp'}
os.makedirs('ck',exist_ok=True)
def get(p,url):
    if not os.path.exists(p):open(p,'wb').write(requests.get(url,timeout=120).content)
    return p
Q={}
for f in FL:a=np.loadtxt(get(f'ck/{f}.dat',f'https://svo2.cab.inta-csic.es/theory/fps/getdata.php?format=ascii&id={SV[f[:3]]}{f}'));Q[f]=np.interp(W,a[:,0],a[:,1],left=0,right=0)
TC=[3500,3750,4000,4250,4500,4750,5000,5250,5500];TH=[6000,6500,7000,7500,8000,8500,9000,9500,10000,10500,11000,11500,12000,13000,14000,15000,17000,20000]
def sp(T,m,g):
    h=fits.open(get(f'ck/{m}_{T}.fits',f'https://archive.stsci.edu/hlsps/reference-atlases/cdbs/grid/ck04models/ck{m}/ck{m}_{T}.fits'))[1].data;return np.interp(W,h['WAVELENGTH'],h[g])
x=W*u.AA
