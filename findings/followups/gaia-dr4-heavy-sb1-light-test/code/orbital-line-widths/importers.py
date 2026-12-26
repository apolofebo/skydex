"""Optional retrieval of epoch data in a fresh working copy."""

from remoteparq import download
from pathlib import Path
from analysis import samples, pack
import os
import shutil

a = samples()
base = Path("rvs")
base.mkdir(exist_ok=True)
shutil.copy("RvsEpochParametersSingle.keys", base)
os.chdir(base)
for s in a.query("vbroad_nb_transits>=8").source_id:
    f = Path(str(s) + "_RvsEpochParametersSingle.csv")
    if not f.is_file():
        download(int(s), "RvsEpochParametersSingle")
    if not f.is_file():
        raise ValueError(f"Missing {s}")
os.chdir("..")
pack(a, base)
