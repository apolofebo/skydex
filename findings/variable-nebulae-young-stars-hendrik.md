---
id: variable-nebulae-young-stars-hendrik
name: '5 changing nebulae around young stars (lead: IRAS 16596-4012)'
batch_count: 5
short_description: Infrared nebulae of young stars that brightened, faded or changed their light pattern from 2010 to 2019
claim: Five nebulae around young stars changed their infrared brightness by factors of 1.9 to 2.8 in VISTA Ks images from 2010 to 2019. In the lead IRAS 16596-4012 (RA 255.77486, Dec -40.29004) the nebula doubled its brightness between 2012 and 2017, and its bright patch moved about 9 arcsec west between 2014 and 2019. A light echo, a moving shadow or several light sources could explain it. No report of the changes was found.
claim_type: new discovery
status: candidate
kind: variable-nebulae
uat:
- Reflection nebulae
- Young stellar objects
- Star formation
- Infrared astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-24'
viewer: data-plot
images:
  cutout: findings/assets/variable-nebulae-young-stars-hendrik/lead_2012.webp
  cutouts:
  - src: findings/assets/variable-nebulae-young-stars-hendrik/lead_2012.webp
    label: IRAS 16596-4012, VISTA Ks, 2012 (N up, E left, 36 arcsec)
  - src: findings/assets/variable-nebulae-young-stars-hendrik/lead_2016.webp
    label: IRAS 16596-4012, VISTA Ks, 2016 (same scale)
  - src: findings/assets/variable-nebulae-young-stars-hendrik/lead_difference.webp
    label: IRAS 16596-4012, 2016 minus 2012 (red = brighter)
  cutout_label: IRAS 16596-4012, VISTA Ks, 2012 (N up, E left, 36 arcsec)
  crosshair: false
  fov_arcsec: 36
  survey: auto
coords:
  ra_deg: 255.77486
  dec_deg: -40.29004
  epoch_mjd: null
identifiers:
- IRAS 16596-4012
- AGAL G350.726-00.297
- IRAS 17195-3811
- IRAS 17527-2439
- EGO G004.83+0.23
- AGAL G336.288-01.254
summary_rows:
- label: 'lead: IRAS 16596-4012'
  value: Ks brightness 0.81 (2012) → 1.55 (2017) → 1.18 (2019)
  dim: 60 images; bright patch moves about 9 arcsec west
- label: AGAL G350.726-00.297
  value: Ks 1.66 (2010) → 0.62 (2016), then constant
  dim: newly lit after 1998/99, then fading
- label: IRAS 17195-3811
  value: Ks 1.19 (2010), 0.56 (2012), 1.56 (2019)
  dim: fades and returns
- label: IRAS 17527-2439
  value: Ks 1.27 (2011), 0.88 (2013), 1.20 (2014), 0.53 (2018)
  dim: arc fades, more strongly at short wavelengths
- label: AGAL G336.288-01.254
  value: Ks 1.70 (2010) → 0.94 (2013), then constant
  dim: fades after an outburst that was not observed
- label: control
  value: scatter within two days 3 to 8%; over the years 24 to 37%
  dim: '200 control areas: one also variable (field of IRAS 17527-2439)'
viewer_data:
  export_pill: 5 changing nebulae · lead IRAS 16596-4012
  plot:
    mode: timeseries
    x_label: Year
    y_label: Ks brightness of the nebula (own mean = 1)
    y_ref: 1
    legend_pos: top-left
    series:
    - label: IRAS 16596-4012
      color: '#c8432b'
      style: points
      points:
      - - 2010.24
        - 0.86
      - - 2011.51
        - 0.81
      - - 2012.51
        - 0.81
      - - 2013.56
        - 0.85
      - - 2014.57
        - 1.17
      - - 2015.54
        - 1.45
      - - 2016.54
        - 1.52
      - - 2017.48
        - 1.55
      - - 2018.29
        - 1.23
      - - 2019.63
        - 1.18
    - label: AGAL G350.726-00.297
      color: '#2b6cc8'
      style: points
      points:
      - - 2010.5
        - 1.66
      - - 2011.46
        - 1.45
      - - 2012.52
        - 1.31
      - - 2013.57
        - 1.23
      - - 2014.56
        - 0.95
      - - 2015.56
        - 0.76
      - - 2016.53
        - 0.62
      - - 2017.5
        - 0.64
      - - 2018.49
        - 0.66
    - label: IRAS 17195-3811
      color: '#2f8f5b'
      style: points
      points:
      - - 2010.42
        - 1.19
      - - 2011.53
        - 0.79
      - - 2012.5
        - 0.56
      - - 2013.6
        - 0.59
      - - 2014.54
        - 0.82
      - - 2015.52
        - 1.08
      - - 2016.54
        - 1.12
      - - 2017.47
        - 1.11
      - - 2018.38
        - 1.44
      - - 2019.69
        - 1.56
    - label: IRAS 17527-2439
      color: '#b7791f'
      style: points
      points:
      - - 2010.42
        - 1.0
      - - 2011.7
        - 1.27
      - - 2012.54
        - 1.0
      - - 2013.48
        - 0.88
      - - 2014.54
        - 1.2
      - - 2015.65
        - 1.08
      - - 2016.53
        - 0.96
      - - 2017.48
        - 0.71
      - - 2018.5
        - 0.53
    - label: AGAL G336.288-01.254
      color: '#7a4bb5'
      style: points
      points:
      - - 2010.3
        - 1.7
      - - 2011.44
        - 1.57
      - - 2012.29
        - 1.45
      - - 2013.49
        - 0.94
      - - 2014.55
        - 0.94
      - - 2015.48
        - 0.97
      - - 2016.52
        - 0.99
      - - 2017.48
        - 0.88
      - - 2018.35
        - 0.92
      - - 2019.57
        - 0.93
