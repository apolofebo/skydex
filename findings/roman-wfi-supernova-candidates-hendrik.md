---
id: roman-wfi-supernova-candidates-hendrik
name: '9 Roman supernova candidates (lead: Roman J173514.8+733304)'
batch_count: 9
short_description: Nine new or fading point sources next to galaxies in Roman images of December 2026
claim: 'Candidates: nine transients in public Roman WFI images of programmes 1084 and 1042, taken from October to 23 December 2026. The lead Roman J173514.8+733304 (RA 263.81188, Dec +73.55126), 0.9 arcsec from the nucleus of an edge-on galaxy, rose in F087 from 0.70 to 1.98 µJy between 6 and 22 December. Six more rose and two faded. All are point-like in the difference images and appear at more than one detector position. Position, shape and light curves suggest supernovae; one could be a nuclear flare. There are no spectra. None is in the TNS lists saved on 24 December 2026; TNS was not queried again.'
claim_type: new discovery
status: candidate
kind: transient-candidates
uat:
- Supernovae
- Transient sources
- Time domain astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-24'
viewer: data-plot
images:
  cutout: findings/assets/roman-wfi-supernova-candidates-hendrik/lead_before.webp
  cutouts:
  - src: findings/assets/roman-wfi-supernova-candidates-hendrik/lead_before.webp
    label: J173514.8+733304, F087, 6 December 2026 (N up, E left, 8.9 arcsec)
  - src: findings/assets/roman-wfi-supernova-candidates-hendrik/lead_after.webp
    label: J173514.8+733304, F087, 22 December 2026 (same scale)
  - src: findings/assets/roman-wfi-supernova-candidates-hendrik/lead_difference.webp
    label: J173514.8+733304, F087, difference 22 minus 6 December
  cutout_label: J173514.8+733304, F087, 6 December 2026 (N up, E left, 8.9 arcsec)
  crosshair: false
  fov_arcsec: 8.9
  survey: auto
coords:
  ra_deg: 263.81188
  dec_deg: 73.55126
  epoch_mjd: null
identifiers:
- Roman J173514.8+733304
- Roman J173059.0+725600
- Roman J173819.0+725017
- Roman J174311.7+730446
- Roman J173836.1+723739
- Roman J175048.3+645114
- Roman J175251.7+645329
- Roman J175412.4+644913
- Roman J175416.3+644802
summary_rows:
- label: 'lead: J173514.8+733304'
  value: F087 0.70 → 1.98 µJy (6 → 22 Dec)
  dim: F158 1.02 → 1.65 µJy; F062 2.18 µJy on 22 Dec, blue
- label: four more in programme 1084
  value: three rose, one faded
  dim: near RA 262.7 to 265.8, Dec +72.6 to +73.1
- label: four in programme 1042
  value: three rose, one faded
  dim: near RA 267.7 to 268.6, Dec +64.8 to +64.9
- label: false-alarm check
  value: 0 confirmed among 201 (1084) and 396 (1042) normal galaxies
  dim: same roll angle; a change of roll angle creates false hits near bright stars
- label: not done
  value: no spectra; TNS lists of 24 Dec only
  dim: ''
