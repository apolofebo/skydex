"""Online reduction. Supply a writable cache directory, use a scratch copy of this folder."""
import sys
import gzip
import hashlib
from pathlib import Path
import requests
from profiles import SID, root, prepare
import pandas as pd
from photometry import extract


def get(cache, key, url, params=None, marker=None):
    f = cache/key
    if not f.exists():
        r = requests.get(url, params=params, timeout=300)
        r.raise_for_status()
        if marker and marker not in r.content[:5000]:
            raise ValueError(r.content[:140])
        f.write_bytes(gzip.compress(r.content)
                      if key.endswith('.gz') else r.content)
    d = gzip.decompress(f.read_bytes()) if key.endswith(
        '.gz') else f.read_bytes()
    print(key, len(d), hashlib.sha256(d).hexdigest(), flush=True)


if __name__ == '__main__':
    cache = Path(sys.argv[1])
    cache.mkdir(parents=True, exist_ok=True)
    ra = '309.0341143338267'
    dec = '32.720900238180874'
    get(cache, f'{SID}.ztf', 'https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20' +
        ra+'%20'+dec+'%200.00042&FORMAT=csv', marker=b'oid,expid')
    get(cache, f'{SID}.ctrl', 'https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query',
        dict(catalog='neowiser_p1bs_psd', spatial='Cone', radius=145, radunits='arcsec', objstr=ra+' +32.720900', outfmt=1,
             selcols='ra,dec,w1mpro,w1sigmpro,w2mpro,w2sigmpro,mjd,w1rchi2,qi_fact,qual_frame,cc_flags'), b'neowiser')
    extract(cache)
    stars = pd.read_csv(root/'stars.csv').source_id.tolist()
    for i in stars:
        url = f'https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+{i}&RETRIEVAL_TYPE=EPOCH_IMAGE&FORMAT=csv&DATA_STRUCTURE=DATAMODEL_GAIA&RELEASE=Gaia+DR4'
        get(cache, f'{i}_EPOCH_IMAGE.csv.gz', url, marker=b'af19_samples')
    prepare(cache, stars[1:48], stars[48:])
