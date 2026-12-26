from gq import q
from getall import fetch
for t in('gaiadr3','gaiadr4'):
    r=q(f"select * from {t}.nss_two_body_orbit where source_id=3208488866742992000",f'nss_{t}.csv')
    if r:
        import csv,io
        for d in csv.DictReader(io.StringIO(r)):print(t,{k:v for k,v in d.items() if v and k!='corr_vec'})
    r=q(f"select * from {t}.gaia_source where source_id=3208488866742992000",f'src_{t}.csv')
    if r:
        for d in csv.DictReader(io.StringIO(r)):print(t,{k:v for k,v in d.items() if any(s in k for s in('parallax','g_mean_mag','bp_rp','ruwe','radial','rv_','vbroad','teff','logg','mh_gs','ag_g'))})
d=fetch(['3208488866742992000']);d.to_csv('rv.csv',index=False);print(d.to_string())
