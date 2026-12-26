"""How the four input tables were downloaded (they are included, so this is optional). Writes to ./raw"""
import requests,os
os.makedirs('raw',exist_ok=True);ra,de=97.298377,-28.09939
PS='https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/';SM='https://api.skymapper.nci.org.au/public/tap/sync'
def tap(q,f):
    r=requests.post(SM,data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=200000,QUERY=q),timeout=600);r.raise_for_status();open('raw/'+f,'w').write(r.text);return r.text
open('raw/ps1_detection.csv','w').write(requests.get(PS+'detection.csv',params=dict(ra=ra,dec=de,radius=.0015,pagesize=5000),timeout=300).text)
# comparison stars: mean.csv within 0.12 deg, nDetections > 25, 15.5 < g < 18.9, |r_psf - r_kron| < 0.06; then detection.csv for each objID
open('raw/ps1_field.csv','w').write(requests.get(PS+'mean.csv',params={'ra':ra,'dec':de,'radius':.12,'pagesize':50000,'nDetections.gt':25},timeout=300).text)
t=tap(f"SELECT m.object_id,m.raj2000,m.dej2000,m.g_psf,m.r_psf,m.v_psf,m.ngood FROM dr4.master m WHERE 1=CONTAINS(POINT('ICRS',m.raj2000,m.dej2000),CIRCLE('ICRS',{ra},{de},0.25)) AND m.g_psf BETWEEN 15.5 AND 18.4 AND m.class_star>0.9 AND m.ngood>15",'sm_m.csv')
# the 240 nearest with 15.8 < g < 18.3, in groups of 20
rows=[r.split(',') for r in t.splitlines()[1:]];rows=sorted((r for r in rows if 15.8<float(r[3])<18.3),key=lambda r:((float(r[1])-ra)*.882)**2+(float(r[2])-de)**2)[:240]
for i in range(0,240,20):tap("SELECT object_id,image_id,filter,mag_psf,e_mag_psf,flags,nimaflags FROM dr4.photometry WHERE object_id IN (%s)"%','.join(r[0] for r in rows[i:i+20]),f'sm_{i:03d}.csv')
