"""Gaia DR4 visit velocities (public parquet files), Gaia DR3 neighbours, and TESS full-frame photometry of TIC 138825562 with tesspix.py. python3 get.py"""
import re,os,requests,numpy as np,duckdb,warnings;warnings.filterwarnings('ignore')
from astropy.table import Table
import tesspix as tp
SID=3183366370374636800;ra,de=74.380110,-9.212073;tic="138825562"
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
    from gq import q
    q(f"select source_id,ra,dec,pmra,pmdec,parallax,phot_g_mean_mag as gmag,bp_rp from gaiadr3.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{ra},{de},0.05)) and phot_g_mean_mag<19.5",o)
    T=Table.read(o);T.rename_column('gmag','g');T.write(o,overwrite=True)
G=tp.gaia(tic,ra,de);s=np.hypot((G['ra']-ra)*np.cos(np.radians(de)),G['dec']-de)*3600;print([(round(float(s[j]),1),round(float(G['g'][j]),1)) for j in np.argsort(s)[:12]])
for sec in(5,32,98,109,110):
    t,F,bg,inf=tp.extract(tic,sec,ra,de);np.savez(f's{sec}.npz',t=t,bg=bg,**{k.replace('.','_'):v for k,v in F.items()});print(sec,len(t),round(np.median(np.diff(t))*1440,2),{k:round(float(v),2) for k,v in inf.items()},{k:round(1e6*float(np.nanmedian(abs(np.diff(v)))),0) for k,v in F.items()},flush=True)
