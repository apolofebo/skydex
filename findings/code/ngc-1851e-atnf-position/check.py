"""Static one-arcminute search. Python 3.9+ standard library.
Reads public downloads in memory. To replay offline, pass a directory
containing the same .tar.gz and .par files under their original names.
"""
import io
import math
from pathlib import Path
import re
import sys
import tarfile
from urllib.request import urlopen

ATNF = "https://www.atnf.csiro.au/research/pulsar/psrcat/downloads/"
MODEL = ("https://raw.githubusercontent.com/ewanbarr/NGC1851E_Additional_Materials/"
         "7d0a848e4f22d5cee6a904c7fd9dce90ca197130/data/NGC1851E_T1_DDH.par")
VERSIONS = "2.4.0 2.5.1 2.6.0 2.6.1 2.6.2 2.6.3 2.6.4 2.6.5 2.7.0 2.8.0 2.8.1 2.9.0"
E = "J0514-4002E"


def read(url):
    if len(sys.argv) == 2:
        return (Path(sys.argv[1]) / url.split("/")[-1]).read_bytes()
    with urlopen(url, timeout=60) as f:
        return f.read()


def catalog(version):
    raw = read(ATNF + "psrcat_pkg.v" + version + ".tar.gz")
    with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
        db = tar.extractfile("psrcat_tar/psrcat.db").read().decode("latin1")
    if re.findall(r"^#CATALOGUE (\S+)", db, re.M) != [version]:
        raise ValueError("Unexpected release")
    rows = {}
    for block in re.split(r"^@.*$", db, flags=re.M):
        if block.strip():
            row = dict(re.findall(r"^(\w+)[ \t]+(\S+)", block, re.M))
            if row["PSRJ"] == E and version == "2.9.0":
                print("ATNF value, uncertainty in last digits, reference")
                print(*re.findall(r"^(?:RAJ|DECJ|UNITS|PEPOCH|POSEPOCH) .*$", block, re.M), sep="\n")
            rows[row["PSRJ"]] = row
    if len(rows) != len(re.findall(r"^PSRJ\s", db, re.M)):
        raise ValueError("Record count mismatch")
    return rows


def sexa(s):
    return math.copysign(sum(abs(float(t)) / 60**i
                             for i, t in enumerate(s.split(":"))), float(s.split(":")[0]))


def vector(row):
    eq = "RAJ" in row
    lon, lat = ((15 * sexa(row["RAJ"]), sexa(row["DECJ"])) if eq else
                (float(row["ELONG"]), float(row["ELAT"])))
    a, b = map(math.radians, (lon, lat))
    x, y, z = math.cos(a)*math.cos(b), math.sin(a)*math.cos(b), math.sin(b)
    if eq:
        return x, y, z
    tilt = math.radians(23.4392911)  # mean obliquity at J2000
    c, s = math.cos(tilt), math.sin(tilt)
    return x, c*y - s*z, s*y + c*z


def degrees(u, v):
    # For two unit vectors the chord ratio is tan(separation / 2).
    return math.degrees(2 * math.atan2(math.dist(u, v), math.dist(u, [-x for x in v])))


# Barr et al., arXiv:2401.09872, Table 1 (J2000, MJD 59400).
table = {"RAJ": "05:14:06.73709", "DECJ": "-40:02:48.0556"}
center = vector(table)
model = dict(re.findall(r"^(\w+)\s+(\S+)", read(MODEL).decode(), re.M))
print("Table center (deg)", 15*sexa(table["RAJ"]), sexa(table["DECJ"]))
print("Model difference (mas)", degrees(center, vector(model))*3600000)
print("Model", *(model[k] for k in ("PSR", "PEPOCH")))
for index, version in enumerate(VERSIONS.split(), 1):
    rows = catalog(version)
    e = rows[E]
    p = vector(e)
    print(index, version, len(rows), e["RAJ"], e["DECJ"], e.get("POSEPOCH"),
          "degrees", degrees(center, p), "arcsec", 3600*degrees(center, p))
    if version == "2.9.0":
        for origin in (center, p):
            d = {name: degrees(origin, vector(r)) for name, r in rows.items()}
            members = sorted(n for n in d if d[n] <= 1/60)
            ecl = [d[n] for n in d if "RAJ" not in rows[n]]
            print("  records within 60 arcsec", len(members), *members)
            print("  ecliptic records, nearest (deg)", len(ecl), min(ecl))
