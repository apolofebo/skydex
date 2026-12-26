"""Select by public name before querying ephemerides. Run after kids_epoch.py."""
import csv,gzip,re,hashlib,datetime
from pathlib import Path

def year_mjd(y):
    year=int(y)
    a,b=datetime.date(year,1,1),datetime.date(year+1,1,1)
    return (a-datetime.date(1858,11,17)).days+(y-year)*(b-a).days

def read_csv(p):
    with gzip.open(p,'rt') as f:
        yield from csv.DictReader(f)

def select():
    used=set()
    for table in ['large','small']:
        with gzip.open('inputs/'+table+'.gz','rt') as src:
            rows=csv.DictReader((s for s in src if s.strip() and not s.startswith('#')),delimiter='\t')
            next(rows)
            next(rows)
            rows=list(rows)
        for band in 'giru':
            group=[r for r in rows if r['Band'].strip()==band]
            candidates={}
            for r in sorted(group,key=lambda p:int(p['Number']),reverse=True):
                name=r['SkybotName'].strip()
                if re.fullmatch(r'(?:19|20)[0-9]{2} [A-Z]{2}[0-9]*',name):
                    candidates[name]=r
            ordered=sorted(candidates.keys()-used,key=lambda n:hashlib.sha256(('KiDS-285|'+n).encode()).digest())
            print(table,band,len(group),sum(bool(r['SkybotName'].strip()) for r in group),len(candidates),len(ordered),ordered[:3])
            for name in ordered[:3]:
                used.add(name)
                yield table,candidates[name]

def main():
    chosen=list(select())
    if len(chosen)!=24: raise ValueError("Unexpected sample size")
    with open('matches.csv') as f:
        matched=[r for r in csv.DictReader(f) if float(r['factor'])==364.25]
        pairs={int(r['Number']):r for r in matched}
        if len(matched)!=len(pairs):raise ValueError("Ambiguous exposure match")
    if len(pairs)!=116902: raise ValueError("Recheck the exposure matches")
    ids={pairs[int(r['Number'])]['dp_id'] for t,r in chosen}
    visits={r['dp_id']:r for p in Path('inputs').glob('[0-9]*.csv.gz') for r in read_csv(p) if r['dp_id'] in ids}
    with open('chosen.csv','x',newline='') as f:
        writer=csv.writer(f)
        writer.writerow('table band number name ra dec epoch product start mid end julian adjusted calendar'.split())
        for t,r in chosen:
            number=int(r['Number'])
            band=r['Band'].strip()
            visit=visits[pairs[number]['dp_id']]
            start=float(visit['mjd_obs'])
            duration=float(visit['exposure'])
            nominal=dict(g=180,i=240,r=360,u=250)[band]
            y=float(r['Epoch'])
            julian=51544.5+(y-2000)*365.25
            writer.writerow([t,band,number,r['SkybotName'].strip(),float(r['RAJ2000']),float(r['DEJ2000']),y,
                visit['dp_id'],start,start+duration/172800,start+duration/86400,julian,julian-364.25*nominal/172800,year_mjd(y)])

if __name__=="__main__":
    main()
