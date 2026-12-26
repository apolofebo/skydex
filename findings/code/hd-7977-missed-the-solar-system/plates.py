#!/usr/bin/env python3
"""Where was HD 7977 on Harvard photographic plates, compared with the Gaia DR3 straight line?

Usage:  python plates.py DATA_FOLDER        (needs numpy and scipy; runs in seconds once it has the data)

DASCH DR7 gives the raw x, y of every star on each scanned plate, Gaia DR3 predicts where each star
was on that date.  Every plate gets its own solution, and every star is compared with a solution made
from the other stars only.  Ordinary stars like HD 7977 go through the same steps; their scatter is the
error.  Missing data are downloaded first (45 Gaia queries, about 575 light curves).  The results are
printed, and written to plate_offsets.csv and plate_epochs.csv in the current folder.
"""
import csv, json, os, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from scipy.spatial import cKDTree

GAIA_URL = "https://gea.esac.esa.int/tap-server/tap/sync"
DASCH_URL = "https://api.starglass.cfa.harvard.edu/public/dasch/dr7/"
HD7977 = 510911618569239040                 # Gaia DR3 source id
RA0, DEC0 = 20.131651824, 61.882521545      # its Gaia DR3 position (deg), the centre of the field
GAIA_COLUMNS = "ra dec parallax pmra pmdec ruwe phot_g_mean_mag phot_bp_mean_mag bp_rp".split()
PLATE_COLUMNS = ("date_jd plate_number mosaic_number solution_number exposure_number "
                 "x_image y_image iso_area_0 plate_center_dist_deg").split()
SERIES = ["i", "ir", "mc", "md", "ma", "mf", "a", "c"]   # plate series with a fine enough scale
TELESCOPES = ["i", "ir", "mc", "md", "other"]            # the last four have few plates: one group
FIELD_RADIUS = 2.2                          # deg, reference stars are taken within this distance
MAX_IMAGE_RADIUS = 26.0                     # arcsec; larger images can touch a star 49 arcsec away
MAX_PULL = 100.0                            # mas, for comparison stars; see neighbour_pull
MAS = 180 / np.pi * 3.6e6                   # mas in one radian


def fetch(url, body, headers={}):
    """POST with retries, because both services sometimes answer that they are busy."""
    request = urllib.request.Request(url, body, {"User-Agent": "plates.py", **headers})
    for attempt in range(12):
        try:
            with urllib.request.urlopen(request, timeout=180) as reply:
                return reply.read().decode()
        except OSError:
            if attempt == 11:
                raise
            time.sleep(2 + attempt)


