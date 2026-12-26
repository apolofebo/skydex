"""Gaia DR4 epoch astrometry and visit velocities for FW Vul."""
import requests
from getall import fetch
S='2025117972507515264'
c=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(RETRIEVAL_TYPE='EPOCH_ASTROMETRY',ID=S,RELEASE='Gaia DR4',FORMAT='csv'),timeout=100).content
open('ast.csv','wb').write(c);print(len(c),c[:600]);d=fetch([S]);d.to_csv('rv.csv',index=False);print(d.to_string())
