#!/usr/bin/env python3
"""Standard-library verifier for RACS-VLASS J135259.29-214135.4."""
import csv
import hashlib
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check_manifest():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    for entry in manifest["files"]:
        p = ROOT / entry["path"]
        assert p.is_file(), f"Missing file: {entry['path']}"
        raw = p.read_bytes()
        assert hashlib.sha256(raw).hexdigest() == entry["sha256"]
        assert len(raw) == entry["bytes"]


def parse_plot_series(md_text):
    series = {}
    cur = None
    in_plot = False
    num = r"([+-]?\d+(?:\.\d+)?)"
    for ln in md_text.splitlines():
        if ln.startswith("  plot:"):
            in_plot = True
            continue
        if in_plot and ln and not ln.startswith(" "):
            break
        if not in_plot:
            continue
        m_lbl = re.match(r'\s+- label:\s*"(.+)"', ln)
        if m_lbl:
            cur = m_lbl.group(1)
            series[cur] = []
            continue
        m_pt = re.match(rf"\s+- \[{num},\s*{num},\s*{num}\]", ln)
        if m_pt and cur is not None:
            series[cur].append([float(v) for v in m_pt.groups()])
    return series


def mean(pairs):
    """Weighted mean; the error grows with the scatter when chi2/dof exceeds 1."""
    w = [1 / e**2 for _, e in pairs]
    m = sum(v * k for (v, _), k in zip(pairs, w)) / sum(w)
    chi = sum(((v - m) / e) ** 2 for v, e in pairs) / max(1, len(pairs) - 1)
    return m, math.sqrt(1 / sum(w)) * max(1.0, math.sqrt(chi))


def near(got, want, tol=0.0101):
    assert all(abs(g - w) <= tol for g, w in zip(got, want)), (got, want)


