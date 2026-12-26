"""AT 2022czy: NICER rate, 0.4 to 1 keV, per quiet interval (rate at 4 to 8 keV below 0.35 per second), scaled to 50 detector modules. Reads the files of nicer_download.py."""
import numpy as np,glob,os,csv,re,warnings,collections;warnings.filterwarnings('ignore')
from astropy.io import fits
rows=[]
for f in sorted(glob.glob('nicer/*.evt.gz')):
    h=fits.open(f);e=h['EVENTS'].data;g=h['GTI'].data;E=e['PI']*10.;t=e['TIME'];hd=h['EVENTS'].header;mj0=hd['MJDREFI']+hd['MJDREFF'];o=os.path.basename(f)[:10]
    for a,b in zip(g['START'],g['STOP']):
        if b-a<60:continue
        z=(t>=a)&(t<b);n=len(np.unique(e['DET_ID'][z]))
        if n<20:continue
        k=50/n/(b-a);s=(z&(E>=400)&(E<1000)).sum();hh=(z&(E>=4000)&(E<8000)).sum()*k
        rows.append((o,mj0+(a+b)/2/86400,b-a,n,s*k,np.sqrt(s+1)*k,hh))
Q=[r for r in rows if r[6]<.35]
with open('nicer_quiet.csv','w') as g:
    c=csv.writer(g);c.writerow('obsid mjd exp nfpm rate_0.4_1keV_per50fpm err rate_4_8keV'.split());c.writerows([[r[0]]+[round(float(x),4) for x in r[1:]] for r in Q])
q=np.array([r[1:] for r in Q])
def st(a,b):
    z=(q[:,0]>a)&(q[:,0]<b);w=q[z,1];r=(q[z,3]*w).sum()/w.sum();return z.sum(),round(w.sum()),round(r,3),round(np.sqrt((q[z,4]**2*w**2).sum())/w.sum(),3),'scatter',round(q[z,3].std(),2)
for nm,a,b in (('May22',59700,59720),('Feb-Apr24',60350,60430),('12May24',60441,60443),('26May24',60456,60457),('Jun-Jul24',60470,60495),('Mar-Apr25',60700,60800)):print(nm,st(a,b))
print('last on',q[q[:,0]<60450][-1][:4],'first off',q[q[:,0]>60450][0][:4])