reproduce:
  command: python3 findings/code/variable-nebulae-young-stars-hendrik/analyze.py
  files:
  - path: findings/code/variable-nebulae-young-stars-hendrik/analyze.py
    label: Per-object summary of all measurements
  - path: findings/code/variable-nebulae-young-stars-hendrik/photometry.csv
    label: All measurements used, with limits and sources
  - path: findings/code/variable-nebulae-young-stars-hendrik/catalog.csv
    label: Machine-readable list of the objects
  - path: findings/code/variable-nebulae-young-stars-hendrik/README.md
    label: Column meanings and origin of each number
  repo: null
  data_inputs: ESO VISTA VVV/VVVX images in J, H and Ks (2010-2019); 2MASS images (1998/99).
credit:
  observed_by: ESO VISTA (VVV, VVVX) and 2MASS teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: ESO VVV/VVVX; 2MASS
  release: public products as of 24 December 2026
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-25'
  sources:
  - Skydex main and all pull-request heads (positions and names)
  - AAVSO VSX (10 arcsec)
  - NED
  - SIMBAD (mirror, 24 December)
  - arXiv and web search
  - Teixeira et al. 2018 (arXiv 1809.04882)
  result: All five are catalogued as young stars, outflows or dust cores. No report of a change in the nebulae was found. The driving stars of IRAS 17195-3811 (G349.63-1.10, G349.64-1.09) and IRAS 17527-2439 (G4.83+0.23) were studied as variable stars by Teixeira et al. 2018.
reported_to: not yet
---

## Evidence
- **Many images.** Each nebula has 56 to 60 VISTA images in Ks, calibrated on field stars. Images taken within two days agree to 3 to 8%.
- **Order in time.** Shuffling the images almost never gives such an orderly change (p below 0.0001 for each nebula).
- **Control areas.** Of 40 areas measured the same way in each field, none varied in four fields and one did in the field of IRAS 17527-2439.
- **Second instrument.** 2MASS images of 1998/99 support the changes in AGAL G350.726-00.297, IRAS 17195-3811 and AGAL G336.288-01.254.
- **Warning.** The raw list of the search holds nearly as many hits with shuffled images (277) as with real ones (300). Only the individual checks above carry the claim.

## Measured
All values are the brightness of the nebula relative to its own mean in that band.

| Nebula | RA, Dec (ICRS) | Ks, VISTA | 2MASS 1998/99 | Other bands | Behaviour |
|---|---|---|---|---|---|
| IRAS 16596-4012 | 255.77486 -40.29004 | 0.81 (2012) to 1.55 (2017), 1.18 (2019) | 0.92 ± 0.07 | H 0.89 (2010) to 1.19 (2015) | brightens; the bright patch moves about 9 arcsec west from 2014 to 2019 |
| AGAL G350.726-00.297 | 260.69859 -36.88797 | 1.66 (2010) to 0.62 (2016), then constant | 0.22 ± 0.10 | H 2.26 (2010) to 0.80 (2015) | newly lit after 1998/99, then fading |
| IRAS 17195-3811 | 260.75104 -38.23113 | 1.19 (2010), 0.56 (2012), 1.56 (2019) | 2.01 ± 0.06 (0.41 in 2012 at the same sharpness) | J and H fall and rise too | fades and returns |
| IRAS 17527-2439 | 268.95904 -24.67065 | 1.27 (2011), 0.88 (2013), 1.20 (2014), 0.53 (2018) | 0.84 ± 0.10 | H 1.02 (2015) to 0.15 (2018) | arc fades, more strongly at short wavelengths |
| AGAL G336.288-01.254 | 249.54984 -48.86866 | 1.70 (2010) to 0.94 (2013), then constant | 2.26 ± 0.12 | H 1.37 (2010) to 0.62 (2015) | fades after an outburst that was not observed |

## Inferred
- **The dust is not changing; its lighting is.** Nebulae of this size cannot rearrange within a few years, but starlight on them can.
- **IRAS 16596-4012.** The centre of the brightening moved about 9 arcsec west in five years, on average 1.8 arcsec per year or 0.03 times the speed of light for each kiloparsec of distance. The distance was not determined. A light echo, the shadow of moving dust near the star, or several sources are possible.
- **IRAS 17527-2439** fades more at short wavelengths, which fits dust moving in front of its star.
- **AGAL G350.726-00.297 and AGAL G336.288-01.254** fit the end of an outburst of the young star inside.

## Confidence
Judgment calls, not computed probabilities.
- **The nebulae changed:** high for all five.
- **Not reported before:** medium to high.
- **The cause:** open in every case.

## Left out
- Eight further nebulae seen by VISTA that are weaker or harder to separate from variable stars.
- Four nebulae seen by Hubble, because Hubble programmes 17086 and 17928 already study them.

## Open questions
- **What moves in IRAS 16596-4012?** New images would show whether the pattern continues west.
- **The light sources** inside the nebulae were not identified.
- **Nothing after 2019** was examined.

## Reproduce
- `python3 findings/code/variable-nebulae-young-stars-hendrik/analyze.py` prints the range of each nebula from `photometry.csv`.

## Corrections
- None yet.
