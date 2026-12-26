"""Gaia DR4 visit velocities of comparison stars: similar colour and RVS magnitude to TIC 138825562, no binary flag, in the same public files or nearby. -> control_stars.csv, control_rv.csv"""
import re,requests,duckdb,pandas as pd,numpy as np
from gq import q
q('''select top 400 source_id,ra,dec,phot_g_mean_mag,bp_rp,grvs_mag,radial_velocity,radial_velocity_error,rv_nb_transits,rv_expected_sig_to_noise,teff,ruwe,blended from gaiadr4.gaia_source
where 1=contains(point('ICRS',ra,dec),circle('ICRS',74.38011,-9.212073,5)) and grvs_mag between 13.4 and 13.85 and bp_rp between 0.95 and 1.25 and radial_velocity is not null and ruwe<1.4''','control_stars.csv',12)
S=pd.read_csv('control_stars.csv',dtype={'source_id':str});print(len(S),S.radial_velocity_error.describe())
def quad(sid):
    hp=int(sid)>>35;b,rem=hp>>24,hp&((1<<24)-1);return {10:'A',11:'B'}.get(b,str(b))+''.join(str((rem>>(2*i))&3) for i in range(11,-1,-1))
S['q']=[quad(s) for s in S.source_id];keys={}
def files(sid):
    z=quad(sid)
    for n in range(8,0,-1):
        if z[:n] not in keys:keys[z[:n]]=re.findall(r'<Key>([^<]+\.parquet)</Key>',requests.get('https://gaia-dr4.eu-1.cdn77-storage.com/',params={'prefix':f'Gaia/gdr4/Spectroscopy/RvsEpochParametersSingle/data/region={z[:n]}/','list-type':'2'},timeout=60).text)
        if keys[z[:n]]:return keys[z[:n]]
    return []
F=sorted({k for s in S.source_id for k in files(s)});print(len(F),'files')
c=duckdb.connect();c.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=120; SET http_retries=5')
d=c.execute(f"SELECT source_id,obs_time_rv,radial_velocity,radial_velocity_error,rv_validity_flag FROM read_parquet({['https://cdn.gea.esac.esa.int/'+k for k in F]}) WHERE source_id IN ({','.join(S.source_id)}) ORDER BY source_id,obs_time_rv").fetchdf();d.to_csv('control_rv.csv',index=False);print(len(d),d.source_id.nunique());print(d.describe())
