"""Gaia DR4 two-line (double) visit velocities for a source, from the public parquet files."""
import re,requests,duckdb,sys
from getall import quad
B='https://gaia-dr4.eu-1.cdn77-storage.com/'
def fetch(S,tab='RvsEpochParametersDouble'):
    z=quad(S)
    for n in range(8,0,-1):
        k=re.findall(r'<Key>([^<]+\.parquet)</Key>',requests.get(B,params={'prefix':f'Gaia/gdr4/Spectroscopy/{tab}/data/region={z[:n]}/','list-type':'2'},timeout=60).text)
        if k:break
    c=duckdb.connect();c.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=120; SET http_retries=5');F=['https://cdn.gea.esac.esa.int/'+x for x in k];return c.execute(f"SELECT * FROM read_parquet({F}) WHERE source_id={S}").fetchdf()
if __name__=='__main__':
    import pandas as pd;pd.set_option('display.width',250)
    for S in sys.argv[1:]:
        d=fetch(S);print(S,len(d),list(d.columns));d.to_csv('sb2_'+S+'.csv',index=False);print(d.drop(columns=[c for c in d.columns if c in('solution_id','source_id')]).to_string()[:14000])
