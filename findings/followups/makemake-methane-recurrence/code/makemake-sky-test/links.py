"""Verify the saved identities of all 19 NIRSpec stage 2 associations."""
from download import URL, CACHE, ROOT
from pathlib import Path
import requests, pandas as pd, json, sys
def verify(folder):
    df=pd.read_csv(ROOT/'input.csv').fillna('')
    for r in df.itertuples():
        p=folder/r.asn
        if not p.exists():
            j=requests.get(URL+r.asn,timeout=90)
            j.raise_for_status()
            p.write_bytes(j.content)
        assoc=json.loads(p.read_bytes())
        assert assoc['program']=='09453' and assoc['code_version']==r.cal
        members=assoc['products'][0]['members']
        actual=[(m['exptype'],m['expname']) for m in members]
        expected=[('science',r.file.replace('_s3d','_rate'))]
        if r.background:
            expected.append(('background',r.background))
            assert df[df.key==r.sky].file.item()==r.background.replace('_rate','_s3d')
        assert sorted(expected)==sorted(actual)
    print('Verified',len(df),'associations')
if __name__=='__main__':verify(Path(sys.argv[1]) if len(sys.argv)>1 else CACHE)
