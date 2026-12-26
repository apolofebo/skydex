"""Secondary detector check using individual extracted rows from the earlier sky audit."""
from pathlib import Path
import sys
import hashlib
from io import BytesIO
import requests
import pandas as pd
import numpy as np
from filters import ROOT,grid_for,filters,save

BASE='https://raw.githubusercontent.com/macrogrants/skydex/main/findings/followups/makemake-methane-recurrence/code/makemake-sky-test/'
HASHES={
    'bright':'e074a284cbd9b51a1011ac2a5eb0b9c8b735d9a4f3ff8a0fc8c30b6f93732b68',
    'inclusive':'2c4ba14b9853661cd3df182c3ab8f3bea804e7f4cb9dc95f4525c450e5314f2a',
    'second':'d7312d7b5f4a2e5d833f23abbf1fa996bdc72135d0af54e77b72659bfbeb33f6',
    'third':'2ca1891d1558b0b7f232299b3a795f1bfaf7e1013651ee469922a393fccc0954'}

def main():
    spec=pd.read_csv(ROOT/'spectra.csv')
    w=grid_for(spec[spec.target=='M0'].w.to_numpy())
    w=w[(w>3.26)&(w<3.36)]
    h=filters(w)
    rows=[]
    for n,digest in HASHES.items():
        file=n+'.csv'
        if len(sys.argv)>1:
            raw=(Path(sys.argv[1])/file).read_bytes()
        else:
            r=requests.get(BASE+file,timeout=120)
            r.raise_for_status()
            raw=r.content
        assert hashlib.sha256(raw).hexdigest()==digest
        table=pd.read_csv(BytesIO(raw))
        for (v,d),g in table.groupby(['visit','dith']):
            u=(g.um.values[None,:]-w[:,None])/.001
            weight=np.exp(-.5*(u**2))
            values=weight@g.signal.to_numpy()/weight.sum(axis=1)/g.cont.iloc[0]
            arr=h@values
            rows.append(dict(row=n,visit=v,dither=d,
                separation_nm=np.max(np.min(abs(u),axis=1)),
                **{f'b{i}':val for i,val in enumerate(arr)}))
    save(rows,'rates')
if __name__=='__main__':
    main()