viewer_data:
  export_pill: 9 Roman supernova candidates · lead J173514.8+733304
  plot:
    mode: timeseries
    x_label: Days since 1 October 2026
    y_label: Flux (µJy, 3-pixel aperture)
    legend_pos: top-left
    series:
    - label: J173514.8+733304 F087
      color: '#c8432b'
      style: points
      points:
      - - 66
        - 0.699
        - 0.021
      - - 82
        - 1.984
        - 0.028
    - label: J173514.8+733304 F158
      color: '#555555'
      style: points
      points:
      - - 36
        - 1.085
        - 0.034
      - - 67
        - 1.016
        - 0.019
      - - 82
        - 1.65
        - 0.03
    - label: J173059.0+725600 F087
      color: '#2b6cc8'
      style: points
      points:
      - - 13
        - 0.29
        - 0.012
      - - 66
        - 0.427
        - 0.011
      - - 82
        - 0.691
        - 0.012
    - label: J174311.7+730446 F087
      color: '#2f8f5b'
      style: points
      points:
      - - 66
        - 0.109
        - 0.012
      - - 82
        - 0.261
        - 0.014
    - label: J175048.3+645114 F062
      color: '#b7791f'
      style: points
      points:
      - - 26
        - 0.726
        - 0.064
      - - 36
        - 0.739
        - 0.046
      - - 41
        - 0.77
        - 0.061
      - - 45
        - 0.64
        - 0.057
      - - 48
        - 0.644
        - 0.058
      - - 60
        - 0.698
        - 0.078
      - - 61
        - 0.823
        - 0.086
      - - 66
        - 0.729
        - 0.06
      - - 74
        - 0.713
        - 0.084
      - - 77
        - 1.146
        - 0.065
      - - 83
        - 1.39
        - 0.061
    - label: J175251.7+645329 F062
      color: '#7a4bb5'
      style: points
      points:
      - - 23
        - 0.16
        - 0.034
      - - 26
        - 0.226
        - 0.02
      - - 31
        - 0.377
        - 0.039
      - - 36
        - 0.232
        - 0.018
      - - 41
        - 0.245
        - 0.024
      - - 45
        - 0.305
        - 0.045
      - - 48
        - 0.236
        - 0.034
      - - 60
        - 0.232
        - 0.021
      - - 61
        - 0.259
        - 0.035
      - - 66
        - 0.245
        - 0.018
      - - 74
        - 0.225
        - 0.04
      - - 77
        - 0.24
        - 0.019
      - - 83
        - 0.387
        - 0.027
    - label: J175412.4+644913 F062
      color: '#0f8a8a'
      style: points
      points:
      - - 23
        - 0.122
        - 0.029
      - - 26
        - 0.075
        - 0.033
      - - 31
        - 0.051
        - 0.031
      - - 36
        - 0.057
        - 0.031
      - - 41
        - 0.108
        - 0.019
      - - 48
        - 0.056
        - 0.03
      - - 60
        - 0.082
        - 0.022
      - - 61
        - 0.1
        - 0.028
      - - 66
        - 0.099
        - 0.043
      - - 77
        - 0.271
        - 0.048
      - - 83
        - 0.268
        - 0.034
    - label: J175416.3+644802 F062
      color: '#c2417a'
      style: points
      points:
      - - 23
        - 1.5
        - 0.048
      - - 26
        - 1.577
        - 0.04
      - - 31
        - 1.641
        - 0.051
      - - 36
        - 1.493
        - 0.026
      - - 41
        - 1.31
        - 0.043
      - - 48
        - 1.233
        - 0.035
      - - 60
        - 1.065
        - 0.073
      - - 66
        - 0.893
        - 0.059
      - - 77
        - 0.789
        - 0.041
      - - 83
        - 0.681
        - 0.04
reproduce:
  command: python3 findings/code/roman-wfi-supernova-candidates-hendrik/analyze.py
  files:
  - path: findings/code/roman-wfi-supernova-candidates-hendrik/analyze.py
    label: Per-object summary of all measurements
  - path: findings/code/roman-wfi-supernova-candidates-hendrik/photometry.csv
    label: All measurements used, with limits and sources
  - path: findings/code/roman-wfi-supernova-candidates-hendrik/catalog.csv
    label: Machine-readable list of the objects
  - path: findings/code/roman-wfi-supernova-candidates-hendrik/README.md
    label: Column meanings and origin of each number
  repo: null
  data_inputs: Roman WFI calibrated exposures of programmes 1084 (F062, F087, F158) and 1042 (F062, F146, F184), MAST, up to 23 December 2026.
credit:
  observed_by: Nancy Grace Roman Space Telescope, WFI
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: Roman WFI programmes 1084 and 1042
  release: public MAST products as of 23 December 2026
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-25'
  sources:
  - Skydex main and all pull-request heads (positions)
  - TNS lists saved on 24 December 2026
  - SIMBAD (mirror, 24 December)
  - AAVSO VSX
  - NED
  - ALeRCE/ZTF
  result: No earlier report within 10 arcsec, except NED infrared galaxy entries for three of the hosts. TNS was not queried live (403).
reported_to: not yet
---

