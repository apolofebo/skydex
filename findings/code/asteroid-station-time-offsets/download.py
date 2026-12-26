"""Step 1: download all public inputs (about 1 GB, one to two hours at a polite rate).

Close approaches, orbits and radar come from NASA/JPL, observations and station coordinates from the
Minor Planet Center (MPC), Earth rotation from the IERS.
"""
import concurrent.futures
import gzip
import json
import shutil
import tarfile
import time
import urllib.parse
import urllib.request

import numpy as np

from common import folder

JPL = "https://ssd-api.jpl.nasa.gov/"
JPL_FILES = "https://ssd.jpl.nasa.gov/ftp/"
MPC = "https://data.minorplanetcenter.net/api/"
FIRST_DAY, LAST_DAY, MAX_DISTANCE_AU = "1995-01-01", "2026-12-24", 0.1
ORBIT_FIELDS = "pdes,full_name,neo,epoch,e,a,q,i,om,w,ma,tp,n,H,condition_code,A1,A2,A3,orbit_id"
KEEP = ("obstime stn ra dec rmsra rmsdec rmstime unctime prectime precra astcat mode mag band prog ref trkid "
        "disc remarks notes exp subfmt obsid deprecated Obstype").split()
OBJECTS_PER_FILE = 250


def fetch(url, target, params=None, timeout=300):
    if target.exists():
        return target
    if params:
        url += "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=timeout) as reply, open(f"{target}.part", "wb") as out:
        shutil.copyfileobj(reply, out)
    target.with_name(target.name + ".part").rename(target)
    return target


def ask_mpc(endpoint, question, timeout=120):
    request = urllib.request.Request(MPC + endpoint, data=json.dumps(question).encode(),
                                     headers={"Content-Type": "application/json"}, method="GET")
    with urllib.request.urlopen(request, timeout=timeout) as reply:
        return json.load(reply)


def observations_of(designation, tries=5):
    """All observations of one asteroid, with only the fields used later."""
    error = None
    for attempt in range(tries):
        try:
            reply = ask_mpc("get-obs", {"desigs": [designation], "output_format": ["ADES_DF"]})
            rows = reply[0]["ADES_DF"]
            return {"des": designation, "obs": [{k: r[k] for k in KEEP if r.get(k) not in (None, "")} for r in rows]}
        except Exception as problem:              # network trouble or an object the service cannot serve
            error = repr(problem)
            time.sleep(2 * (attempt + 1))
    return {"des": designation, "err": error}


def star_catalogue_corrections(raw):
    """Position corrections for old star catalogues (Eggl et al. 2020), stored as one array."""
    target = raw / "debias.npy"
    if target.exists():
        return
    archive = fetch(JPL_FILES + "ssd/debias/debias_hires2018.tgz", raw / "debias_hires2018.tgz")
    with tarfile.open(archive) as tar:
        member = next(m for m in tar.getmembers() if m.name.endswith("bias.dat"))
        lines = (line for line in tar.extractfile(member) if not line.startswith(b"!"))
        table = np.loadtxt(lines, dtype="f4")
    np.save(target, table.reshape(len(table), 26, 4))


def main():
    raw = folder("raw")
    fetch(JPL + "cad.api", raw / "close_approaches.json",
          {"date-min": FIRST_DAY, "date-max": LAST_DAY, "dist-max": MAX_DISTANCE_AU})
    fetch(JPL + "sbdb_query.api", raw / "orbits.json",
          {"fields": ORBIT_FIELDS, "sb-group": "neo", "full-prec": "true"})
    fetch(JPL + "sb_radar.api", raw / "radar.json", {"coords": "true"})
    fetch("https://datacenter.iers.org/data/9/finals2000A.all", raw / "finals2000A.all")
    fetch(JPL_FILES + "eph/planets/Linux/de440/linux_p1550p2650.440", raw / "linux_p1550p2650.440", timeout=3000)
    fetch(JPL_FILES + "eph/small_bodies/asteroids_de441/sb441-n16.bsp", raw / "sb441-n16.bsp", timeout=3000)
    fetch("https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp", raw / "de440s.bsp", timeout=3000)
    star_catalogue_corrections(raw)
    if not (raw / "stations.json").exists():
        (raw / "stations.json").write_text(json.dumps(ask_mpc("obscodes", {})))

    approaches = json.loads((raw / "close_approaches.json").read_text())
    names = sorted({row[0] for row in approaches["data"]})
    target = folder("observations")
    with concurrent.futures.ThreadPoolExecutor(10) as pool:
        for i in range(0, len(names), OBJECTS_PER_FILE):
            path = target / f"c{i // OBJECTS_PER_FILE:04d}.jsonl.gz"
            if path.exists():
                continue
            replies = list(pool.map(observations_of, names[i:i + OBJECTS_PER_FILE]))
            with gzip.open(f"{path}.part", "wt") as out:
                out.writelines(json.dumps(reply) + "\n" for reply in replies)
            path.with_name(path.name + ".part").rename(path)
            print(path.name, sum(len(r.get("obs", ())) for r in replies), "observations,",
                  sum("err" in r for r in replies), "objects failed", flush=True)


if __name__ == "__main__":
    main()
