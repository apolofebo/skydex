from gq import q
from getall import fetch
import pandas as pd
S='2559617237867109888'
print(q(f"select * from gaiadr3.gaia_source where source_id={S}",'dr3.csv')is not None)
d=pd.read_csv('dr3.csv').iloc[0]
for k in 'ra dec parallax parallax_error phot_g_mean_mag bp_rp ruwe rv_nb_transits radial_velocity radial_velocity_error rv_amplitude_robust rv_template_teff vbroad vbroad_error grvs_mag teff_gspphot logg_gspphot'.split():print(k,d.get(k))
t=q(f"select * from gaiadr3.astrophysical_parameters where source_id={S}",'ap.csv')
if t:
    a=pd.read_csv('ap.csv').iloc[0]
    for k in a.index:
        if ('flame' in k or 'gspspec' in k or k.startswith(('teff','logg','mh','ag_')) ) and 'flags' not in k and pd.notna(a[k]) and 'fem' not in k:print(k,str(a[k])[:40])
print(q("select source_id,ra,dec,phot_g_mean_mag,bp_rp,parallax,ruwe from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',20.890296,2.724701,0.017))",'near4.csv'))
print(q(f"select * from gaiadr4.nss_two_body_orbit where source_id={S}",'nss.csv'))
r=fetch([S]);r.to_csv('rv.csv',index=False);print(r.to_string())
