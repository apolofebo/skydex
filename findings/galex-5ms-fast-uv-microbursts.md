---
id: galex-5ms-fast-uv-microbursts
name: "Forty-four visually verified fast ultraviolet micro-bursts across the full 17.5-TB GALEX photon archive"
batch_count: 44
short_description: "44 visually verified 5-ms GALEX UV micro-bursts (34 high-conf., 18 UCD/BDs) plus white-dwarf null < 0.937 yr⁻¹"
subtitle: "GALEX full 20,494-eclipse 5-ms archive · 34 high-confidence + 10 visually verified NUV-only cand. · 0 / 208,996 null"
claim: "A photon-correlation and imaginary-bispectrum search of the complete 17.47-TB public GALEX 5-ms archive (20,494 clean dual-detector and NUV-only eclipses; 0 / 208,996 inline background-annulus false positives in the NUV-only rare-class sweep) identifies 44 individually visually verified, strictly non-overlapping 2–10 s UV micro-bursts (34 high-confidence + 10 visually verified NUV-only candidates; 18 ultracool/brown dwarfs; 32 below 2σ visit flux) with zero overlap against earlier GALEX flare lists (Part 1 and staged Part 2), while setting a 95% CL white-dwarf upper limit of < 0.937 bursts star⁻¹ yr⁻¹ (39 automated uninspected candidates are archived separately on Zenodo after removing 5 streak/halo artifacts)."
claim_type: "new fast ultraviolet stellar micro-bursts and rare-class rate bounds"
status: candidate
kind: stellar-flares
uat:
  - Stellar flares
  - Ultraviolet astronomy
  - Brown dwarfs
  - M dwarf stars
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  figure: findings/assets/galex-5ms-fast-uv-microbursts/figure.webp
  figure_caption: "Left: visit-integrated flux vs. peak g(2) for the 44 visually verified bursts. Right: timescale breakdown."
  crosshair: false
coords: null
identifiers:
  - "Gaia DR4 4777936643314318464"
  - "Gaia DR4 3903379292080122368"
  - "Gaia DR4 860581227006070784"
  - "Gaia DR4 2812208284634495360"
  - "Gaia DR4 2629986669239576960"
  - "Gaia DR4 5001723921406686592"
  - "Gaia DR4 3699675311131066880"
  - "Gaia DR4 855683658618293376"
  - "Gaia DR4 4993151029245030016"
  - "Gaia DR4 1597565694802671872"
  - "Gaia DR4 1047687216648750976"
  - "Gaia DR4 717602487277224320"
  - "Gaia DR4 2644610547551525248"
  - "Gaia DR4 5166981863385928960"
  - "Gaia DR4 3885053109009545856"
  - "Gaia DR4 5762791443358891776"
  - "Gaia DR4 4008067333213881856"
  - "Gaia DR4 3700337217127467904"
  - "Gaia DR4 3708357952589825152"
  - "Gaia DR4 604719541167698944"
  - "Gaia DR4 3797057514107828736"
  - "Gaia DR4 2610079083505281024"
  - "Gaia DR4 932193278316259840"
  - "Gaia DR4 3671692881935577344"
  - "Gaia DR4 5170081627182782720"
  - "Gaia DR4 3720550780626458496"
  - "Gaia DR4 3896799367823015936"
  - "Gaia DR4 5084688812528006016"
  - "Gaia DR4 3803709215857010176"
  - "Gaia DR4 2534635509050352256"
  - "Gaia DR4 1544199008165027968"
  - "Gaia DR4 660831948860195584"
  - "Gaia DR4 3967149111065071744"
  - "Gaia DR4 5183841087492047360"
  - "Gaia DR4 279874847995078400"
  - "Gaia DR4 4991364739461565824"
  - "Gaia DR4 1355972169496035328"
  - "Gaia DR4 6447971802337003264"
  - "Gaia DR4 1266285414038607104"
  - "Gaia DR4 564184743637987712"
  - "Gaia DR4 4799794457734150272"
  - "Gaia DR4 4797607937126194176"
  - "Gaia DR4 3469907827946008320"
  - "Gaia DR4 1512042759817368832"
summary_rows:
  - label: verified micro-bursts
    value: "44 on 44 stars (34 high-conf., 10 cand.)"
    dim: "100% individually visually verified; 0 overlap with Part 1/Part 2; 39 uninspected archived separately"
  - label: ultracool / brown dwarfs
    value: "18 bursts (13 high-conf., 5 cand.)"
    dim: "novel NUV-only ultracool rate 2.35 (95% CI 1.07–4.46) bursts star⁻¹ yr⁻¹"
  - label: visit-invisible
    value: "32 of 44 (72.7%) below 2σ visit flux"
    dim: "2 bursts at 2.0 s, 6 at 5.0 s, 36 at 10.0 s; g(2)_peak from 1.52 to 11.29"
  - label: inline null
    value: "0 / 208,996 NUV-only; 24 / 867,297 dual"
    dim: "simultaneous 9-arcsec off-target background-annulus trials; 100/100 satellite-streak rejection"
  - label: white-dwarf null
    value: "0 bursts (< 0.937 star⁻¹ yr⁻¹, 95% CL)"
    dim: "88,030 NUV-only + 55,664 dual-detector WD visits; 0 on radio stars or DR4 compact binaries"
  - label: SIMBAD caveat
    value: "SIMBAD offline at check time"
    dim: "GFCAT/Rekhi/Brasseur/Welsh, arXiv, Crossref, and VizieR VSX passed AD Leo control; recheck SIMBAD"
