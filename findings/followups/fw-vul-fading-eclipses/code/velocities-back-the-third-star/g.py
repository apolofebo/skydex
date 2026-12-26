import csv,io
from gq import q
S='2025117972507515264'
for t in('gaiadr4.nss_two_body_orbit','gaiadr3.nss_two_body_orbit','gaiadr3.gaia_source'):
    r=q(f"select * from {t} where source_id={S}",t.replace('.','_')+'.csv')
    for d in csv.DictReader(io.StringIO(r or '')):print(t,{k:v for k,v in d.items() if v and not any(x in k for x in('corr','flux','_id','solution'))},'\n')
