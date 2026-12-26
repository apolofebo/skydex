"""AT 2022czy: fetches the cleaned NICER event files from HEASARC. nicer_visits.xml is a VOTable cone search of the table nicermastr with the columns name, obsid, time (MJD), exposure."""
import urllib.request,os,time,datetime,numpy as np,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.io.votable import parse_single_table
UA={'User-Agent':'archive-client/1.0'}
t=parse_single_table('nicer_visits.xml').to_table();R=sorted((float(r[2]),str(r[1]),float(r[3])) for r in t);TOT=0
print('MJD obsid T | 0.4-1.0 1.0-2.0 4-8 12-15 keV c/s | 0.4-1 by GTI')
for m,o,ex in R:
    if ex<200:continue
    d=(datetime.datetime(1858,11,17)+datetime.timedelta(days=m));p=f'nicer/{o}.evt.gz'
    if not os.path.exists(p):
        u=f"https://heasarc.gsfc.nasa.gov/FTP/nicer/data/obs/{d.year}_{d.month:02d}/{o}/xti/event_cl/ni{o}_0mpu7_cl.evt.gz"
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=170).read();open(p,'wb').write(b);TOT+=len(b)
        except Exception as e:print(o,u[-60:],e,flush=True);continue
        time.sleep(.5)
    try:
        h=fits.open(p);e=h['EVENTS'].data;g=h['GTI'].data;E=e['PI']*10.;tt=e['TIME'];T=(g['STOP']-g['START']).sum()
        nfpm=len(np.unique(e['DET_ID']));f=lambda a,b:((E>=a)&(E<b)).sum()/T
        s=[]
        for a,b in zip(g['START'],g['STOP']):
            if b-a>80:s.append('%.2f'%(((tt>=a)&(tt<b)&(E>=400)&(E<1000)).sum()/(b-a)))
        print('%.2f %s %4d fpm%d | %.2f %.2f %.3f %.3f | %s'%(m,o,T,nfpm,f(400,1000),f(1000,2000),f(4000,8000),f(12000,15000),' '.join(s[:12])),flush=True)
    except Exception as x:print(o,'read',x,flush=True)
print('MB',TOT/1e6)
