---
id: roman-wfi-lens-candidates-hendrik
name: "Roman WFI strong-lens candidate 1020_A and a known Euclid ring"
short_description: "A long red arc around a bright galaxy, plus a blue ring already known from Euclid"
subtitle: "Arc r≈3.5″ (1020_A) · known Euclid ring r≈1.2″ (1062_A) · no arc spectra"
claim: "Candidate: a thin tangential arc at about 3.5″ around a massive elliptical with z=0.419 (1020_A) in public Roman WFI skycell coadds, either a lensed galaxy or a tidal shell; no arc redshift. The blue ring 1062_A is not new: it is the published Euclid Q1 grade-A lens EUCL J035542.18-485723.75."
claim_type: new discovery
status: candidate
kind: strong-lens-candidates
moving: false
discoverer: "Hendrik (@Ginandstocks)"
discovered_date: "2026-12-11"
images:
  cutout: findings/assets/roman-wfi-lens-candidates-hendrik/1020A_color.webp
  cutouts:
  - src: findings/assets/roman-wfi-lens-candidates-hendrik/1020A_color.webp
    label: "1020_A · colour F213/F129/F062 · 11.0″"
  - src: findings/assets/roman-wfi-lens-candidates-hendrik/1020A_resid.webp
    label: "1020_A · residual after elliptical lens-light model · 11.0″"
  - src: findings/assets/roman-wfi-lens-candidates-hendrik/1062A_color.webp
    label: "1062_A (known Euclid lens) · colour F184/F129/F062 · 7.0″"
  - src: findings/assets/roman-wfi-lens-candidates-hendrik/1062A_resid.webp
    label: "1062_A · residual after elliptical lens-light model · 7.0″"
  cutout_label: "Roman WFI L3 skycell coadds (standard grid), mean of all visits per filter; North up within 1.7°, East left"
  fov_arcsec: 11.0
  scale_label: "1062_A frames 7.0″ across, 1020_A frames 11.0″ across"
coords:
  ra_deg: 141.13832
  dec_deg: 26.75652
identifiers:
  - "Roman-1020_A"
  - "Roman-1062_A"
  - "EUCL J035542.18-485723.75"
summary_rows:
  - label: 1020_A
    value: "RA 141.13832 · Dec +26.75652"
    dim: "arc r≈3.5″ SW of a z=0.419 elliptical · 6 of 7 filters × 2 visits, not seen in F062 (red arc)"
  - label: 1062_A (known)
    value: "RA 58.92575 · Dec −48.95660"
    dim: "Euclid Q1 lens EUCL J035542.18-485723.75, grade A · blue ring r≈1.2″ around F158=17.9 elliptical · in all 24 single coadds (6 filters × 4 visits, 2 epochs)"
  - label: astrometry
    value: "≤0.02″ vs single-exposure L2 gwcs"
    dim: "skycells match Gaia DR3 to <0.01″; standard (non-mirrored) skycell grid only"
  - label: known check
    value: "1020_A: no lens in lenscat, SIMBAD, NED (10″)"
    dim: "1062_A is in the Euclid Q1 lens catalogue (0.01″) · SLED not reachable (CAPTCHA) · canary COSMOS 0038+4133 found in all three"
  - label: recovery
    value: "known lens DESJ0352-4928 not flagged (0/1)"
    dim: "automatic search zone was 0.8–3.4″; fake arcs: 75/49/24/4 % recovered at 22/24/25/26 mag (field 1062)"
  - label: not done
    value: "no lens model, no spectra"
    dim: "source redshifts unknown; z=0.419 is the lens galaxy of 1020_A only"
reproduce:
  command: null
  files:
    - path: findings/code/roman-wfi-lens-candidates-hendrik/catalog.csv
      label: "Both candidates: positions, skycells, filters/visits with the feature, astrometric checks, catalogue matches"
  repo: null
  data_inputs: "Public NASA Roman WFI data from s3://stpubdata/roman/public/ (HTTPS https://stpubdata.s3.amazonaws.com/): L3 per-visit skycell coadds (*_coadd.asdf, data block only, standard skycell grid with rotation_matrix [[-1,0],[0,1]]) of programmes 1062 and 1020, and one L2 *_cal.asdf exposure per candidate for the gwcs cross-check."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, Wide Field Instrument (public early-mission data, programmes 1062 and 1020)"
  measured_by: "Hendrik (@Ginandstocks) with Claude (Anthropic) as AI research assistant"
  found_by: "Hendrik (@Ginandstocks) with Claude (Anthropic)"
