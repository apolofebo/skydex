"""WISE and NEOWISE single exposures from IRSA, medians per visit. Usage: python3 wise_epochs.py NAME RA DEC"""
# own WISE check: same product type (single-exposure source tables) in 2010-11 and 2014-24, profile AND aperture mags, target + neighbours of like brightness
import urllib.parse, urllib.request
import numpy as np,pandas as pd
from astropy.table import Table
import sys,warnings; warnings.simplefilter('ignore')
def cone(cat,ra,dec,cols,r=4):
    u='https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?'+urllib.parse.urlencode(dict(catalog=cat,spatial='cone',objstr='%f %+f'%(ra,dec),radius=r,radunits='arcsec',outfmt=1,selcols=cols))
    b=urllib.request.urlopen(u,timeout=120).read().decode(errors='replace')
    try: return Table.read(b,format='ascii.ipac').to_pandas()
    except Exception as e: return pd.DataFrame()
C='mjd,ra,dec,w1mpro,w1sigmpro,w2mpro,w2sigmpro,w1rchi2,w2rchi2,w1mag_2,w2mag_2,w1mag_4,w2mag_4,cc_flags,qual_frame,saa_sep,nb'
def lc(n,ra,dec):
    L=[]
    for cat in ('allsky_4band_p1bs_psd','allsky_3band_p1bs_psd','allsky_2band_p1bs_psd','neowiser_p1bs_psd'):
        d=cone(cat,ra,dec,C); 
        if len(d): d['cat']=cat[:9]; L.append(d)
    d=pd.concat(L); 
    for c in d.columns:
        if c not in ('cat','cc_flags'): d[c]=pd.to_numeric(d[c],errors='coerce')
    d=d[(d.qual_frame>0)].sort_values('mjd'); d.to_csv('wise_%s.csv'%n,index=False)
    g=(d.mjd.diff()>60).cumsum()
    r=d.groupby(g).agg(mjd=('mjd','median'),k=('mjd','size'),w1=('w1mpro','median'),s1=('w1mpro','std'),w2=('w2mpro','median'),s2=('w2mpro','std'),a1=('w1mag_2','median'),a2=('w2mag_2','median'),b1=('w1mag_4','median'),b2=('w2mag_4','median'),x1=('w1rchi2','median'),x2=('w2rchi2','median'))
    r['yr']=2000+(r.mjd-51544)/365.25
    print('##',n); print(r[['yr','k','w1','s1','w2','s2','a1','a2','b1','b2','x1','x2']].round(2).to_string(index=False),flush=True)
lc(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]))
