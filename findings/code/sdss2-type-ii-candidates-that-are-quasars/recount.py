"""Recounts the main numbers from the public archives, with nothing from this folder (standard library, one or two minutes).
1. SDSS-II candidate list: VizieR II/333.
2. SDSS quasar catalogue DR16Q: VizieR VII/289. Expected: 383 of 1,628.
3. All SDSS DR18 spectra of class QSO without a serious warning: SkyServer. Expected: 350 of 1,628. If SkyServer does not answer, this step is left out."""
import csv, io, math, urllib.parse, urllib.request

VIZIER = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
SKYSERVER = "https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch"
CELL = 0.01


def get(url, **query):
    request = urllib.request.Request(url + "?" + urllib.parse.urlencode(query), headers={"User-Agent": "sdss2-recount/1.0"})
    return urllib.request.urlopen(request, timeout=60).read().decode()


def vizier(**query):
    lines = get(VIZIER, **{"-out.max": "unlimited"}, **query).split("\n")
    rows = [line.split("\t") for line in lines if line and not line.startswith("#")]
    return [[x.strip() for x in row] for row in rows[3:]]


def count(group, quasars, dx=0, dy=0):
    grid = {}
    for ra, dec in quasars:
        grid.setdefault((int(ra / CELL), math.floor(dec / CELL)), []).append((ra, dec))
    n = 0
    for ra, dec in group:
        ra, dec = (ra + dx / 3600) % 360, dec + dy / 3600
        i, j = int(ra / CELL), math.floor(dec / CELL)
        near = (p for x in (i - 1, i, i + 1) for y in (j - 1, j, j + 1) for p in grid.get((x, y), []))
        n += any(math.hypot((a - ra) * math.cos(math.radians(dec)), d - dec) * 3600 < 1 for a, d in near)
    return n


def report(name, group, quasars):
    n = count(group, quasars)
    moved = [count(group, quasars, dx, dy) for dx, dy in ((60, 0), (-60, 0), (0, 60), (0, -60))]
    print(f"{name}: {len(quasars)} quasars; {n} of {len(group)} candidates within 1 arcsecond ({100 * n / len(group):.1f} per cent); list moved by 60 arcseconds: {moved}")


rows = vizier(**{"-source": "II/333/master", "-out": "CID,RAJ2000,DEJ2000,Class"})
group = [(float(r[1]), float(r[2])) for r in rows if r[3] == "pSNII"]
print(f"SDSS-II: {len(rows)} candidates, {len(group)} of class pSNII")

quasars = []
for part in (">300", "<62"):
    rows = vizier(**{"-source": "VII/289/dr16q", "-out": "RAJ2000,DEJ2000,QSO", "RAJ2000": part, "DEJ2000": "-1.3..1.3"})
    quasars += [(float(r[0]), float(r[1])) for r in rows if r[2] == "1"]
report("DR16Q", group, quasars)

sql = "SELECT ra, dec FROM SpecObj WHERE class='QSO' AND zWarning IN (0, 16) AND dec BETWEEN -1.3 AND 1.3 AND (ra > 300 OR ra < 62)"
try:
    text = get(SKYSERVER, cmd=sql, format="csv")
    report("SDSS DR18 spectra", group, [(float(r["ra"]), float(r["dec"])) for r in csv.DictReader(io.StringIO(text[text.index("ra,dec"):]))])
except (OSError, ValueError) as error:
    print("SkyServer did not answer, step 3 left out:", error)