def download_gaia(folder):
    """All stars with G < 16 around HD 7977, in small circles because one large query times out."""
    grid = np.arange(-3, 4) * 0.7
    circles = [(x, y) for x in grid for y in grid if np.hypot(x, y) < FIELD_RADIUS + 0.5]
    for n, (x, y) in enumerate(circles):
        path = f"{folder}/gaia_{n:02d}.csv"
        if not os.path.exists(path):
            query = (f"SELECT source_id, {', '.join(GAIA_COLUMNS)} FROM gaiadr3.gaia_source WHERE phot_g_mean_mag < 16 "
                     f"AND DISTANCE({RA0 + x / np.cos(np.radians(DEC0 + y)):.5f}, {DEC0 + y:.5f}, ra, dec) < 0.5")
            form = {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": query}
            text = fetch(GAIA_URL, urllib.parse.urlencode(form).encode())
            if not text.startswith("source_id"):
                raise RuntimeError("unexpected answer from the Gaia archive: " + text[:200])
            with open(path, "w") as f:
                f.write(text)


def download_light_curve(path, ra, dec):
    """Save all DASCH detections of the star at this position (epoch 2000)."""
    def ask(endpoint, **query):
        reply = fetch(DASCH_URL + endpoint, json.dumps({"refcat": "atlas", **query}).encode(),
                      {"Content-Type": "application/json", "Accept": "application/json"})
        return list(csv.DictReader(json.loads(reply)))
    found = [(np.hypot(float(s["dra_asec"]), float(s["ddec_asec"])), int(s["gsc_bin_index"]), int(s["ref_number"]))
             for s in ask("querycat", ra_deg=ra, dec_deg=dec, radius_arcsec=10) if float(s["stdmag"]) < 14.5]
    # take the nearest entry; a star that DASCH does not know gets an empty file
    rows = ask("lightcurve", gsc_bin_index=min(found)[1], ref_number=min(found)[2]) if found else []
    rows = [r for r in rows if r["x_image"]]                         # the others are non-detections
    table = np.array([[float(r[c] or "nan") for c in PLATE_COLUMNS] for r in rows])
    np.savez_compressed(path + ".part.npz", series=np.array([r["series"] for r in rows], dtype="U4"),
                        table=table.reshape(-1, len(PLATE_COLUMNS)))
    os.replace(path + ".part.npz", path)                             # so an interrupted run leaves no broken file


def neighbour_pull(sky, blue, stars):
    """Shift (mas) of each star if all its neighbours within 30 arcsec melted into its image."""
    pull = np.zeros(len(stars))
    for n, (s, near) in enumerate(zip(stars, cKDTree(sky).query_ball_point(sky[stars], 30 / 3600))):
        ratio = 10 ** (-0.4 * (blue[near] - blue[s]))
        pull[n] = 3.6e6 * np.hypot(*((ratio / (1 + ratio)) @ (sky[near] - sky[s])))
    return pull


def read_gaia(folder):
    """HD 7977 as star number 0, then the reference stars, and which of them are very like HD 7977."""
    kind = [("source_id", int)] + [(c, float) for c in GAIA_COLUMNS]
    gaia = np.concatenate([np.genfromtxt(f"{folder}/{name}", delimiter=",", skip_header=1, dtype=kind)
                           for name in os.listdir(folder) if name.startswith("gaia_")])
    gaia = gaia[np.unique(gaia["source_id"], return_index=True)[1]]          # the circles overlap
    sky = np.column_stack([(gaia["ra"] - RA0) * np.cos(np.radians(DEC0)), gaia["dec"] - DEC0])
    distance = np.hypot(*sky.T)
    blue = np.where(np.isfinite(gaia["bp_rp"]), gaia["phot_bp_mean_mag"], gaia["phot_g_mean_mag"] + 0.6)
    bright = np.flatnonzero((gaia["phot_g_mean_mag"] < 11.2) & (distance < FIELD_RADIUS) & (gaia["ruwe"] < 1.4)
                            & np.isfinite(gaia["bp_rp"]) & (gaia["source_id"] != HD7977))
    pull = neighbour_pull(sky, blue, bright)
    keep = pull < 3 * MAX_PULL                               # reference stars may be a little worse
    stars = np.concatenate([np.flatnonzero(gaia["source_id"] == HD7977), bright[keep]])
    gaia, distance = gaia[stars], distance[stars]
    alike = ((np.append(0, pull[keep]) < MAX_PULL) & (gaia["ruwe"] < 1.2) & (distance < 1.8)
             & (np.abs(gaia["phot_bp_mean_mag"] - 9.25) < 0.95) & (np.abs(gaia["bp_rp"] - 0.85) < 0.55))
    return gaia, np.flatnonzero(alike[1:]) + 1


def predict(gaia, jd):
    """Gaia positions at date jd, in degrees east and north on the plane touching the sky at HD 7977."""
    ra, dec, parallax = np.radians(gaia["ra"]), np.radians(gaia["dec"]), gaia["parallax"]
    years, days = (jd - 2457389.0) / 365.25, jd - 2451545.0          # since 2016.0 and 2000.0
    anomaly = np.radians(357.528 + 0.9856003 * days)                 # the Sun, for the parallax
    longitude = np.radians(280.460 + 0.9856474 * days + 1.915 * np.sin(anomaly))
    sun = np.array([1, 0.9175, 0.3978]) * [np.cos(longitude), np.sin(longitude), np.sin(longitude)]
    east = gaia["pmra"] * years + parallax * (sun[1] * np.cos(ra) - sun[0] * np.sin(ra))
    north = gaia["pmdec"] * years + parallax * (
        sun[2] * np.cos(dec) - np.sin(dec) * (sun[0] * np.cos(ra) + sun[1] * np.sin(ra)))
    turn, dec, dec0 = ra + east / MAS / np.cos(dec) - np.radians(RA0), dec + north / MAS, np.radians(DEC0)
    depth = np.sin(dec0) * np.sin(dec) + np.cos(dec0) * np.cos(dec) * np.cos(turn)
    x, y = np.cos(dec) * np.sin(turn), np.cos(dec0) * np.sin(dec) - np.sin(dec0) * np.cos(dec) * np.cos(turn)
    return np.degrees(np.column_stack([x / depth, y / depth]))


def read_plates(folder, gaia):
    """The raw positions of all stars on every plate (before 1955) that shows HD 7977."""
    series, table, star = [], [], []
    for s, name in enumerate(gaia["source_id"]):
        with np.load(f"{folder}/lightcurves/{name}.npz") as f:
            keep = np.isin(f["series"], SERIES) & (f["table"][:, 0] < 2435108.5)
            series.extend(SERIES.index(t) for t in f["series"][keep])
            table.append(f["table"][keep])
            star.append(np.full(keep.sum(), s))
    table, star = np.concatenate(table), np.concatenate(star)
    _, exposure = np.unique(np.column_stack([series, table[:, 1:5]]), axis=0, return_inverse=True)
    exposures = np.split(np.argsort(exposure, kind="stable"), np.cumsum(np.bincount(exposure))[:-1])
    plates = {}
    for rows in sorted(exposures, key=len):  # of several scans of a plate the one with most stars stays
        rows = rows[np.unique(star[rows], return_index=True)[1]]     # a star listed twice counts once
        s, code, (jd, number) = star[rows], series[rows[0]], table[rows[0], :2]
        if s[0] == 0 and len(s) > 100:
            plates[code, number] = dict(
                telescope=min(code, 4), year=2000 + (jd - 2451545.0) / 365.25, centre=table[rows[0], 8], star=s,
                pixel=table[rows, 5:7], area=table[rows, 7], sky=predict(gaia[s], jd),
                mag=gaia["phot_bp_mean_mag"][s] - 9.5, colour=np.clip(gaia["bp_rp"][s], -0.2, 2.5) - 0.8)
    # plates of one telescope, cut in three by distance from the plate centre, will share a weight
    for t in range(len(TELESCOPES)):
        mine = sorted((p for p in plates.values() if p["telescope"] == t), key=lambda p: p["centre"])
        for rank, p in enumerate(mine):
            p["group"] = 3 * t + (3 * rank // len(mine) if t < 4 else 0)
    return list(plates.values())


def solve_plate(plate):
    """Measured minus predicted position (mas east, north) of every star, from the other stars only."""
    sky, pixel, mag, colour = plate["sky"], plate["pixel"], plate["mag"], plate["colour"]
    linear = np.insert(sky, 0, 1, axis=1)
    if "fake" in plate:                                  # test: move stars by a known angle in raw pixels
        pixel = pixel + plate["fake"] / 3.6e6 @ np.linalg.lstsq(linear, pixel)[0][1:]
    fit = np.linalg.lstsq(linear, pixel)[0]              # serves only to turn pixels into mas
    offset = (pixel - linear @ fit) @ np.linalg.inv(fit[1:]) * 3.6e6
    x, y = (sky / FIELD_RADIUS).T
    # the plate is described by a polynomial of order 5 in position and by terms in magnitude and colour
    H = np.column_stack([x**i * y**j for i in range(6) for j in range(6 - i)]
                        + [mag, mag**2, mag * x, mag * y, colour, colour * x, colour * y])
    trust = reference = (plate["star"] != 0) * 1.0       # HD 7977 never helps to define a solution
    scatter, edges = np.full(len(mag), np.median(np.abs(offset))), np.quantile(mag, np.linspace(0, 1, 8))
    for limit in (12, 10, 8, 6, 4, 4, 4):                # reject outliers step by step
        weight = trust / scatter**2
        covariance = np.linalg.inv(H.T @ (H * weight[:, None]))
        variance = np.sum(H @ covariance * H, 1)         # of the fitted position of each star
        residual = offset - H @ (covariance @ (H.T @ (offset * weight[:, None])))
        # a known identity: this turns it into the residual from the fit without the star itself
        residual /= (1 - weight * variance)[:, None]
        error = np.sqrt(scatter**2 + variance / (1 - weight * variance))
        good = np.abs(residual).mean(1) < 4 * scatter
        # the typical scatter depends on magnitude
        level = [1.4826 * np.median(np.abs(residual[good & (mag >= a) & (mag <= b)])) for a, b in zip(edges, edges[1:])]
        scatter = np.interp(mag, (edges[1:] + edges[:-1]) / 2, level)
        size = np.hypot(*residual.T) / scatter / np.sqrt(2)
        trust = reference * np.clip(1 - (size / limit) ** 2, 0, 1) ** 2
    radius = np.sqrt(plate["area"] / np.pi / abs(np.linalg.det(fit[1:]))) * 3600
    return residual, error, radius


def solve_all(plates, stars):
    """One line per image: star, group, year, offset east, offset north, error."""
    lines = []
    for p in plates:
        offset, error, radius = solve_plate(p)
        image = np.column_stack([p["star"], np.tile([p["group"], p["year"]], (len(error), 1)), offset, error])
        lines.append(image[np.isin(p["star"], stars) & (radius < MAX_IMAGE_RADIUS)])
    return np.concatenate(lines)


def robust_mean(values, errors):
    mean = np.median(values)
    for _ in range(30):
        q = np.abs(values - mean) / errors
        weight = np.where(q < 5, np.minimum(1, 2 / np.maximum(q, 1e-9)), 0) / errors**2
        mean = np.sum(weight * values) / np.sum(weight)
    return mean, np.sum((weight * (values - mean)) ** 2) / np.sum(weight) ** 2


def average_groups(images, stars):
    """Mean offset, its variance, mean year and number of plates of each star in each plate group."""
    value, variance, year = np.full((3, len(stars), 3 * len(TELESCOPES), 2), np.nan)
    count = np.zeros(value.shape[:2], int)
    for s, star in enumerate(stars):
        for g in range(value.shape[1]):
            part = images[(images[:, 0] == star) & (images[:, 1] == g)]
            if len(part) >= 4:
                value[s, g], variance[s, g] = np.transpose([robust_mean(part[:, i], part[:, 5]) for i in (3, 4)])
                year[s, g] = np.average(part[:, 2], weights=part[:, 5] ** -2)
                count[s, g] = len(part)
    return value, variance, year, count


def combine(groups, judges):
    """Weighted mean over groups; the stars 'judges' set the zero point and the weight of each group."""
    value, variance, year, _ = groups
    use = np.isfinite(value[judges, :, 0]).sum(0) >= 12
    value, variance, year = value[:, use], variance[:, use], year[:, use]
    value = value - np.nanmedian(value[judges], 0)
    # star-to-star variance beyond the random error, but never below (20 mas)^2
    extra = (1.4826 * np.nanmedian(np.abs(value[judges]), 0)) ** 2 - np.nanmedian(variance[judges], 0)
    weight = np.nan_to_num(1 / (np.maximum(extra, 20.0**2) + variance))
    return [np.nansum(weight * v, 1) / weight.sum(1) for v in (value, year)]


def measure(images, stars):
    """Offsets of all stars, with errors from comparison stars that had no say in the weights."""
    groups = average_groups(images, stars)
    keep = groups[3].sum(1) > 0.5 * groups[3][0].sum()           # comparison stars with too few plates go
    groups, others = [g[keep] for g in groups], np.arange(1, keep.sum())
    offset, epoch = combine(groups, others)
    rng, unseen = np.random.default_rng(1), []
    for _ in range(400):
        judges, rest = np.array_split(rng.permutation(others), 2)
        unseen.append(combine(groups, judges)[0][rest])
    error = np.nanpercentile(np.abs(np.concatenate(unseen)), 68.3, axis=0)
    return dict(star=stars[keep], offset=offset, epoch=epoch, plates=groups[3].sum(1), error=error)


def report(name, m):
    (east, north), (d_east, d_north), year, plates = m["offset"][0], m["error"], m["epoch"][0].mean(), m["plates"][0]
    larger = (np.abs(m["offset"][1:]) >= np.abs(m["offset"][0])).sum(0)
    print(f"{name:18s}{year:6.1f}   {east:+4.0f} +- {d_east:3.0f}   {north:+4.0f} +- {d_north:3.0f}"
          f"   {plates:4d}    {larger[0]:2d}, {larger[1]:2d} of {len(m['offset']) - 1}")
    return year, east, d_east, north, d_north, plates


def main(folder):
    os.makedirs(f"{folder}/lightcurves", exist_ok=True)
    download_gaia(folder)
    gaia, comparison = read_gaia(folder)
    dec = gaia["dec"] - 16 * gaia["pmdec"] / 3.6e6                   # DASCH lists positions for 2000.0
    ra = gaia["ra"] - 16 * gaia["pmra"] / 3.6e6 / np.cos(np.radians(dec))
    paths = [f"{folder}/lightcurves/{name}.npz" for name in gaia["source_id"]]
    missing = [job for job in zip(paths, ra.tolist(), dec.tolist()) if not os.path.exists(job[0])]
    with ThreadPoolExecutor(4) as threads:
        list(threads.map(lambda job: download_light_curve(*job), missing))
    plates, stars = read_plates(folder, gaia), np.append(0, comparison)

    # test: 16 comparison stars get known shifts, in many directions
    moved = np.linspace(1, len(comparison), 16).astype(int)
    angle, fake = np.arange(16) * 7 * np.pi / 8, np.zeros((len(ra), 2))
    fake[stars[moved]] = np.array([np.cos(angle), np.sin(angle)]).T * np.tile([[150], [260]], (8, 1))
    images = solve_all(plates, stars)
    fake_images = solve_all([{**p, "fake": fake[p["star"]]} for p in plates], stars)
    m = measure(images, stars)
    print(f"{len(plates)} plates, {len(ra) - 1} reference stars, {len(m['star']) - 1} comparison stars like HD 7977\n\n"
          "HD 7977 on the plates, measured minus the Gaia DR3 straight line (68% errors)")
    slope, slope_error = -m["offset"][0] / (2016 - m["epoch"][0]), m["error"] / (2016 - m["epoch"][0])
    for k, name, motion in ((0, "east ", gaia["pmra"][0]), (1, "north", gaia["pmdec"][0])):
        print(f"  {name} {m['offset'][0, k]:+4.0f} +- {m['error'][k]:.0f} mas at mean epoch {m['epoch'][0, k]:.1f}; motion "
              f"from then to 2016 {motion + slope[k]:+.2f} +- {slope_error[k]:.2f} mas/yr (Gaia itself {motion:+.2f})")
    table = np.rec.fromarrays([gaia["source_id"][m["star"]], *m["offset"].T, *m["epoch"].T, m["plates"]])
    np.savetxt("plate_offsets.csv", table, "%d,%.0f,%.0f,%.1f,%.1f,%d", comments="",
               header="gaia_dr3_id,east_mas,north_mas,east_epoch,north_epoch,plates")

    print("\nsplits              year         east          north   plates  as far off (east, north)")
    report("all plates", m)
    for t, name in enumerate(TELESCOPES):
        report("telescope " + name, measure(images[images[:, 1] // 3 == t], stars))
    edges = np.quantile(images[images[:, 0] == 0, 2], np.linspace(0, 1, 6)) + [0, 0, 0, 0, 0, 0.1]
    bins = [report(f"{a:.1f} to {b:.1f}", measure(images[(images[:, 2] >= a) & (images[:, 2] < b)], stars))
            for a, b in zip(edges, edges[1:])]
    np.savetxt("plate_epochs.csv", bins, "%.1f,%.0f,%.0f,%.0f,%.0f,%d", comments="",
               header="year,east_mas,east_error_mas,north_mas,north_error_mas,plates")

    given, unmoved = fake[stars[moved]], np.setdiff1d(np.arange(1, len(stars)), moved)
    before, after = [combine(average_groups(i, stars), unmoved)[0][moved] for i in (images, fake_images)]
    print("\nfake shifts put into the raw pixels of 16 comparison stars (mas; each time east, north)\n"
          "      given    change found   total found")
    np.savetxt(sys.stdout, np.hstack([given, after - before, after]), "%+6.0f")
    print(f"share of the shifts that is found: {np.sum(given * (after - before)) / np.sum(given**2):.3f}")


if __name__ == "__main__":
    main(sys.argv[1]) if len(sys.argv) == 2 else sys.exit(__doc__)
