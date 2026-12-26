"""GALAH spectra of the host (public TAP service of AAO Data Central)."""
import requests,io,pandas as pd
def q(s):
    r=requests.post('https://datacentral.org.au/vo/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=s),timeout=170).text
    return pd.read_csv(io.StringIO(r)) if not r.startswith('<?xml') else print(r[:900])
if __name__=='__main__':
    for t in('mainspectable','mainstartable'):
        c=q(f"select column_name from tap_schema.columns where table_name='galah_dr4.{t}'");n=[x for x in c.column_name if x.lower().startswith('gaia') and 'source' in x.lower()];print(t,n,[x for x in c.column_name if any(w in x.lower() for w in('rv','mjd','sb2','age','mass','r_','radius'))][:60])
        d=q(f"select * from galah_dr4.{t} where {n[0]}=6384905017959478272")
        if d is not None:
            d.to_csv(f'galah_{t}.csv',index=False)
            for _,r in d.iterrows():print({k:r[k] for k in d.columns if any(w in k.lower() for w in('rv','mjd','sobject','teff','logg','fe_h','vsini','sb2','flag_sp','age','mass','snr_px','lbol','radius'))})
    d=q("select * from galah_dr3.vac_rv where sobject_id=150831005001312")
    if d is not None:print(d.T.to_string())
