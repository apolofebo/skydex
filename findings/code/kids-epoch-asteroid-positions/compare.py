"""Read JPL astrometric coordinates and compare at all six epochs. Standard library."""
import csv,json,math,statistics,re
from pathlib import Path
from horizons import CLOCKS

def arcsec(ra,dec,ra2,dec2):
    a,d,b,e=map(math.radians,(ra,dec,ra2,dec2))
    h=math.sin((d-e)/2)**2+math.cos(d)*math.cos(e)*math.sin((a-b)/2)**2
    return 7200*math.degrees(math.asin(math.sqrt(h)))

def distances(r):
    s=json.loads((Path('jpl')/(r['number']+'.json')).read_text())['result']
    identity=re.search(r'Target body name: (.*)',s)[1]
    if '('+r['name']+')' not in identity or 'Center-site name: Cerro Paranal' not in s:
        raise ValueError(identity)
    if 'JDUT, , , R.A.___(ICRF), DEC____(ICRF),' not in s:raise ValueError('unexpected coordinates')
    lines=list(csv.reader(s.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()))
    if len(lines)!=len(CLOCKS):raise ValueError('missing ephemerides')
    result={}
    for c in CLOCKS:
        t=float(r[c])+2400000.5
        line,=(row for row in lines if abs(float(row[0])-t)<1e-8)
        result[c]=arcsec(float(r['ra']),float(r['dec']),float(line[3]),float(line[4]))
    return {**r,**{key+'_as':v for key,v in result.items()}}

def main():
    rows=[distances(r) for r in csv.DictReader(open('chosen.csv'))]
    with open('scores.csv','w',newline='') as out:
        w=csv.DictWriter(out,list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print('rows, products, unique names, UTC dates',len(rows),*[len({r[k][:n] for r in rows}) for k,n in (('product',50),('name',50),('product',16))])
    for c in CLOCKS:
        d=[r[c+'_as'] for r in rows]
        print(c,'min median max',*(round(x,4) for x in (min(d),statistics.median(d),max(d))),'within 1 5 60 arcsec',*(sum(x<=t for x in d) for t in [1,5,60]))
    for band in 'giru':
        group=[r for r in rows if r['band']==band]
        print(band,len(group),sum(r['julian_as']>60 and max(r['mid_as'],r['adjusted_as'])<=5 for r in group))
    for r in rows:
        print(r['name'],r['band'],*(round(r[k+'_as'],3) for k in CLOCKS))
if __name__=='__main__':main()
