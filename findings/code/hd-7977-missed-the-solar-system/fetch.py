"""Download the raw Gaia DR4 files that image_model.py needs from the ESA archive (about 500 MB, about 25 minutes).

    python3 fetch.py DATA

Fills the folder DATA with the epoch images of HD 7977 and of the 131 comparison stars and with HD 7977's epoch
positions. One file has to be added by hand: gaia_dr4_empirical_lsf_bright.fits, the line-spread library of
Marquart (2026, arXiv:2612.32202), which comes with the paper's data set, doi:10.5281/zenodo.25374000.
"""
import csv
import gzip
import pathlib
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

STAR = "510911618569239040"
URL = ("https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+{id}&RETRIEVAL_TYPE={kind}&FORMAT=csv"
       "&DATA_STRUCTURE=DATAMODEL_GAIA&RELEASE=Gaia+DR4")


def get(job):
    source, kind, target = job
    if target.exists():
        return f"{target.name}: already there"
    problem = ""
    for attempt in range(5):
        try:
            data = urllib.request.urlopen(URL.format(id=source, kind=kind), timeout=200).read()
            if data.startswith(b"solution_id"):
                target.write_bytes(gzip.compress(data, 3) if target.suffix == ".gz" else data)
                return f"{target.name}: {len(data) / 1e6:.1f} MB"
            problem = data[:100]
        except OSError as error:
            problem = error
        time.sleep(5)
    return f"{target.name}: failed ({problem})"


if __name__ == "__main__":
    folder = pathlib.Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=True)
    with open(pathlib.Path(__file__).resolve().parent / "reference_stars.csv", newline="") as handle:
        stars = [STAR] + [r["source_id"] for r in csv.DictReader(handle)]
    jobs = [(STAR, "EPOCH_ASTROMETRY", folder / f"positions_{STAR}.csv")]
    jobs += [(s, "EPOCH_IMAGE", folder / f"images_{s}.csv.gz") for s in stars]
    with ThreadPoolExecutor(4) as pool:
        for line in pool.map(get, jobs):
            print(line, flush=True)
