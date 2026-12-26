"""Obtain only public, known SkyBoT name ephemerides from JPL, one at a time."""
import csv,datetime,hashlib,json,sys,time
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode

CLOCKS='julian calendar adjusted start mid end'.split()
def request(r):
    times=sorted(float(r[c])+2400000.5 for c in CLOCKS)
    args=dict(COMMAND='DES='+r['name']+';', CENTER='309', EPHEM_TYPE='OBSERVER', QUANTITIES='1',
              ANG_FORMAT='DEG',CSV_FORMAT='YES', EXTRA_PREC='YES',TIME_DIGITS='FRACSEC',
              REF_SYSTEM='ICRF',CAL_FORMAT='JD',TLIST=' '.join('%.9f'%x for x in times))
    return 'https://ssd.jpl.nasa.gov/api/horizons.api?'+urlencode({'format':'json',**{k:"'"+v+"'" for k,v in args.items()}})
def main():
    folder=Path('jpl')
    folder.mkdir(exist_ok=True)
    for r in list(csv.DictReader(open('chosen.csv')))[:int(sys.argv[1])]:
        out=folder/(r['number']+'.json')
        if out.exists():continue
        url=request(r)
        try:
            with urlopen(url,timeout=30) as f: data=f.read()
        except OSError as exc:
            print('FAILED',r['number'],repr(exc),flush=True)
            raise
        out.write_bytes(data)
        print(datetime.datetime.now(datetime.timezone.utc),r['number'],hashlib.sha256(data).hexdigest(),url,flush=True)
        if b'$$SOE' not in data: raise ValueError('Unresolved object, keep and inspect response')
        time.sleep(.6)
if __name__=="__main__":main()
