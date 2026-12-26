"""Compare VizieR J/A+A/610/A21 Epoch with ESO OmegaCAM shutter midpoints.

Python 3.10+, standard library. Example usage:
    python kids_epoch.py --download data --pairs matches.csv
    python kids_epoch.py --vizier data --eso data

Tests full public samples only. A match means compatible timing, band and
pointing. It does not establish detector coverage, object identity or cause.
"""
import argparse
import bisect
import csv
import gzip
import hashlib
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

TABLES = {"large": 91454, "small": 25448}
BLOCKS = range(55500, 58000, 250)
SECONDS_PER_DAY = 86400
WINDOW = 17.0
RADIUS = 0.72


def urls():
    for table in TABLES:
        query = {"-source": "J/A+A/610/A21/" + table, "-out.max": "unlimited",
                 "-out": "Number,Source,RAJ2000,DEJ2000,Epoch,Band,mag,pmRA,pmDE,e_pm,SkybotName"}
        yield table + ".gz", "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?" + urlencode(query)
    for start in BLOCKS:
        sql = ("select top 50000 dp_id,mjd_obs,exposure,ra,dec,ra_pnt,dec_pnt,filter_path,prog_id,dp_type "
               "from dbo.raw where instrument='OMEGACAM' and dp_cat='SCIENCE' "
               f"and mjd_obs>={start} and mjd_obs<{start+250}")
        query = dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", MAXREC=50000, QUERY=sql)
        yield f"{start}.csv.gz", "https://archive.eso.org/tap_obs/sync?" + urlencode(query)


def download(folder):
    folder.mkdir(parents=True, exist_ok=False)
    with (folder / "sources.tsv").open("x") as log:
        print("file", "uncompressed_sha256", "url", sep="\t", file=log)
        for name, url in urls():
            print("Downloading", name, file=sys.stderr)
            with urlopen(url, timeout=120) as response:
                data = response.read()
            with (folder / name).open("xb") as out:
                out.write(gzip.compress(data, mtime=0))
            print(name, hashlib.sha256(data).hexdigest(), url, sep="\t", file=log, flush=True)


def catalog(folder):
    by_band = defaultdict(list)
    ids = set()
    for table, expected in TABLES.items():
        before = len(ids)
        with gzip.open(folder / (table + ".gz"), "rt", newline="") as src:
            rows = csv.DictReader((x for x in src if x.strip() and not x.startswith("#")), delimiter="\t")
            if next(rows)["Epoch"].strip() != "yr" or not next(rows)["Epoch"].startswith("---"):
                raise ValueError(f"Unexpected VizieR header for {table}")
            for r in rows:
                number, band = int(r["Number"]), r["Band"].strip()
                year, ra, dec = map(float, (r["Epoch"], r["RAJ2000"], r["DEJ2000"]))
                if (number in ids or band not in ("u", "g", "r", "i") or not math.isfinite(year)
                        or not (0 <= ra <= 360 and -90 <= dec <= 90)):
                    raise ValueError(f"Unexpected or duplicate measurement {number}")
                ids.add(number)
                # Seconds since J2000 on a linear Julian-year convention.
                t = (year - 2000) * 365.25 * SECONDS_PER_DAY
                by_band[band].append((t, number, ra, dec))
        if len(ids) - before != expected:
            raise ValueError(f"Check for a changed or incomplete VizieR table {table}")
    return {band: sorted(rows) for band, rows in by_band.items()}


