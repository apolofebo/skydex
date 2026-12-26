"""Gaia DR4 visit velocities (public parquet files), Gaia DR3 neighbours, and TESS full-frame photometry of TIC 22213761 with tesspix.py. python3 get.py"""
import re,os,requests,numpy as np,duckdb,warnings;warnings.filterwarnings('ignore')
from astropy.table import Table
import tesspix as tp
SID=6131166214195933696;ra,de=183.426297,-47.460401;tic='22213761'
if not os.path.exists('rv.csv'):
    hp=SID>>35;b,rem=hp>>24,hp&((1<<24)-1);q={10:'A',11:'B'}.get(b,str(b))+''.join(str((rem>>(2*i))&3) for i in range(11,-1,-1))
    for n in range(8,0,-1):
        ks=re.findall(r'<Key>([^<]+\.parquet)</Key>',requests.get('https://gaia-dr4.eu-1.cdn77-storage.com/',params={'prefix':f'Gaia/gdr4/Spectroscopy/RvsEpochParametersSingle/data/region={q[:n]}/','list-type':'2'},timeout=60).text)
        if ks:break
    c=duckdb.connect();c.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=90')
    d=c.execute(f"SELECT obs_time_rv,radial_velocity,radial_velocity_error,rv_validity_flag FROM read_parquet({['https://cdn.gea.esac.esa.int/'+k for k in ks]}) WHERE source_id={SID} ORDER BY obs_time_rv").fetchall()
    open('rv.csv','w').write('time_bjd_minus_2455197.5,rv,err,valid\n'+'\n'.join(','.join(map(str,r)) for r in d)+'\n');print(len(d),d[:2])
o=tp.CACHE+f'gaia_{tic}.csv'
if not os.path.exists(o):
    t=requests.get(f'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/355/gaiadr3&-c={ra}{de:+}&-c.rs=180&-out.max=5000&-out=Source,RA_ICRS,DE_ICRS,pmRA,pmDE,Gmag,BP-RP,Plx',timeout=120).text
    L=[l.split('\t') for l in t.splitlines() if l and l[0]!='#'];h=L[0];K=[r for r in L[3:] if len(r)==len(h)];f=lambda k:[float(r[h.index(k)]) if r[h.index(k)].strip() else np.nan for r in K]
    T=Table([[r[0] for r in K],f('RA_ICRS'),f('DE_ICRS'),f('pmRA'),f('pmDE'),f('Plx'),f('Gmag'),f('BP-RP')],names=('source_id','ra','dec','pmra','pmdec','parallax','g','bp_rp'));T=T[np.isfinite(T['g'])&(T['g']<19.5)];T.write(o)
G=tp.gaia(tic,ra,de);s=np.hypot((G['ra']-ra)*np.cos(np.radians(de)),G['dec']-de)*3600;print([(round(float(s[j]),1),round(float(G['g'][j]),1)) for j in np.argsort(s)[:12]])
for sec in(10,37,64,99,100,101):
    t,F,bg,inf=tp.extract(tic,sec,ra,de);np.savez(f's{sec}.npz',t=t,bg=bg,**{k.replace('.','_'):v for k,v in F.items()});print(sec,len(t),round(np.median(np.diff(t))*1440,2),{k:round(float(v),2) for k,v in inf.items()},{k:round(1e6*float(np.nanmedian(abs(np.diff(v)))),0) for k,v in F.items()},flush=True)