## Evidence
- **Repeated detections.** Each source is seen in at least two exposures per epoch and at two or more detector positions. Hot pixels, cosmic rays and afterglow of the detector do not do that.
- **Point-like.** The difference images show a single point source beside or on a galaxy.
- **Null control.** The same test confirmed none of 201 normal galaxies in programme 1084 and none of 396 in programme 1042 at equal roll angle.
- **Sensitivity.** Of artificial sources with 25.0 to 25.5 mag, 95% were recovered in programme 1084 and all 13 in programme 1042.
- **Known events recovered.** The search found AT 2026anyo, AT 2026apny and AT 2026anyn again.

## Measured
Fluxes are in µJy in a 3-pixel aperture without aperture correction. They include galaxy light, so the change matters, not the absolute value. Dates are month-day of 2026.

| Roman | RA, Dec (ICRS) | Change | Reading | Notes |
|---|---|---|---|---|
| J173514.8+733304 | 263.81188 +73.55126 | F087 0.70 (12-06) to 1.98 (12-22) µJy | supernova candidate | 0.9 arcsec from the nucleus of an edge-on galaxy (photometric z 0.32 +- 0.07); one night after the rise |
| J173059.0+725600 | 262.74597 +72.93350 | F087 0.29 (10-14) to 0.69 (12-22) µJy | supernova candidate | 0.5 arcsec from the nucleus of a round galaxy; rises over three epochs; F158 blended with the nucleus |
| J173819.0+725017 | 264.57927 +72.83816 | F087 0.14 (12-06) to 0.57 (12-22) µJy | supernova or nuclear flare candidate | 0.1-0.25 arcsec from the brightest point of a faint galaxy; nuclear flare not excluded |
| J174311.7+730446 | 265.79900 +73.07956 | F087 0.11 (12-06) to 0.26 (12-22) µJy | supernova candidate | steady rise in F158 since November; host barely visible; two exposures per filter on 22 December |
| J173836.1+723739 | 264.65080 +72.62773 | F087 1.04 (12-06) to 0.82 (12-22) µJy | fading supernova candidate | 0.55 arcsec from the nucleus; maximum not observed |
| J175048.3+645114 | 267.70163 +64.85411 | F062 0.73 (10-27) to 1.39 (12-23) µJy | supernova candidate | in the arm of a spiral galaxy; rises over two epochs; two exposures per epoch |
| J175251.7+645329 | 268.21555 +64.89159 | F062 0.24 (12-17) to 0.39 (12-23) µJy | very young supernova candidate | constant to 17 December, brighter on 23 December; one epoch after the rise; F062 is noisier on 1 and 15 November |
| J175412.4+644913 | 268.55186 +64.82051 | F062 0.10 (12-06) to 0.27 (12-23) µJy | supernova candidate | very faint host; brighter on 17 and 23 December; F184 shows no clear change; roll angle changed between 6 and 17 December |
| J175416.3+644802 | 268.56828 +64.80061 | F062 1.64 (11-01) to 0.68 (12-23) µJy | fading supernova candidate | next to a galaxy; fades and turns redder; the rise came before the first epoch |

## Inferred
- **Supernovae** fit best: point sources next to galaxies that rise within weeks or fade while turning redder.
- **J173819.0+725017** lies almost on the brightest point of its galaxy, so a flare of the nucleus is possible too.
- No type can be given without spectra.

## Confidence
Judgment calls, not computed probabilities.
- **Real change:** high for all nine.
- **Supernova:** high for eight, open for J173819.0+725017.
- **Not reported before:** medium, because TNS was only compared with lists saved on 24 December.

## Left out
- Nine further candidates with a small change, a detection below 5 sigma in single filters, or a position close to the galaxy nucleus.
- About 50 sources that vanished between 6 and 22 December: very probably detector afterglow.

## Open questions
- **Next Roman visits** will show whether the young ones keep rising. J175251.7+645329 had brightened only at the last epoch.
- **Spectra or redshifts** of the host galaxies would give the distances and true brightnesses.

## Reproduce
- `python3 findings/code/roman-wfi-supernova-candidates-hendrik/analyze.py` prints the range per source and filter from `photometry.csv`.

## Corrections
- None yet.
