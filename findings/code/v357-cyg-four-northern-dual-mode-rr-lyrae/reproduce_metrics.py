#!/usr/bin/env python3
"""Standalone deterministic verifier for the four dual-mode RR Lyrae candidates.

Recomputes period ratios, frequency sum/difference identities, and linear-flux
combination-frequency significances from the bundled multi-survey table
(`four_star_modes.csv`) and three-sector NASA TESS table for V357 Cyg
(`v357_cyg_tess_sectors.csv`). Uses Python stdlib only.
"""

from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent

EXPECTED_STARS = {
    "1853179677004682880": ("V* V357 Cyg", 0.341838, 0.246569, 0.7213),
    "2220351861285756032": ("ZTF J211747.68+640244.8", 0.393214, 0.287998, 0.7324),
    "1796172472993331072": ("CRTS J214652.6+243317", 0.587678, 0.438333, 0.7459),
    "4087786805324987776": ("ATO J289.2404-16.8207", 0.555656, 0.414560, 0.7461),
}


def main() -> None:
    modes_path = HERE / "four_star_modes.csv"
    tess_path = HERE / "v357_cyg_tess_sectors.csv"
    assert modes_path.is_file(), f"Missing {modes_path}"
    assert tess_path.is_file(), f"Missing {tess_path}"

    rows = list(csv.DictReader(modes_path.open(encoding="utf-8")))
    assert len(rows) == 24, f"Expected 24 rows (4 stars x 3 bands x 2 domains), got {len(rows)}"

    flux_rows = [r for r in rows if r["domain"] == "flux"]
    assert len(flux_rows) == 12

    seen = set()
    for r in flux_rows:
        sid = r["id"]
        band = r["band"]
        p0 = float(r["P0"])
        p1 = float(r["P1"])
        ratio = float(r["ratio"])
        fsum = float(r["fsum"])
        fdiff = float(r["fdiff"])
        a_sum = float(r["sum"])
        e_sum = float(r["esum"])
        null_sum = float(r["nullSum"])

        assert abs((p1 / p0) - ratio) < 1e-6
        assert abs((1.0 / p0 + 1.0 / p1) - fsum) < 1e-5
        assert abs(abs(1.0 / p1 - 1.0 / p0) - fdiff) < 1e-5
        # Additive linear-flux blend produces ~0 combination amplitude
        assert null_sum < 1e-12, f"Unexpected non-zero linear-flux null blend: {null_sum}"

        if band == "zr":
            name, exp_p0, exp_p1, exp_rat = EXPECTED_STARS[sid]
            assert abs(p0 - exp_p0) < 1e-4, f"{name} P0 mismatch: {p0}"
            assert abs(p1 - exp_p1) < 1e-4, f"{name} P1 mismatch: {p1}"
            assert abs(ratio - exp_rat) < 5e-4, f"{name} ratio mismatch: {ratio}"
            snr_sum = a_sum / e_sum
            assert snr_sum > 3.5, f"{name} linear-flux sum SNR too low: {snr_sum:.2f}"
            seen.add(sid)
            print(
                f"{name:24s} | zr P0={p0:.6f} d, P1={p1:.6f} d, P1/P0={ratio:.4f} | "
                f"linear-flux f0+f1={a_sum:.4f} +/- {e_sum:.4f} (SNR={snr_sum:.1f}, null_blend={null_sum:.1e})"
            )

    assert seen == set(EXPECTED_STARS), f"Missing stars: {set(EXPECTED_STARS) - seen}"

    t_rows = list(csv.DictReader(tess_path.open(encoding="utf-8")))
    assert len(t_rows) == 3, f"Expected 3 TESS sectors for V357 Cyg, got {len(t_rows)}"
    for tr in t_rows:
        sec = int(tr["sector"])
        n_cad = int(tr["cadences"])
        p0 = float(tr["p0_d"])
        p1 = float(tr["p1_d"])
        fsum_free = float(tr["free_sum_cpd"])
        fdiff_free = float(tr["free_diff_cpd"])
        expected_sum = 1.0 / p0 + 1.0 / p1
        expected_diff = abs(1.0 / p1 - 1.0 / p0)
        assert abs(fsum_free - expected_sum) < 0.003, f"Sector {sec} sum mismatch"
        assert abs(fdiff_free - expected_diff) < 0.003, f"Sector {sec} diff mismatch"
        print(
            f"V357 Cyg TESS Sector {sec:2d}  | N={n_cad:5d} | free f0+f1={fsum_free:.5f} d^-1, "
            f"free |f1-f0|={fdiff_free:.5f} d^-1 | amp2={float(tr['second_amp_rel']):.4f}, sum={float(tr['sum_amp_rel']):.4f}"
        )

    print("ALL METRIC ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