data:
  survey: "NASA Roman Space Telescope WFI"
  release: "Public MAST/STScI S3 archive, Level-3 skycell coadds and Level-2 calibrated exposures, as of 2026-12-11"
  usage_rules: "Public NASA archive data; no proprietary period."
known_check:
  date: "2026-12-11"
  sources:
    - "lenscat (GitHub, 32,838 entries incl. SLACS, SL2S, Faure+08, DES), 10″ radius"
    - "SIMBAD TAP (Harvard mirror), 10″ radius"
    - "NED TAP, 10″ radius"
    - "SLED (sled.amnh.org): NOT checked, the server returned only a CAPTCHA page (HTTP 403) from our environment"
    - "Euclid Q1 Strong Lensing Discovery Engine catalogue (Zenodo 10.5281/zenodo.15025832, 2,584 entries), checked 2026-12-25"
    - "Skydex findings and follow-ups at commit 328e337: scripts/check_finding.py --offline (CLEAR) and a coordinate scan for both positions"
    - "Canary: the same three queries return COSMOS 0038+4133 (lenscat, SIMBAD gLS/LeI, NED)"
  result: "Correction 2026-12-25: 1062_A is in the Euclid Q1 Strong Lensing Discovery Engine catalogue (EUCL J035542.18-485723.75, grade A, expert score 2.91, 0.01″ away), which the first check did not cover. 1020_A is not in it. First check: no lens or lens candidate listed within 10″ of either position in lenscat, SIMBAD or NED. NED lists only the lens galaxies (WISEA J035542.17-485723.6, no z; WISEA J092433.17+264523.2, z=0.419) and, for 1020_A, a neighbouring galaxy about 8″ W (SDSS J092432.63+264521.2) that is not the arc. Skydex (macrogrants/skydex at commit 328e337, 292 findings): no entry within 3′ of either position (checker internal dedup for the lead position plus a coordinate scan of all findings and follow-ups for both)."
reported_to: "not yet"
---

## Evidence
**Correction, 2026-12-25:** 1062_A is a known lens, published in the Euclid Q1 lens catalogue before this entry. It stays on this page as an independent Roman view of a known ring. Only 1020_A is claimed as a new candidate, and it is a weak one.

Both were found by eye after an automatic ranking. 1020_A has not been confirmed by spectroscopy or by an independent team.

**How they were found.** Pipeline:
- Visit coadds were read from public Roman L3 skycells.
- Bright, red, extended galaxies were detected (about 1,800–4,900 per field).
- An elliptical median-isophote model of the galaxy light was subtracted.
- Tangential residual segments at 0.8–3.4″ were scored.
- The top 144–264 stamps per field were inspected by eye.

1062_A and 1020_A were the best two of 11 shortlisted systems in seven fields (about 5.2 deg² in total).

**Present in every visit, at the same sky position.**
- 1062_A: the ring and its two knots are visible in all 24 single coadds, 6 filters × 4 visits. Those visits span two epochs 12 days apart and roll angles 115–130°. The ring is clear even without model subtraction and has the highest contrast in F062.
- 1020_A: the arc is visible in F087, F106, F129, F158, F184 and F213 in both visits, whose pointings are about 50″ apart. In F062 it is not seen in either visit.

A filter ghost, persistence or a detector artefact would not follow the sky through these different pointings, rolls and filters.

**Coordinates and orientation.**
- The public L3 archive holds most coadds twice: the standard skycell grid and a second grid with a mirrored x axis and different cell names. Only the standard grid was used.
- Cross-correlation with Legacy Survey DR10 over 40″ peaks at zero offset for the normal orientation (0.86 and 0.78) and is lower for the mirrored one (0.63 and 0.51).
- Independent gwcs check: the lens centroid measured in one L2 calibrated exposure, converted with that exposure's own gwcs, is within 0.02″ of the listed coordinates.
- The skycells match Gaia DR3 to better than 0.01″.

