---
id: at-2018maf-eclipsing-dwarf-nova-period-gap
name: "AT 2018maf: a dwarf nova with eclipses every 2.915 hours, inside the period gap"
short_description: "TESS and ZTF independently caught a faint star's 2024 outburst; TESS shows it eclipsed every 2.915 hours"
claim: "TESS recorded AT 2018maf flaring up by about 4 magnitudes in October 2024; ZTF independently saw the same outburst on 1 and 4 November. In TESS alone, the star is eclipsed every 2.914915 ± 0.000002 hours, in outburst and when quiet: a dwarf nova, in which a white dwarf feeds from a companion that passes in front of it. The orbit lies in the period gap, between about 2 and 3 hours, where comparatively few such pairs are known; no spectrum is known to us."
claim_type: new discovery
kind: eclipsing dwarf nova
uat:
  - Dwarf novae
  - Eclipsing binary stars
  - Cataclysmic variable stars
  - White dwarf stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 45
  survey: legacy
  figure: "findings/assets/at-2018maf-eclipsing-dwarf-nova-period-gap/figure.webp"
  figure_caption: "Top: the outburst of 2024 in TESS (three-hour medians) and ZTF (squares, one scale factor for all). Middle: TESS light from that outburst folded on the 2.9149-hour orbit, slow changes removed. Bottom: the quiet days of 21 TESS sectors on the same clock, on a ten times finer scale: two humps and an eclipse. Grey: the range of 8 empty places measured the same way. Bars: 1 standard error."
coords:
  ra_deg: 271.964399
  dec_deg: 65.159863
  epoch_mjd: null
identifiers:
  - "AT 2018maf"
  - "ZTF18ablookq"
  - "Gaia DR4 2161604714490529536"
summary_rows:
  - label: Orbit
    value: "2.914915 ± 0.000002 hours (0.1214548 d)"
    dim: "From eclipses and humps in TESS, 2021 to 2024"
  - label: Outbursts
    value: "about 4 magnitudes, roughly one every year or two"
    dim: "ZTF: 2018, 2021 (one image), 2022, 2024; TESS: 2022 and 2024"
  - label: Eclipse
    value: "11.5 minutes wide"
    dim: "Takes away about a fifth of the outburst light"
  - label: Place among such pairs
    value: "inside the period gap (2.15 to 3.18 hours)"
    dim: "VSX lists 13 eclipsing dwarf novae there, out of nearly 200"
  - label: Quiet star
    value: "magnitude G 20.7"
    dim: "Gaia DR4; a steady star of magnitude 16.2 lies 0.73 arcseconds away"
reproduce:
  command: "python3 findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/verify.py"
  files:
    - path: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/README.md
      label: "Data, method, tests and limits in more detail"
    - path: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/tess_s85.csv
      label: "Light of the star in TESS around the outburst of 2024"
    - path: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/tess_s48.csv
      label: "The same for the outburst of 2022"
    - path: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/tess_quiet_by_sector.csv
      label: "Quiet days of 21 TESS sectors, folded sector by sector"
    - path: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/tess_quiet_folded.csv
      label: "All quiet days folded, with 8 empty places"
    - path: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/ztf.csv
      label: "ZTF brightness, image by image, neighbour taken off"
    - path: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/ztf_alert_positions.csv
      label: "Places of the outbursts in ZTF difference images"
    - path: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/gaia_dr4_star.csv
      label: "Gaia DR4 magnitudes of the quiet star"
    - path: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/known_gap_dwarf_novae.csv
      label: "Eclipsing dwarf novae in the period gap (VSX)"
    - path: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/tess_photometry.py
      label: "How the TESS light curves were measured"
    - path: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/make_tables.py
      label: "How the TESS tables were made"
    - path: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/ztf_photometry.py
      label: "How the neighbour was taken off the ZTF light curves"
    - path: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "TESS full-frame images, 21 sectors from 40 to 85 (MAST TESScut); ZTF light curves (IRSA); ZTF alerts (ALeRCE); Gaia DR4; VSX (VizieR copy)"
credit:
  observed_by: "NASA TESS; Zwicky Transient Facility; ESA Gaia"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images and light curves; quiet magnitude: Gaia DR4"
  found_by: "ZTF (outburst of 2018, AT 2018maf); class from its light curve: ALeRCE; eclipses and orbit: Josh Ludan, with AI agents (Claude), in a search of TESS images"
data:
  survey: "TESS; ZTF; Gaia"
  release: "TESS Sectors 40 to 85; ZTF light curves to October 2025; Gaia DR4"
  usage_rules: "Public data. Credit NASA/MIT/TESS and MAST, ZTF (Caltech/IPAC, NSF) and IRSA, ALeRCE, ESA/Gaia/DPAC, AAVSO VSX and VizieR"