def exposures(folder):
    seen, counts = set(), Counter()
    for start in BLOCKS:
        with gzip.open(folder / f"{start}.csv.gz", "rt", newline="") as src:
            n = 0
            for r in csv.DictReader(src):
                n += 1
                key, mjd = r["dp_id"], float(r["mjd_obs"])
                if not key or key in seen or not start <= mjd < start+250:
                    raise ValueError(f"Missing, duplicate or out-of-window ESO ID {key}")
                seen.add(key)
                if not all(r[k].strip() for k in ("ra", "dec", "filter_path", "exposure")):
                    counts["incomplete"] += 1
                    continue
                ra, dec, duration = map(float, (r["ra"], r["dec"], r["exposure"]))
                if not (0 <= ra <= 360 and -90 <= dec <= 90 and 0 < duration < math.inf):
                    counts["invalid"] += 1
                    continue
                band = r["filter_path"].strip()[0]
                if band not in "ugri":
                    counts["other_band"] += 1
                    continue
                counts["used"] += 1
                yield key, (mjd - 51544.5)*SECONDS_PER_DAY, duration, band, ra, dec
            if not 0 < n < 50000:
                raise ValueError(f"Empty or possibly truncated ESO response for MJD {start}")
    print("ESO records", len(seen), dict(sorted(counts.items())))


def separation(ra, dec, a, d):
    # Great-circle distance in degrees using the spherical cosine rule.
    x, y = math.radians(dec), math.radians(d)
    dot = math.sin(x)*math.sin(y) + math.cos(x)*math.cos(y)*math.cos(math.radians(ra-a))
    return math.degrees(math.acos(max(-1, min(1, dot))))


def compare(bands, visits, factors, writer):
    hits = {k: Counter() for k in factors}
    by_band, residual, radius = Counter(), Counter(), Counter()
    visits_by_factor, visits_by_band = defaultdict(set), defaultdict(set)
    if writer:
        writer.writerow(["factor", "Number", "dp_id", "Band", "exposure_s", "err_s", "sep_deg"])
    for key, start, seconds, band, ra, dec in visits:
        rows = bands[band]
        for k in factors:
            # Compare the published value to midpoint + k half-exposures.
            expected = start + (1 + k) * seconds / 2
            left = bisect.bisect_left(rows, (expected - WINDOW,))
            right = bisect.bisect_right(rows, (expected + WINDOW, math.inf))
            for t, number, a, d in rows[left:right]:
                sep = separation(ra, dec, a, d)
                if sep <= RADIUS:
                    hits[k][number] += 1
                    visits_by_factor[k].add(key)
                    visits_by_band[k, band].add(key)
                    by_band[k, band] += 1
                    residual[k] = max(residual[k], abs(t - expected))
                    radius[k] = max(radius[k], sep)
                    if writer:
                        writer.writerow([k, number, key, band, seconds, f"{t-expected:.6f}", f"{sep:.8f}"])
    total = sum(map(len, bands.values()))
    print(f"VizieR records {total}, window ±{WINDOW:g} s, radius {RADIUS:g} deg")
    for k, counts in hits.items():
        print(f"factor {k:g}  pairs {sum(counts.values())}  matched {len(counts)}  "
              f"missing {total-len(counts)}  ambiguous {sum(n>1 for n in counts.values())}  "
              f"exposures {len(visits_by_factor[k])}")
        if counts:
            print(f"  largest |time residual| {residual[k]:.6f} s, separation {radius[k]:.8f} deg")
            for b in sorted(bands):
                print(f"  {b}  pairs {by_band[k,b]}  exposures {len(visits_by_band[k,b])}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--download", type=Path, help="create a new cache and download public data")
    parser.add_argument("--vizier", type=Path, help="directory with large.gz and small.gz")
    parser.add_argument("--eso", type=Path, help="directory with ten MJD.csv.gz files")
    parser.add_argument("--pairs", type=Path, help="write every match to a new CSV")
    args = parser.parse_args()
    if args.download:
        if args.vizier or args.eso:
            parser.error("Choose either --download or both existing cache directories")
        download(args.download)
        args.vizier = args.eso = args.download
    if not (args.vizier and args.eso):
        parser.error("Supply --download DIR or both --vizier DIR and --eso DIR")
    tests = (0, 363.25, 365, 365.25, 364.25)
    bands, visits = catalog(args.vizier), exposures(args.eso)
    if args.pairs:
        with args.pairs.open("x", newline="") as out:
            compare(bands, visits, tests, csv.writer(out))
    else:
        compare(bands, visits, tests, None)


if __name__ == "__main__":
    main()
