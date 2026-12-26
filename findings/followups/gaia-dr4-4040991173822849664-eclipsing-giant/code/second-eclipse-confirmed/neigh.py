"""Do neighbours fade on the same nights? ASAS-SN light curves of similar stars nearby, same method."""
import csv,io,requests,time,numpy as np
from gq import q
from nights import nights,bin1
import json
B='https://asassn-v3.ifa.hawaii.edu/v3';r=list(csv.DictReader(io.StringIO(q("select source_id,ra,dec,phot_g_mean_mag as gm from gaiadr3.gaia_source where ra>265.38 and ra<265.98 and dec>-36.19 and dec<-35.70 and phot_g_mean_mag>11.6 and phot_g_mean_mag<12.6",'near.csv'))))
r=[d for d in r if d['source_id']!='4040991173822849664'];r=sorted(r,key=lambda d:np.hypot((float(d['ra'])-265.681)*.81,float(d['dec'])+35.9457))[:8]
P,a,b=457.63,58769.63,58966.27;o=[]
for i,d in enumerate([None]+r):
    f='v3.csv' if d is None else f'n{i}.csv'
    if d:
        j=requests.get(f"{B}/stars/gaia/dr3/{d['source_id']}",timeout=60).json()
        if not j.get('matches'):print('none');continue
        open(f,'w').write(requests.get(f"{B}/stars/{j['matches'][0]['star_id']}/lc?format=csv",timeout=100).text);time.sleep(1)
    try:n=bin1(nights(f))
    except Exception as e:print(repr(e)[:80]);continue
    s=[]
    for m in(a,b):x=abs((n.t-m+P/2)%P-P/2)<1.8;s+=[int(x.sum()),round(float(n.dm[x].median()),3)]
    print('target' if d is None else d['source_id'],'' if d is None else d['gm'][:5],'deep nights, median',s[:2],'shallow',s[2:],'scatter',round(float(1.4826*np.median(abs(n.dm))),3))
