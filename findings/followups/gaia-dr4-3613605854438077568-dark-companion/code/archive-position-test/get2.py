"""get2.py ID RA DEC G [ztf] : Gaia + PS1 within 4-8 arcmin; ZTF star by star for the target and up to 24 control stars."""
import sys,os,time,urllib.request,urllib.parse,csv,io,numpy as np; sys.path.insert(0,'arch'); import pos
from concurrent.futures import ThreadPoolExecutor
i,ra,de,G=sys.argv[1],*map(float,sys.argv[2:5])
def grab(u,to=240,n=3):
    for k in range(n):
        try: return urllib.request.urlopen(u,timeout=to).read().decode()
        except Exception as e: err=e; time.sleep(5)
    print('ERR',u[:70],repr(err)[:80],flush=True); return None
f=f'arch/{i}_gaia.tsv'
if not os.path.exists(f):
    for rm in(4.2,8):
        t=grab('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':'I/355/gaiadr3','-c':f'{ra} {de:+f}','-c.rm':rm,'-out':'Source,RAJ2000,DEJ2000,RA_ICRS,DE_ICRS,pmRA,pmDE,Plx,Gmag,BP-RP,RUWE','-out.max':20000,'Gmag':'<19.5'}))
        if t: open(f,'w').write(t)
        if t and t.count('\n')>140: break
g=pos.tsv(f); r=max(np.hypot((pos.n(x['RA_ICRS'])-ra)*np.cos(np.radians(de)),pos.n(x['DE_ICRS'])-de) for x in g); f=f'arch/{i}_ps1.csv'
if not os.path.exists(f):
    t=grab('https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?'+urllib.parse.urlencode(dict(ra=ra,dec=de,radius=min(r,.14),pagesize=300000,columns='[objID,imageID,filterID,obsTime,ra,dec,raErr,decErr,psfFlux,psfQfPerfect,infoFlag]')))
    if t: open(f,'w').write(t)
if 'ztf' in sys.argv and not os.path.exists(f'arch/{i}_ztf_r.csv'):
    P=[]
    for x in g:
        a,b=pos.n(x['RA_ICRS']),pos.n(x['DE_ICRS']); s=np.hypot((a-ra)*np.cos(np.radians(de)),b-de); m=pos.n(x['Gmag'])
        if s<.0003: P.append((-1,a,b))
        elif G-2.5<m<G+.8 and m>13 and pos.n(x['RUWE'])<1.2: P.append((s,a,b))
    P=sorted(P)[:25]; 
    def one(p): return grab(f'https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+{p[1]}+{p[2]}+0.0004&FORMAT=csv&BAD_CATFLAGS_MASK=32768',120,2)
    with ThreadPoolExecutor(3) as ex: T=list(ex.map(one,P))
    R={}; [R.setdefault(y['filtercode'][1],[]).append(y) for t in T if t for y in csv.DictReader(io.StringIO(t))]
    for b in 'rg':
        if R.get(b):
            with open(f'arch/{i}_ztf_{b}.csv','w') as h: w=csv.DictWriter(h,R[b][0].keys()); w.writeheader(); w.writerows(R[b])
    print(i,'ztf stars ok',sum(bool(t) for t in T),'of',len(P),{b:len(v) for b,v in R.items()},flush=True)
print(i,'done',flush=True)
