"""Download the three GALEX all-sky survey images that cover the star in both ultraviolet bands (MAST) into ./uv. python3 getuv.py"""
import warnings,requests,os;warnings.filterwarnings('ignore')
from astroquery.mast import Observations as O
os.makedirs('uv',exist_ok=True)
for r in O.get_product_list(O.query_criteria(coordinates='183.426297 -47.460401',radius='3 arcmin',obs_collection='GALEX')):
    u=r['dataURI'];f='uv/'+u.split('/')[-1]
    if 'AIS_434_0001_' in f and any(u.endswith(x) for x in('nd-int.fits.gz','fd-int.fits.gz','d-rrhr.fits.gz','xd-mcat.fits.gz')) and not os.path.exists(f):open(f,'wb').write(requests.get(u if u.startswith('http') else 'https://mast.stsci.edu/api/v0.1/Download/file?uri='+u,timeout=300).content)
