from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests
import pandas as pd
from astropy.io import fits
import numpy as np
import hashlib, io

root = "https://data.sdss.org/sas/dr17/apogee/spectro/redux/dr17/stars/"


def get(row):
    for tel in ["lco25m", "apo25m"] if row.DEJ2000 < -20 else ["apo25m", "lco25m"]:
        prefix = "ap" if tel == "apo25m" else "as"
        url = f"{root}{tel}/{row.Field}/{prefix}Star-dr17-{row.APOGEE}.fits"
        path = Path(row.APOGEE + ".csv")
        if path.exists():
            return
        for attempt in range(2):
            try:
                r = requests.get(url, timeout=22)
                if r.status_code == 404:
                    break
                r.raise_for_status()
                with fits.open(io.BytesIO(r.content)) as f:
                    tab = f[9].data
                    d = pd.DataFrame(
                        {
                            k: tab[k].astype(float)
                            for k in ["jd", "vhelio", "vrelerr", "snr"]
                        }
                    )
                    d["name"] = tab["filename"]
                    d["url"] = url
                    d["sha256"] = hashlib.sha256(r.content).hexdigest()
                    d["source_id"] = row.source_id
                    d.to_csv(path, index=False)
                    print(row.APOGEE, len(tab), flush=True)
                    return
            except Exception as e:
                print(row.APOGEE, str(e)[:140], flush=True)
    print("failed", row.APOGEE, flush=True)


if __name__ == "__main__":
    a = pd.read_csv("apo.csv")
    a = a.query("Nvis>=3 and loggRV<2").drop_duplicates("source_id")
    list(ThreadPoolExecutor(5).map(get, a.itertuples()))
