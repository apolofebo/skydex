"""Minimal Gaia archive client: ADQL queries and DR4 epoch data. No login needed.

The archive is shared and often overloaded: one request at a time, cache everything.
"""
import csv, io, re, sys, zipfile, time, urllib.parse, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

TAP = "https://gea.esac.esa.int/tap-server/tap"
ROW_CAP = 50000
DATA = "https://gea.esac.esa.int/data-server/data"


def _open(url, params=None, timeout=90, tries=9):
    body = urllib.parse.urlencode(params).encode() if params else None
    for k in range(tries):
        try:
            return urllib.request.urlopen(url, body, timeout=timeout)
        except urllib.error.HTTPError as e:
            if e.code < 500 and e.code != 429:
                raise RuntimeError(f"HTTP {e.code}: {e.read().decode(errors='replace')[:800]}") from None
            err = e
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            err = e
        print(f'  retry {k + 1}: {err}', file=sys.stderr, flush=True)
        time.sleep(min(120, 5 * 2**k))
    raise RuntimeError(f"gave up on {url}: {err}")


def query(adql, out=None, poll=5, limit=7200):
    """Run an async ADQL job. Returns CSV text; caches to `out` if given.

    Anonymous limits (seen Dec 2026): ~60 s of database time and 50,000 rows.
    Filter ONE big table first, then use query_ids() to join in the rest.
    """
    if out and Path(out).exists():
        return Path(out).read_text()
    r = _open(TAP + "/async", dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv",
                                   PHASE="RUN", QUERY=adql))
    job = r.geturl()
    t0 = time.time()
    while True:
        phase = _open(job + "/phase").read().decode().strip()
        if phase == "COMPLETED":
            break
        if phase in ("ERROR", "ABORTED"):
            raise RuntimeError(re.sub(r"<[^>]+>", " ", _open(job + "/error").read().decode())[-600:])
        if time.time() - t0 > limit:
            raise TimeoutError(job)
        time.sleep(poll)
    text = _open(job + "/results/result", timeout=900).read().decode()
    if text.count("\n") - 1 >= ROW_CAP:
        raise RuntimeError(f"result hit the {ROW_CAP}-row cap, so it is TRUNCATED: tighten or split the query")
    if out:
        Path(out).write_text(text)
    return text


def query_ids(template, ids, out=None, chunk=1500):
    """Run `template` (containing {ids}) over batches of source_ids; return dict rows."""
    if out and Path(out).exists():
        return rows(Path(out).read_text())
    ids, got, head = sorted(set(map(str, ids))), [], None
    for i in range(0, len(ids), chunk):
        part = f"{out}.part{i}" if out else None  # resumable
        text = query(template.format(ids=",".join(ids[i:i + chunk])), part, poll=2)
        print(f"  {min(i + chunk, len(ids))}/{len(ids)}", file=sys.stderr, flush=True)
        lines = text.strip().split("\n")
        head = lines[0]
        got += lines[1:]
    text = "\n".join([head] + got) + "\n"
    if out:
        Path(out).write_text(text)
    return rows(text)


def rows(text):
    return list(csv.DictReader(io.StringIO(text)))


def epoch(source_id, product, cache):
    """One DataLink product for one source as dict rows, cached. [] if none exists.

    product: EPOCH_ASTROMETRY, EPOCH_PARAMETERS_RVS_SINGLE, EPOCH_PHOTOMETRY, ...
    """
    f = Path(cache) / f"{source_id}_{product}.csv"
    if not f.exists():
        url = DATA + "?" + urllib.parse.urlencode(dict(
            ID=f"Gaia DR4 {source_id}", RETRIEVAL_TYPE=product, RELEASE="Gaia DR4",
            DATA_STRUCTURE="DATAMODEL_STANDARD", FORMAT="csv", USE_ZIP_ALWAYS="true"))
        raw = _open(url).read()
        text = ""
        if raw[:2] == b"PK":
            z = zipfile.ZipFile(io.BytesIO(raw))
            names = [n for n in z.namelist() if product in n and n.endswith(".csv")]
            text = z.read(names[0]).decode() if names else ""
        elif raw.strip():
            raise RuntimeError(f"unexpected reply: {raw[:300]!r}")
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text)
    csv.field_size_limit(10**8)
    return rows(f.read_text())


def epoch_many(ids, product, cache, workers=3):
    """Fill the cache with a few gentle parallel downloads. Expect ~40 s per source.

    Multi-ID requests are no faster per source (measured Dec 2026).
    """
    def one(i):
        try:
            return i, len(epoch(i, product, cache))
        except Exception as e:
            return i, repr(e)[:200]
    ids = list(map(str, ids))
    with ThreadPoolExecutor(min(workers, 4)) as ex:
        for k, (i, n) in enumerate(ex.map(one, ids), 1):
            print(f"  {product} {k}/{len(ids)} {i}: {n}", file=sys.stderr, flush=True)


if __name__ == "__main__":
    print(query(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)[:3000])