**Recovery and completeness (honest limits).**
- The only lenscat lens on a selected galaxy in these fields, DESJ0352-4928 (a ring of r≈4.5″ around a group), is plainly visible in the Roman images. The automatic score did **not** flag it, because it lies outside the 0.8–3.4″ search zone: 0 of 1 recovered automatically.
- Fake arcs (r=1.0–2.5″) injected into real visit stamps and passed through the whole automatic stage reached the inspected list as follows in field 1062:
  - 75 % at 22 mag, 49 % at 24, 24 % at 25 and 4 % at 26 mag (AB, total arc light).
  - The null rate is 6 %.
- In field 1020 the rates were 76 / 63 / 32 / 5 %, with a null rate of 8 %.
- Losses during visual inspection are not quantified. No rotated-residual control run was made.

## Measured
| ID | RA, Dec (deg) | Lens | Feature | Seen in |
|---|---|---|---|---|
| **1062_A** | 58.92575, −48.95660 | F158 = 17.9 (Kron, AB), red, smooth elliptical; WISEA J035542.17-485723.6, no redshift | nearly complete ring r≈1.2″, bluer than the lens, two knotty arcs NE and S/SW | F062–F184, all 24 coadds |
| **1020_A** | 141.13832, +26.75652 | F158 = 17.6, z_spec = 0.419 (NED, WISEA J092433.17+264523.2) | thin arc r≈3.5″ SW, ~80° long, concentric with the lens, red (not seen in F062) | F087–F213, 12 of 14 coadds |

Positions are lens-galaxy centroids in ICRS from the L3 skycell WCS, checked against L2 gwcs to ≤0.02″.

## Inferred
- **1062_A:** a known galaxy-scale lens. The Euclid Q1 lens model, as quoted in the follow-up below, gives an Einstein radius of 1.24″, in line with the ring radius of about 1.2″ measured here.
- **1020_A:** at z_l = 0.419, an arc at 3.5″ would need a group-scale mass. Joshua Wolk points out in the follow-up below that the SDSS velocity dispersion of the galaxy (261.5 ± 29.2 km/s) predicts only about 1.0–1.5″ for an isolated lens. The arc is red and has no secure counter-image, so a shell (tidal) feature of the elliptical remains a real alternative.

We fitted no lens models and measured no source redshifts.

## Confidence
These are judgment calls, not computed probabilities.
- **1062_A:** known lens, no longer part of the claim.
- **1020_A: low to medium** (previously medium to medium-high). The arc is absent in F062, the velocity dispersion is too low for an isolated lens of this size, and a tidal shell explains it as well.

The batch false-positive rate is not known.

## Left out
- Nine further entries from the same search with lower confidence (one-sided arcs without counter-images, possible disc/ring features), plus about 13 weak ones. They are not claimed here.
- 1062_C (a thin arc seen in only one visit) does not pass our two-visit rule.
- Group- and cluster-scale arcs beyond 3.4″ were not searched systematically in the first pass; a wider search is under way.
- Lenses with Einstein radii below about 0.8″ and lensed quasars were not searched.

## Open questions
- A spectrum of the arc of 1020_A would settle it: the redshift must be higher than that of the galaxy.
- Lens model: does 1020_A need a group halo, and is there a group?
- Deeper F062 data of 1020_A would show whether the arc is really absent in the bluest filter.

## Reproduce
- `catalog.csv` lists both candidates and every check value quoted on this page.
- The search and check scripts are in the authors' working repository: `lenses2/tools` for the search and `lens_check/tools` for the checks, including check1.py, l2check.py and pvisit.py. They read the public S3 archive directly, data blocks only, via HTTP range requests.

## Corrections
- 2026-12-11: first draft (not yet submitted).
- 2026-12-25: 1062_A marked as known (Euclid Q1 lens EUCL J035542.18-485723.75) and removed from the claim; 1020_A is now the lead and its confidence is lowered. Thanks to Joshua Wolk (@WoshuaJolk), who found both problems in the follow-up audit of 2026-12-14.