known_check:
  date: "2026-12-23"
  sources: ["VSX (VizieR copy)", "VizieR", "Gaia DR4", "ALeRCE", "Latest Supernovae list", "arXiv", "Zenodo", "Skydex"]
  result: "The outburst of 2018 is known as AT 2018maf (ZTF18ablookq), type unknown; ALeRCE's newer light-curve classifier gives CV/Nova with probability 0.98; another one also ranks it first, but with 0.16. We found no earlier report of eclipses or of an orbital period. Nothing at its place in VSX, Ritter and Kolb, Downes, GCVS, the ZTF periodic variables (J/ApJS/249/18), the ASAS-SN variable stars (II/366), the ATLAS variable stars, the ZTF, CRTS and SDSS lists of cataclysmic variables, the TESS and Gaia lists of eclipsing binaries, three Zenodo tables of eclipsing binaries or Skydex. Gaia DR4 calls the star variable, class 'other', without a period. arXiv and Zenodo: no hit for its names. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD. Full log: findings/code/at-2018maf-eclipsing-dwarf-nova-period-gap/searches.json."
reported_to: "not yet"
---

## Plain-language summary

ZTF saw this star flare up in August 2018; it was listed as AT 2018maf, type unknown. ALeRCE's newer light-curve classifier (Cabrera-Vives et al. 2024, arXiv:2405.03078) calls it a cataclysmic variable with probability 0.98. TESS shows what it is: a white dwarf feeding from a companion that passes in front of it every 2.915 hours.

## Introduction

In a dwarf nova, gas from the companion gathers in a disc that flares up now and then. Comparatively few of these pairs have orbits between 2.15 and 3.18 hours, the "period gap" (Knigge et al. 2011, arXiv:1102.2440), where the companion is thought to shrink a little and stop feeding the white dwarf. Eclipses let astronomers weigh both stars.

## Methods

We measured the star, and 8 empty places nearby, in TESS images from 21 sectors (2021 to 2024). TESS and ZTF blend it with a steady star of magnitude 16.2, 0.73 arcseconds away, whose light we took off.

## Results

**Two telescopes saw the outburst.** TESS caught the rise, the peak near magnitude 16.7 on 31 October 2024 and the fading over five days. ZTF independently shows the star at r 16.78 on 1 November and g 18.21 on 4 November, matching the TESS curve.

**TESS alone shows the eclipses.** A blind search of that outburst finds a dip every 2.9 hours at 12 sigma; the empty places reach at most 5.6. The quiet days alone show the same orbit, with two humps and an eclipse; before August 2022 only the humps are certain. Their clock predicts the 2024 eclipses to within a minute and those of an outburst in February 2022 to about 3 minutes.

| Quantity | Value |
|---|---|
| Orbit | 2.914915 ± 0.000002 hours |
| Mid-eclipse (BJD, TDB) | 2459799.9995 ± 0.0007 |
| Width at half depth, in outburst | 11.5 ± 1.5 minutes |
| Outburst light taken away | about 16% near the peak, 30% when faded to a third |
| Eclipse depth, outburst and quiet | 3.9 ± 0.4 and 0.3 ± 0.05 TESS electrons per second |
| Brightest (ZTF, 4 August 2018) | g 16.72 |
| Quiet (Gaia DR4) | G 20.7 |

## Discussion

**The faint star is eclipsed, not its neighbour.** The dips grow about tenfold with the outburst, which a steady star in the same pixel cannot imitate. Gaia DR4 separates the two and finds the neighbour constant to 0.4%. ZTF places the outbursts 0.1 arcseconds from the faint star. TESS itself cannot split the pair, but the eclipsed light lies within about 3 arcseconds of it, clear of the next star, 9 arcseconds away.

**The class rests on light curves.** Blue outbursts of about 4 magnitudes, roughly one every year or two, and eclipses fit a dwarf nova; we know of no spectrum.

**An uncommon orbit.** VSX lists 13 eclipsing dwarf novae in the gap, out of nearly 200, and only three above 2.7 hours. In one of the 13, V1239 Her, eclipses revealed a companion too light for its orbit and too warm for its mass, probably aged before it began feeding its partner (Littlefair et al. 2006, arXiv:astro-ph/0607056). AT 2018maf can be put to the same test.

**Limits.** No second telescope firmly shows the eclipses: of ZTF's 14 images in outburst, only a lone one from 2021 falls within 5 minutes of mid-eclipse. The 2024 eclipses alone give a slightly longer period, 2.9159 ± 0.0005 hours, which may be chance. Gaia gives no useful distance.

The clock is still good to about two minutes. In the next outburst, a fast camera on a 2-metre telescope could record the eclipses in several colours. Weighing both stars needs the quiet star, in images sharp enough to split the pair, such as Hubble's.