def main():
    check_manifest()
    meas = json.loads((ROOT / "measurements.json").read_text(encoding="utf-8"))["radio_summary"]
    json.loads((ROOT / "searches.json").read_text(encoding="utf-8"))
    arch = json.loads((ROOT / "archive.json").read_text(encoding="utf-8"))
    rows = [r for r in csv.DictReader((ROOT / "radio_photometry.csv").open(encoding="utf-8")) if r["included"] == "yes"]
    sb = {"SB" + r["source_file"].split(".SB")[1].split(".")[0]: r for r in rows if r["survey"] == "ASKAP"}
    vlass = [r for r in rows if r["survey"] == "VLASS"]
    assert list(sb) == next(a for a in arch["archives"] if "ASKAP" in a["survey"])["included_sbs"]
    assert [k for k, r in sb.items() if r["casda_quality"] == "UNCERTAIN"] == meas["askap_casda_quality_uncertain"]

    # Scaled flux = beam fit / field scale
    for r in sb.values():
        assert abs(float(r["beam_fit_mJy_beam"]) / float(r["field_scale"]) - float(r["flux_mJy"])) < 0.02

    def flux(*ids):
        return mean([(float(sb[i]["flux_mJy"]), float(sb[i]["flux_err_mJy"])) for i in ids])

    # 1.37 GHz epochs
    f21, f22 = flux("SB23101", "SB23171", "SB23172"), flux("SB40926", "SB40927")
    f24, f26 = flux("SB68302", "SB68604"), flux("SB83640", "SB83860", "SB83926")
    for got, key in zip((f21, f22, f24, f26), ("2021-02", "2022-05", "2024-11", "2026-04")):
        near(got, meas["askap_1367MHz_mJy"][key])
    near(flux("SB83640", "SB83926"), meas["askap_1367MHz_2026_04_without_SB83860_mJy"])

    # At least sevenfold in each band: late 2024 against the 3 sigma limit of the first epoch
    lim_a, lim_v = f21[0] + 3 * f21[1], 3 * float(vlass[0]["rms_mJy_beam"])
    v3, v3e = float(vlass[2]["beam_fit_mJy_beam"]), float(vlass[2]["rms_mJy_beam"])
    assert round(lim_a, 2) == 0.80 and round(lim_v, 2) == 0.46
    assert f24[0] / lim_a > 7 and v3 / lim_v > 7

    # Level since November 2024
    change, change_err = f26[0] / f24[0] - 1, math.hypot(f24[1], f26[1]) / f24[0]
    assert round(100 * change) == 5 and round(100 * change_err) == 4
    day = {k: sum(float(sb[i]["mjd"]) for i in ids) / len(ids) for k, ids in
           {"22": ("SB40926", "SB40927"), "24": ("SB68302", "SB68604"), "26": ("SB83640", "SB83860", "SB83926")}.items()}
    line = f24[0] + (f24[0] - f22[0]) * (day["26"] - day["24"]) / (day["24"] - day["22"])
    assert abs(line - 12.5) < 0.1

    # Below 1 GHz: August against December 2025
    a, b = flux("SB76353"), flux("SB80496")
    assert round((a[0] - b[0]) / math.hypot(a[1], b[1]), 1) == 2.7

    # Slope from 1.37 to 3 GHz in autumn 2024 (5 percent VLASS flux-scale error)
    lever = math.log(3000.0 / 1367.5)
    alpha = math.log(v3 / f24[0]) / lever
    alpha_err = math.hypot(math.hypot(v3e, meas["alpha_vlass_flux_scale_error"] * v3) / v3, f24[1] / f24[0]) / lever
    near((alpha, alpha_err), meas["alpha_1p37_3GHz_autumn_2024"])

    # Spectral peak: where the slopes inside the 855 MHz and 1367 MHz bands cross zero
    def slope(*ids):
        return mean([(float(sb[i]["inband_alpha"]), float(sb[i]["inband_alpha_err"])) for i in ids])

    lo, hi = slope("SB76353", "SB80496"), slope("SB83640", "SB83860", "SB83926")
    near(lo + hi, meas["inband_alpha_855MHz_2025"] + meas["inband_alpha_1367MHz_2026"])
    peak = 0.8555 * math.exp(lo[0] / (lo[0] - hi[0]) * math.log(1367.5 / 855.5))
    assert abs(peak - meas["spectral_peak_GHz"]["value"]) < 0.015

    # Plot points and table rows in the entry
    md_path = ROOT / "racs-vlass-j135259-2141-rising-radio-source.md"
    if not md_path.is_file():
        md_path = ROOT.parents[1] / "racs-vlass-j135259-2141-rising-radio-source.md"
    md_text = md_path.read_text(encoding="utf-8")
    expected = {"VLASS 3 GHz": [[round(float(r["mjd"]), 1), round(float(r["beam_fit_mJy_beam"]), 2), round(float(r["rms_mJy_beam"]), 2)] for r in vlass]}
    for r in sb.values():
        f = float(r["freq_MHz"])
        name = "ASKAP " + ("0.86–0.94 GHz" if f < 1000 else "1.37 GHz" if f < 1500 else "1.66 GHz")
        name += ", CASDA quality UNCERTAIN" if r["casda_quality"] == "UNCERTAIN" else ""
        expected.setdefault(name, []).append([round(float(r["mjd"]), 1), float(r["flux_mJy"]), float(r["flux_err_mJy"])])
    assert parse_plot_series(md_text) == expected
    table = re.findall(r"^\| ASKAP `(SB\d+)` \| `([\d.]+)` \| `([\d.]+)` \| `([\d.]+) ± ([\d.]+)` \| (\w+) \|$", md_text, re.M)
    assert len(table) == 12
    for i, ghz, mjd, f, e, q in table:
        r = sb[i]
        near((float(ghz), float(mjd), float(f), float(e)), (float(r["freq_MHz"]) / 1000, float(r["mjd"]), float(r["flux_mJy"]), float(r["flux_err_mJy"])), 0.0501)
        assert q == r["casda_quality"]
    print(f"VERIFIED: 1.37 GHz {f21[0]:.2f} -> {f24[0]:.2f} -> {f26[0]:.2f} mJy, alpha(1.37-3 GHz)={alpha:.2f} +- {alpha_err:.2f}, peak {peak:.2f} GHz, plot, table & digests OK.")


if __name__ == "__main__":
    main()
