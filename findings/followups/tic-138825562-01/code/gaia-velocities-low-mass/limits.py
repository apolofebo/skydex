"""Sign check on a known binary, and the mass limits. After vel.py."""
import re,requests,duckdb,numpy as np,pandas as pd,json,sys,os
if not os.path.exists('known_rv.csv'):
    from gq import q
    t=q("select source_id,ra,dec from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',54.790301,3.093655,0.001)) and phot_g_mean_mag<13",None,12);SID=int(t.split('\n')[1].split(',')[0]);print(SID)
    hp=SID>>35;b,rem=hp>>24,hp&((1<<24)-1);z={10:'A',11:'B'}.get(b,str(b))+''.join(str((rem>>(2*i))&3) for i in range(11,-1,-1))
    for n in range(8,0,-1):
        ks=re.findall(r'<Key>([^<]+\.parquet)</Key>',requests.get('https://gaia-dr4.eu-1.cdn77-storage.com/',params={'prefix':f'Gaia/gdr4/Spectroscopy/RvsEpochParametersSingle/data/region={z[:n]}/','list-type':'2'},timeout=60).text)
        if ks:break
    c=duckdb.connect();c.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=90');c.execute(f"SELECT obs_time_rv,radial_velocity,radial_velocity_error FROM read_parquet({['https://cdn.gea.esac.esa.int/'+k for k in ks]}) WHERE source_id={SID} AND radial_velocity IS NOT NULL ORDER BY obs_time_rv").fetchdf().to_csv('known_rv.csv',index=False)
O=json.load(open('vel.json'));d=pd.read_csv('known_rv.csv');P,T0=3.580669,2148.09235+2457000-2455197.5;s=-np.sin(2*np.pi*(d.obs_time_rv-T0)/P);A=np.c_[np.ones(len(d)),s];k=np.linalg.lstsq(A,d.radial_velocity,rcond=None)[0];O['known_binary_K']=float(k[1]);print('known binary TYC 67-354-1: K',k[1],'n',len(d))
def mass(K,M=.80,P=2.8513392):   # orbit seen edge-on
    m=.01
    for _ in range(100):m=K*(P*(M+m)**2)**(1/3)/212.9
    return m
c=pd.read_csv('control_K.csv',index_col=0).K_plain;Kt=O['target']['K'];n=len(c)
for K in(5,8,10,13,16,19):
    f=float((c<=Kt-K).mean());O[f'share_of_controls_if_K_{K}']=f;print('true K',K,'mass',round(mass(K),3),'Msun',round(mass(K)*1047.6),'MJ; share of controls this low',round(f,4))
O['mass_at_up95'],O['mass_at_up99']=mass(O['target']['up95']),mass(O['target']['up99'])
for m in(.08,.09,.1,.11,.12):print(m,212.9*m/(.8+m)**(2/3)/2.8513392**(1/3))
json.dump(O,open('vel.json','w'),indent=1)
