"""Gaia DR4 epoch astrometry, visit velocities and orbits of TIC 339809752."""
import requests
from getall import fetch
from gq import q
S='4507965517483993856'
c=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(RETRIEVAL_TYPE='EPOCH_ASTROMETRY',ID=S,RELEASE='Gaia DR4',FORMAT='csv'),timeout=200).content;open('ast.csv','wb').write(c);print(len(c))
d=fetch([S]);d.to_csv('rv.csv',index=False);print(d.groupby('valid').v.agg(['count','std']),d.e.median())
q(f'SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id={S}','nss.csv');q(f'SELECT * FROM gaiadr4.rvs_two_body_orbit WHERE source_id={S}','rvorb.csv')
