"""Gaia DR4 epoch photometry of the two DR4 sources at the position, from the public parquet files."""
import requests,re,duckdb,sys
from getall import quad
B='https://gaia-dr4.eu-1.cdn77-storage.com/'
def keys(pre):return re.findall(r'<Key>([^<]+\.parquet)</Key>',requests.get(B,params={'prefix':pre,'list-type':'2'},timeout=60).text)
from gq import q
t=q("select source_id,ra,dec,phot_g_mean_mag,bp_rp,phot_g_n_obs,ruwe,phot_variable_flag from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',295.68695,31.77757,0.0022))",'near.csv');print(t)
if __name__=='__main__':
    c=duckdb.connect();c.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=120')
    s='2033269820427764224';z=quad(s)
    for n in range(12,0,-1):
        k=keys(f'Gaia/gdr4/Photometry/EpochPhotometry/data/region={z[:n]}/')
        if k:break
    F=['https://cdn.gea.esac.esa.int/'+x for x in k];ids=[l.split(',')[0] for l in t.splitlines()[1:]]
    d=c.execute(f"SELECT source_id,transit_id,g_obs_time,g_flux,g_flux_error,g_mag,g_n_obs,rp_flux,rp_flux_error,bp_flux,bp_flux_error,transit_proc_flags FROM read_parquet({F}) WHERE source_id IN ({','.join(ids)}) ORDER BY source_id,g_obs_time").fetchdf();d.to_csv('gaia_epoch.csv',index=False);print(d.groupby('source_id').agg(n=('g_flux','count'),med=('g_mag','median'),sd=('g_mag','std')))
