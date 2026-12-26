#!/usr/bin/env python3
"""Standalone deterministic verifier for the four bright HD heartbeat binaries
and HD 260059's four-sector n=17 driven tidal oscillation candidate.

Reads `four_bright_hd_heartbeat_binaries.csv` and `hd260059_4sector_n17_tdo.csv`
using Python stdlib only, asserts every headline metric, and exits 0 iff
all checks pass.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

EXPECTED_STARS = {
    "3132149400771316480": ("HD 260059", "220114970", 9.3934501, 34.040, 18.80),
    "3029871695290067328": ("HD 60448", "259068465", 10.3135317, 167.757, 4.37),
    "544556502575948800": ("HD 22562", "418290110", 14.2913403, 137.240, 8.14),
    "5252712262501806848": ("HD 87702", "374936100", 13.8055322, 175.611, 14.39),
}


def ang_diff_180(a: float, b: float) -> float:
    d = abs((a - b) % 180.0)
    return min(d, 180.0 - d)


def wrap_phase(x: float) -> float:
    return (x + 0.5) % 1.0 - 0.5


def main() -> None:
    stars_path = HERE / "four_bright_hd_heartbeat_binaries.csv"
    tdo_path = HERE / "hd260059_4sector_n17_tdo.csv"
    assert stars_path.is_file(), f"Missing {stars_path}"
    assert tdo_path.is_file(), f"Missing {tdo_path}"

    rows = list(csv.DictReader(stars_path.open(encoding="utf-8")))
    assert len(rows) == 4, f"Expected 4 primary HD stars, got {len(rows)}"

    seen = set()
    for r in rows:
        sid = r["source_id"].strip()
        assert sid.isdigit() and 17 <= len(sid) <= 19, f"Invalid Gaia string source_id: {sid}"
        assert sid in EXPECTED_STARS, f"Unexpected source_id: {sid}"
        exp_name, exp_tic, exp_p, exp_om_g, exp_dw = EXPECTED_STARS[sid]
        assert r["name"] == exp_name, f"Name mismatch: {r['name']} != {exp_name}"
        assert r["TIC"].strip() == exp_tic, f"TIC mismatch: {r['TIC']} != {exp_tic}"

        p_gaia = float(r["P_Gaia_d"])
        om_gaia = float(r["omega_Gaia_deg"])
        om_k = float(r["omega_Kumar_deg"])
        dw = float(r["d_omega_deg"])
        assert abs(p_gaia - exp_p) < 1e-6, f"{exp_name} P_Gaia mismatch"
        assert abs(om_gaia - exp_om_g) < 1e-2, f"{exp_name} omega_Gaia mismatch"
        assert abs(ang_diff_180(om_k, om_gaia) - dw) < 0.05, f"{exp_name} d_omega arithmetic mismatch"
        assert abs(dw - exp_dw) < 0.05, f"{exp_name} d_omega mismatch: {dw} vs {exp_dw}"
        assert dw < 19.0, f"{exp_name} failed <19 deg Gaia x TESS omega match: {dw}"

        assert int(r["callahan25_matches"]) == 0
        assert int(r["scixplorer_hb_matches"]) == 0
        assert int(r["vizier_hb_matches"]) == 0
        assert int(r["skydex_matches"]) == 0
        assert r["simbad_status"] == "PENDING_MIRROR_OUTAGE"
        seen.add(sid)
        print(
            f"{exp_name:10s} | TIC {exp_tic} | P={p_gaia:.5f} d | "
            f"w_Gaia={om_gaia:6.2f} deg vs w_Kumar={om_k:6.2f} deg (dw={dw:5.2f} deg) | "
            f"S_obs={float(r['S_obs_ppm']):6.1f} vs S_pred={float(r['S_pred_ppm']):7.2f} ppm"
        )

    assert seen == set(EXPECTED_STARS), f"Missing stars: {set(EXPECTED_STARS) - seen}"

    tdo_rows = list(csv.DictReader(tdo_path.open(encoding="utf-8")))
    assert len(tdo_rows) == 4, f"Expected 4 sectors for HD 260059, got {len(tdo_rows)}"
    sectors = [int(tr["sector"]) for tr in tdo_rows]
    assert sectors == [6, 33, 87, 111], f"Unexpected sector list: {sectors}"

    mids = [float(tr["t_mid_btjd"]) for tr in tdo_rows]
    baseline = max(mids) - min(mids)
    assert baseline > 2900.0, f"Expected >2900 d baseline, got {baseline}"

    ecl_phases = []
    gaia_phases = []
    for tr in tdo_rows:
        sec = int(tr["sector"])
        amp = float(tr["n17_amp_ppm"])
        floor = float(tr["eq_floor_n17_ppm"])
        ratio = amp / floor
        assert abs(floor - 76.71) < 0.05, f"Unexpected equilibrium floor: {floor}"
        assert ratio > 6.0, f"Sector {sec} n=17 amp/floor <= 6x: {ratio:.2f}"
        assert abs(ratio - float(tr["amp_over_eq_floor"])) < 0.02

        px_dist = float(tr["pixel_dist_px"])
        cent_dist = float(tr["centroid_dist_px"])
        assert px_dist < 1.0 and cent_dist < 1.0, f"Sector {sec} localization >= 1 px"

        ph_e = float(tr["phase_ecl_cyc"])
        ph_g = float(tr["phase_gaia_cyc"])
        ecl_phases.append(ph_e)
        gaia_phases.append(ph_g)
        print(
            f"HD 260059 S{sec:3d} | N={int(tr['n_cadences']):4d} | n_peak={float(tr['n_local_peak']):.4f} | "
            f"amp={amp:5.1f} ppm ({ratio:.2f}x eq floor) | ph_ecl={ph_e:+.4f} cyc | "
            f"px={px_dist:.3f}, cent={cent_dist:.3f}"
        )

    ecl_rel = [wrap_phase(p - ecl_phases[0]) for p in ecl_phases]
    gaia_rel = [wrap_phase(p - gaia_phases[0]) for p in gaia_phases]
    ecl_span = max(ecl_rel) - min(ecl_rel)
    gaia_span = max(gaia_rel) - min(gaia_rel)
    mean_e = sum(ecl_phases) / len(ecl_phases)
    ecl_std = math.sqrt(sum((p - mean_e) ** 2 for p in ecl_phases) / len(ecl_phases))
    assert ecl_span < 0.10, f"Eclipse-clock phase span >= 0.10 cyc: {ecl_span:.4f}"
    assert gaia_span > 0.22, f"Gaia-clock phase span too small: {gaia_span:.4f}"
    print(
        f"4-Sector Phase Lock ({baseline:.2f} d, ~309 orbits): "
        f"eclipse-clock span={ecl_span:.4f} cyc (std={ecl_std:.4f}) vs Gaia-clock drift={gaia_span:.4f} cyc"
    )
    print("ALL METRIC ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