viewer_data:
  export_pill: "44 visually verified GALEX 5-ms UV micro-bursts · 18 ultracool/brown dwarfs"
  plot:
    mode: scatter
    title: "Visit-integrated NUV significance versus peak correlation excess g(2)_peak"
    x_label: "Visit-integrated NUV flux significance (σ)"
    y_label: "Peak photon-correlation excess g(2)_peak"
    legend_pos: top-right
    series:
    - label: "M dwarfs and high-RUWE binaries (26)"
      color: "#257de0"
      style: points
      points:
      - [0.81, 2.40]
      - [1.98, 5.79]
      - [0.76, 3.36]
      - [0.90, 2.95]
      - [0.85, 2.54]
      - [2.85, 3.93]
      - [2.14, 3.31]
      - [2.37, 2.85]
      - [1.66, 2.64]
      - [1.23, 2.64]
      - [3.22, 2.63]
      - [1.15, 2.59]
      - [3.23, 2.13]
      - [1.47, 1.97]
      - [1.03, 1.89]
      - [1.54, 1.84]
      - [1.26, 1.69]
      - [1.86, 1.62]
      - [1.13, 1.62]
      - [1.29, 1.57]
      - [3.26, 1.52]
      - [2.29, 5.44]
      - [1.96, 2.50]
      - [1.93, 1.71]
      - [4.74, 1.61]
      - [1.20, 1.53]
    - label: "Ultracool and brown dwarfs (18)"
      color: "#f47230"
      style: points
      points:
      - [0.70, 2.77]
      - [0.94, 1.53]
      - [5.17, 11.29]
      - [2.77, 5.56]
      - [3.56, 3.16]
      - [1.12, 2.26]
      - [1.24, 2.22]
      - [0.97, 2.16]
      - [1.20, 2.06]
      - [2.07, 1.88]
      - [1.91, 1.79]
      - [1.38, 1.63]
      - [0.90, 1.60]
      - [1.04, 1.66]
      - [1.71, 2.12]
      - [1.34, 1.95]
      - [1.28, 1.77]
      - [1.33, 1.68]
reproduce:
  command: "python3 findings/code/galex-5ms-fast-uv-microbursts/verify_finding.py"
  files:
    - path: findings/code/galex-5ms-fast-uv-microbursts/verify_finding.py
      label: "Checks every count, range, plotted point, and table row against the released CSVs (standard library only)"
    - path: findings/code/galex-5ms-fast-uv-microbursts/galex_5ms_uv_microbursts.csv
      label: "All 44 visually verified non-overlapping 5-ms UV micro-bursts with Gaia DR4 IDs, distances, g(2)_peak, and FUV counts"
    - path: findings/code/galex-5ms-fast-uv-microbursts/galex_5ms_rare_class_rates_and_limits.csv
      label: "Calibrated rare-class occurrence rates and 95% CL upper limits from the disjoint NUV-only sweep"
  repo: null
  data_inputs: "Full note, 44 visually verified bursts, and separate table of 39 uninspected automated candidates: https://doi.org/10.5281/zenodo.25647798. Derived from public GALEX 5-ms photon lists and Gaia DR4."
credit:
  observed_by: "NASA GALEX; ESA Gaia"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "GALEX; Gaia"
  release: "Public GALEX 5-ms photon archive; Gaia DR4"
  usage_rules: "Public data. Please credit NASA GALEX, MAST, and ESA Gaia."
known_check:
  date: "2026-12-26"
  sources:
    - "10,478-entry published GALEX flare set (GFCAT, Rekhi+23, Brasseur+19, Welsh+07)"
    - "arXiv, Crossref, and VizieR CfA AAVSO VSX (AD Leo positive control verified)"
    - "Skydex live findings (including GALEX Part 1) and staged GALEX Part 2 catalog"
  result: "Zero matches in published GALEX flare lists, arXiv, Crossref, VSX UV flare classes, live Skydex Part 1, or staged Part 2 (28 overlapping Part 2 bursts removed; 5 streak/halo artifacts dropped). CDS SIMBAD was offline (HTTP 404 / timeout) during vetting and on 2026-12-26; repeat SIMBAD check when service resumes."
reported_to: "Zenodo (doi:10.5281/zenodo.25647798). Not peer reviewed."
---

## Plain-language summary

