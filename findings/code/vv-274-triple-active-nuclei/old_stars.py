"""Could old stars light the weak nucleus of J1730+1710? Compares its oxygen line with DESI DR1 galaxies of
the same redshift, mass and hydrogen strength (public table desi_dr1.agngal at NOIRLab's Data Lab, one query)."""
import io
import urllib.parse
import urllib.request

import numpy as np
import pandas as pd

URL = "https://datalab.noirlab.edu/query/query?"
COLS = "targetid,halpha_ew,hbeta_flux,hbeta_flux_ivar,hbeta_ew,oiii_5007_flux"
SAMPLE = ("zcat_primary='t' and random_id between 0 and 12 and z between 0.18 and 0.30 and halpha_ew between 1.5 and 4 "
          "and hbeta_ew>0 and hbeta_flux>0 and logmstar between 10.3 and 11.0")


def query(where):
    q = urllib.parse.urlencode(dict(sql=f"select {COLS} from desi_dr1.agngal where {where}", ofmt="csv", async_="False"))
    r = urllib.request.Request(URL + q.replace("async_", "async"), headers={"X-DL-AuthToken": "anonymous.0.0.anon_access"})
    d = pd.read_csv(io.BytesIO(urllib.request.urlopen(r, timeout=120).read()))
    d["starlight"] = d.hbeta_flux / d.hbeta_ew
    d["ew_oxygen"] = d.oiii_5007_flux / d.starlight
    return d


nucleus = query("targetid=39628199935612770").iloc[0]
d = query(SAMPLE)
d = d[(d.hbeta_flux * np.sqrt(d.hbeta_flux_ivar) > 1) & (d.starlight > 0.5)]
print(f"J1730+1710 west: hydrogen {nucleus.halpha_ew:.1f} A, oxygen {nucleus.ew_oxygen:.1f} A (DESI's own fit)")
print(f"{len(d)} similar galaxies: median oxygen {d.ew_oxygen.median():.1f} A, "
      f"{100 * (d.ew_oxygen >= nucleus.ew_oxygen).mean():.1f}% as strong as the nucleus")
