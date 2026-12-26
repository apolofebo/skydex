"""Gaia velocities, Gaia orbit and star data of TIC 165413845, and every TESS QLP light curve at MAST."""
from gq import q
from getall import fetch
import requests,pandas as pd
S='735368430517445120'
q(f"select * from gaiadr3.gaia_source where source_id={S}",'dr3.csv');q(f"select * from gaiadr3.astrophysical_parameters where source_id={S}",'ap.csv');q(f"select * from gaiadr4.nss_two_body_orbit where source_id={S}",'nss.csv')
r=fetch([S]);r.to_csv('rv.csv',index=False);print(r.drop(columns='source_id').to_string())
d=pd.read_csv('dr3.csv').iloc[0];print(d[['parallax','phot_g_mean_mag','bp_rp','ruwe','rv_amplitude_robust','rv_nb_transits','vbroad','grvs_mag','teff_gspphot']].to_string())
a=pd.read_csv('ap.csv').iloc[0];print(a[['radius_flame','mass_flame','radius_flame_lower','radius_flame_upper','mass_flame_lower','mass_flame_upper','teff_gspphot','logg_gspphot','mh_gspphot']].to_string())
n=pd.read_csv('nss.csv').iloc[0].dropna();print(n.to_string()[:5000])
for s in(21,48,75,102):
    u=f"https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/qlp/s{s:04d}/0000/0001/6541/3845/hlsp_qlp_tess_ffi_s{s:04d}-0000000165413845_tess_v01_llc.fits";x=requests.get(u,timeout=200);print(s,x.status_code,len(x.content))
    if x.ok:open(f'q{s}.fits','wb').write(x.content)