Brief two-to-ten-second ultraviolet bursts on cool stars and brown dwarfs often vanish when averaged over an entire 25-minute GALEX visit. Correlating individual 5-ms photon arrival times across the entire 17.5-TB GALEX archive reveals 44 individually visually verified, non-overlapping fast micro-bursts — 32 of them invisible in visit-integrated catalogs — including 18 on ultracool and brown-dwarf candidates, plus a tight white-dwarf null bound (< 0.937 star⁻¹ yr⁻¹).

## Methods

We ran unbinned second-order intensity correlation (`g(2)`) and third-order imaginary bispectrum (`Im B`) engines across 10,589 dual-detector (`NUV+FUV`) eclipses and 10,312 disjoint `NUV`-only eclipses (20,494 clean active eclipses, 1,126,036 Gaia DR4 star-visits). A 2D `(x(t), y(t))` linear-streak killer rejected 100 / 100 real LEO satellite and guard-band artifacts in the NUV-only engine and yielded 0 / 208,996 inline 9-arcsec background-annulus false positives. Removing 28 bursts matching our staged 1-second GALEX Part 2 flare catalog, dropping 5 streak/halo artifacts from automated dual-detector candidates, and separating 39 uninspected/supplemental candidates into a companion Zenodo table leaves 44 individually visually verified micro-bursts with zero overlap against Part 1 and Part 2.

## Results

Ten leading visually verified ultracool / brown-dwarf micro-bursts (all 44 are in `galex_5ms_uv_microbursts.csv`):

| Burst ID | Gaia DR4 Source | Class | Mode | Dist (pc) | Δt (s) | g(2)_peak | Visit σ | FUV ph |
|---|---|---|---|---:|---:|---:|---:|---:|
| GALEX-MB-001 | 4777936643314318464 | high_confidence | NUV-only | 40.9 | 2.00 | 2.77 | 0.70 | – |
| GALEX-MB-007 | 3699675311131066880 | high_confidence | NUV+FUV | 65.3 | 5.00 | 1.53 | 0.94 | 5 |
| GALEX-MB-008 | 855683658618293376 | high_confidence | NUV+FUV | 49.2 | 10.00 | 11.29 | 5.17 | 39 |
| GALEX-MB-009 | 4993151029245030016 | high_confidence | NUV+FUV | 141.5 | 10.00 | 5.56 | 2.77 | 9 |
| GALEX-MB-012 | 717602487277224320 | high_confidence | NUV+FUV | – | 10.00 | 3.16 | 3.56 | 10 |
| GALEX-MB-018 | 3700337217127467904 | high_confidence | NUV+FUV | 104.4 | 10.00 | 2.26 | 1.12 | 5 |
| GALEX-MB-019 | 3708357952589825152 | high_confidence | NUV-only | 118.2 | 10.00 | 2.22 | 1.24 | – |
| GALEX-MB-020 | 604719541167698944 | high_confidence | NUV+FUV | 299.1 | 10.00 | 2.16 | 0.97 | 5 |
| GALEX-MB-022 | 2610079083505281024 | high_confidence | NUV-only | 281.1 | 10.00 | 2.06 | 1.20 | – |
| GALEX-MB-025 | 5170081627182782720 | high_confidence | NUV+FUV | 128.5 | 10.00 | 1.88 | 2.07 | 9 |

The 44 visually verified bursts comprise 18 ultracool/brown dwarfs, 21 M dwarfs, and 5 high-RUWE (`> 2.0`) M-dwarf binaries (11 stars total with `RUWE > 2.0`). Zero bursts occurred on white dwarfs (`< 0.937 star⁻¹ yr⁻¹`, 95% CL), radio stars, or Gaia DR4 compact binaries. The NUV-only ultracool rate (2.35 bursts star⁻¹ yr⁻¹) uses all 4 novel high-confidence NUV-only ultracool bursts detected in the disjoint NUV-only sweep (1 of the 4 overlapped staged Part 2 and is omitted from the released burst CSV, leaving 3 released NUV-only high-confidence bursts).

## Discussion

- **SIMBAD offline:** CDS SIMBAD was unavailable during vetting and on 2026-12-26 (HTTP 404 / timeout), and OpenAlex hit its daily shared-IP limit during the NUV-only run; repeat SIMBAD verification before final journal submission.
- **Separated uninspected candidates:** 38 uninspected dual-detector stationary-cut candidates (including 4 relabeled `NUV-only (FUV inactive)`) plus 1 wide-PSF pilot candidate are archived separately on Zenodo after removing 5 streak/halo artifacts.
- **Part-2 deduplication:** The 28 excluded overlaps include the two sub-second (`<= 1.0 s`) impulsive peaks from the archive census; all 44 visually verified non-overlapping bursts here have 2–10 s detection scales.
- **Photometric typing:** Ultracool/brown-dwarf assignments come from Gaia DR4 absolute magnitudes and colors rather than optical/NIR spectra.

AI tools assisted with the code, analysis, and writing. The full note and tables are at [doi:10.5281/zenodo.25647798](https://doi.org/10.5281/zenodo.25647798).
