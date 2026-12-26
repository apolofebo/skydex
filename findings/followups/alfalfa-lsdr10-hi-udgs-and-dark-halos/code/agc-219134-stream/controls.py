"""Within-field context for apparent AGES associations."""

import numpy as np
from astropy import units as u
from astropy.coordinates import SkyCoord


def compare(read):
    a = read("field_alpha")
    b = read("field_ages")
    x = SkyCoord(a.RAdeg_HI.values, a.DECdeg_HI.values, unit="deg")
    target = np.where(a.AGCNr == 219134)[0].item()
    for year, t in b.groupby("year"):
        y = SkyCoord(t.ra_hms.values, t.dec_dms.values, unit=(u.hourangle, u.deg))
        if year == 2022:
            print(
                "2022 catalog",
                t.id.iloc[0],
                x[target].separation(y[0]).arcsec,
                "arcsec, Δv",
                t.cz.iloc[0] - a.Vhelio[target],
                "km/s",
            )
            continue
        r = x[:, None].separation(y[None, :]).arcsec
        dv = np.abs(a.Vhelio.to_numpy()[:, None] - t.cz.to_numpy()[None, :])
        cost = np.where((r <= 180) & (dv <= 100), r, np.inf)
        i = np.arange(len(a))
        j = cost.argmin(axis=1)
        match = np.isfinite(cost[i, j]) & (cost.argmin(axis=0)[j] == i)
        assert match[target] and t.id.iloc[j[target]] == "J113614+195910"
        dr = r[i, j]
        delta = dv[i, j]
        match[target] = False
        print(
            len(a),
            "ALFALFA vs",
            len(t),
            "AGES, reciprocal other pairs",
            match.sum(),
            "median separation and |dv|",
            np.median(dr[match]),
            np.median(delta[match]),
            "both at least as large as target",
            np.sum(match & (dr >= dr[target]) & (delta >= delta[target])),
        )
        for gate in (60, 75, 100, 150):
            print(
                "target options within 180 arcsec and",
                gate,
                "km/s",
                t.id[(r[target] <= 180) & (dv[target] <= gate)].tolist(),
            )
        hit = total = 0
        for radius in (8, 12, 16, 20):
            offset = x[target].directional_offset_by(
                np.arange(16) * 22.5 * u.deg, radius * u.arcmin
            )
            valid = (
                (offset.ra.deg >= 173.5)
                & (offset.ra.deg <= 178.5625)
                & (offset.dec.deg >= 19.25)
                & (offset.dec.deg <= 20 + 1 / 3)
            )
            distances = offset[valid, None].separation(y[None, :]).arcsec
            hit += np.any((distances <= 180) & (dv[target] <= 100), axis=1).sum()
            total += valid.sum()
        print("target offset hits", hit, "of", total)
