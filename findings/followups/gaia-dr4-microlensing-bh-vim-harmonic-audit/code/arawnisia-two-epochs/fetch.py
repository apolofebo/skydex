"""Fetch public images in the current working directory. Do not replace existing files."""
import csv, hashlib, io
from pathlib import Path
import requests
from astropy.io import fits
from urllib3.util.retry import Retry
from requests.adapters import HTTPAdapter
session=requests.Session()
session.mount('https://',HTTPAdapter(max_retries=Retry(total=2,backoff_factor=4,status_forcelist=[429,502,503,504])))
with open(Path(__file__).with_name('manifest.csv')) as file:
    for row in csv.DictReader(file):
        path=Path(row['name'])
        if path.exists():
            b=path.read_bytes()
        else:
            r=session.get(row['url'],timeout=120)
            r.raise_for_status()
            b=r.content
        payload=(fits.getdata(io.BytesIO(b)).astype('<f4').tobytes()
                 if row['scope']=='pixels' else b)
        digest=hashlib.sha256(payload).hexdigest()
        reordered=(path.name=='gaia-control.csv' and
                   hashlib.sha256(b'\n'.join(sorted(b.splitlines()))).hexdigest()=='cf6025a6d7525c1d767aba78e61a01d85047b2feb4b01ed108cfe717259a6a95')
        if digest!=row['sha256'] and not reordered:
            raise ValueError(f'{path} changed ({digest}). Check query order and archive version.')
        if not path.exists():
            path.write_bytes(b)
        print(path,'verified',flush=True)
