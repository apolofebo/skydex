"""Comparison stars in three brightness ranges, within 6 degrees of one sky position, and their Gaia DR4 visit velocities."""
import pandas as pd
from gq import q
from getall import fetch
for a,b in((12.5,13.1),(13.1,13.5),(13.5,13.97)):
    q(f"""select top 450 source_id,phot_g_mean_mag,bp_rp,grvs_mag,radial_velocity,radial_velocity_error,rv_nb_transits,teff,ruwe from gaiadr4.gaia_source
where 1=contains(point('ICRS',ra,dec),circle('ICRS',74.38011,-9.212073,6)) and grvs_mag between {a} and {b} and bp_rp between 0.85 and 1.4 and radial_velocity is not null and ruwe<1.4""",f'cs_{a}.csv')
    s=pd.read_csv(f'cs_{a}.csv',dtype={'source_id':str});d=fetch(list(s.source_id)).dropna(subset=['v']);d.to_csv(f'crv_{a}.csv',index=False);print(a,len(s),d.source_id.nunique(),len(d),s.radial_velocity_error.median(),flush=True)
