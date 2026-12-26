"""Is the star as bright as a binary of this kind must be? Radius needed by the light curve + model atmospheres + reddening from the colour -> distance, against Gaia."""
import numpy as np,json,os,requests
from astropy.io import fits
from dust_extinction.parameter_averages import F99
import astropy.units as u
os.makedirs('ck',exist_ok=True);W=np.arange(3200.,11000.,10.)
def get(p,url):
    if not os.path.exists(p):open(p,'wb').write(requests.get(url,timeout=120).content)
    return p
Q={b:(lambda a:np.interp(W,a[:,0],a[:,1],left=0,right=0))(np.loadtxt(get(f'ck/{b}.dat',f'https://svo2.cab.inta-csic.es/theory/fps/getdata.php?format=ascii&id=GAIA/GAIA3.{b}'))) for b in('G','Gbp','Grp')}
AB=dict(G=.1136,Gbp=.0155,Grp=.3561)
def mag(F,b):return -2.5*np.log10((F*Q[b]*W).sum()/(Q[b]/W).sum()/2.998e18)-48.6-AB[b]
g,col=16.741,.108;O=[]
for T in(25000,32000):
    h=fits.open(get(f'ck/p00_{T}.fits',f'https://archive.stsci.edu/hlsps/reference-atlases/cdbs/grid/ck04models/ckp00/ckp00_{T}.fits'))[1].data;F=np.interp(W,h['WAVELENGTH'],h['g50'])
    f=lambda e:F*F99(Rv=3.1).extinguish(W*u.AA,Ebv=e);E=np.arange(.02,1,.01);c=np.array([mag(f(e),'Gbp')-mag(f(e),'Grp') for e in E]);e=float(np.interp(col,c,E));m0=mag(f(e),'G')
    for x in json.load(open('pred.json')):
        if x['T']==T:   # surface flux F at the star: m = m0 -5log(R/d)
            d=x['R']*2.25461e-8*10**((g-m0)/5);O.append((T,x['M1'],x['M1']*x['q'],x['inc'],x['R'],e,d))
O=np.array(O);plx=1e3/O[:,6]
for T in(25000,32000):
    k=O[:,0]==T;print(T,'E(B-V) %.2f'%O[k,5][0],'R',np.percentile(O[k,4],[0,50,100]).round(3),'distance pc',np.percentile(O[k,6],[0,50,100]).round(),'parallax',np.percentile(plx[k],[0,50,100]).round(3))
json.dump(O.tolist(),open('size.json','w'))
