---
id: j065845-dwarf-nova-warm-companion-period-gap
name: "J065845.43-574348.3: a dwarf nova inside the period gap whose companion seems unusually hot"
short_description: "TESS, Gaia and ATLAS independently show the same rhythm in a dwarf nova whose companion seems unusually hot"
claim: "TESS, Gaia and ATLAS each find, on their own, the same 1.3151-hour wave in the quiet light of a faint star, a rhythm that Gaia DR4's own tables list too; TESS alone shows that two unequal waves make one cycle of 2.63025 hours, very probably the orbit, inside the period gap. TESS saw two short outbursts and ATLAS independently a third, long one, so the star is a dwarf nova. The wave and the colours suggest a companion hotter than usual, a candidate for an evolved donor; we know of no spectrum."
claim_type: new discovery
kind: dwarf nova
uat:
  - Dwarf novae
  - Cataclysmic variable stars
  - Ellipsoidal variable stars
  - Close binary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: dss
  figure: "findings/assets/j065845-dwarf-nova-warm-companion-period-gap/figure.webp"
  figure_caption: "Top: quiet light folded on the 2.63-hour orbit. TESS (10 sectors, 2020 to 2026), Gaia (70 visits, 2014 to 2020) and ATLAS (605 images, 2021 to 2026) show the same double wave in step. Bottom: a short outburst in TESS and the long one in ATLAS, which flared again five days after its main part. Brightness scale logarithmic. Bars: 1 standard error."
coords:
  ra_deg: 104.68928
  dec_deg: -57.73007
  epoch_mjd: null
identifiers:
  - "Gaia DR4 5483860113784288384"
  - "Gaia DR3 5483860113784288384"
  - "TIC 766139128"
  - "AllWISE J065845.43-574348.4"
  - "CatWISE2020 J065845.40-574348.3"
  - "SMSS J065845.44-574348.3"
summary_rows:
  - label: Orbit
    value: "2.630247 ± 0.000001 hours (0.1095936 d)"
    dim: "From 12 quiet TESS sectors, 2018 to 2026, confirmed in 8 others; very probably the orbit"
  - label: Double wave
    value: "± 12% in TESS and Gaia, ± 13% in ATLAS"
    dim: "Each telescope finds it by itself, at 1.3151 hours, half the orbit"
  - label: Outbursts
    value: "October 2020, December 2022, September 2025"
    dim: "Two short ones in TESS, about 3 magnitudes; a long one in ATLAS, about 3.5"
  - label: At rest
    value: "Gaia G 19.43, BP-RP 1.37"
    dim: "Gaia DR4"
  - label: Companion
    value: "about 4,200 K (3,900 to 4,700)"
    dim: "Estimate, if it fills its Roche lobe and gives most of the light"
  - label: Distance
    value: "1.3 kiloparsecs (1.1 to 1.7)"
    dim: "Gaia DR4 parallax; the older Gaia DR3 gave 0.8"
reproduce:
  command: "python3 findings/code/j065845-dwarf-nova-warm-companion-period-gap/verify.py"
  files:
    - path: findings/code/j065845-dwarf-nova-warm-companion-period-gap/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/j065845-dwarf-nova-warm-companion-period-gap/README.md
      label: "Data, method, tests and limits in more detail"
    - path: findings/code/j065845-dwarf-nova-warm-companion-period-gap/tess_quiet.csv
      label: "Quiet light in 12 TESS sectors, half-hour means"
    - path: findings/code/j065845-dwarf-nova-warm-companion-period-gap/tess_minima_by_sector.csv
      label: "Which minimum is deeper, sector by sector, with the 8 test sectors"
    - path: findings/code/j065845-dwarf-nova-warm-companion-period-gap/tess_folded.csv
      label: "TESS light through the orbit"
    - path: findings/code/j065845-dwarf-nova-warm-companion-period-gap/tess_outbursts.csv
      label: "Both TESS outbursts, two-hour medians"
    - path: findings/code/j065845-dwarf-nova-warm-companion-period-gap/gaia_epochs.csv
      label: "Gaia DR4 brightness of the star and its neighbour, visit by visit"
    - path: findings/code/j065845-dwarf-nova-warm-companion-period-gap/atlas.csv
      label: "ATLAS brightness of the star and its neighbour, image by image"
    - path: findings/code/j065845-dwarf-nova-warm-companion-period-gap/tess_photometry.py
      label: "How the TESS light was measured"
    - path: findings/code/j065845-dwarf-nova-warm-companion-period-gap/atlas_photometry.py
      label: "How the ATLAS images were measured"
    - path: findings/code/j065845-dwarf-nova-warm-companion-period-gap/companion.py
      label: "Size of the wave and temperature of the companion"
    - path: findings/code/j065845-dwarf-nova-warm-companion-period-gap/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/j065845-dwarf-nova-warm-companion-period-gap/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "TESS full-frame images, 22 sectors (MAST TESScut); Gaia DR4 epoch photometry; ATLAS images from Chile and South Africa (NASA PDS Small Bodies Node, CATCH); Gaia DR3; CatWISE2020; SkyMapper DR4"
credit:
  observed_by: "NASA TESS; ESA Gaia; ATLAS (University of Hawaii); SkyMapper; NASA WISE"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images; Gaia photometry: ESA/Gaia/DPAC"
  found_by: "Josh Ludan, with AI agents (Claude), in a search of TESS images for new sources"
data:
  survey: "TESS; Gaia; ATLAS"
  release: "TESS Sectors 3 to 98; Gaia DR4; ATLAS images in the NASA PDS, December 2021 to November 2026"
  usage_rules: "Public data. Credit NASA/MIT/TESS and MAST, ESA/Gaia/DPAC, ATLAS and the NASA PDS Small Bodies Node, SkyMapper, and CatWISE/IPAC"
known_check:
  date: "2026-12-23"
  sources: ["VSX (VizieR copy)", "VizieR", "Gaia DR4", "Gaia Science Alerts", "arXiv", "Zenodo", "Skydex"]
  result: "Gaia DR4 flags the star as variable, without a class; its table vari_classifier_feature lists the frequency of our wave, 18.2491 per day (1.3151 hours), with a false-alarm chance of about 1%. We found no earlier report of an outburst, of the 2.63-hour cycle or of a dwarf nova here. Nothing within 1 arcminute in VSX, Ritter and Kolb, Downes, GCVS, the ASAS-SN variable stars (II/366) or 20 published lists of cataclysmic variables (the ZTF and ATLAS catalogues of variable stars do not reach this far south); nothing within 2 arcminutes in the Gaia alerts. arXiv, Zenodo and Skydex: no hit. Not reached: SIMBAD, NED. Not searched: ASAS-SN light curves, the Transient Name Server. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Full log: findings/code/j065845-dwarf-nova-warm-companion-period-gap/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Gaia's latest release lists a 1.3-hour rhythm for this faint star, unexplained. Three telescopes now show the reason: it is a dwarf nova, a white dwarf feeding from a companion star, and that companion seems too hot for so tight an orbit.

## Introduction

In a dwarf nova, gas from the companion gathers in a disc that flares up now and then. Few have orbits between 2.15 and 3.18 hours, the "period gap", where the usual companion stops losing gas (Knigge et al. 2011, arXiv:1102.2440). Companions that had aged before they began to lose gas can keep feeding there and stay hotter, as in SDSS J0011-0647 (arXiv:1406.0553). They matter because some can end as extremely light white dwarfs or ultra-tight pairs (El-Badry et al. 2021, arXiv:2108.04255).

## Methods

We searched the quiet light in 12 TESS sectors, 70 Gaia visits and 605 public ATLAS images for a rhythm, each telescope by itself. Eight more TESS sectors, not used for the orbit, served as a test. The nearest similar star, 12.6 arcseconds away, was measured the same way.

## Results

**Three telescopes, one wave.** TESS, Gaia and ATLAS each return 1.3151 hours, in step within 3 minutes. Scrambled data come nowhere near, and the neighbour does not take part.

**Two waves make one cycle.** In TESS every second minimum is deeper on average, and it is the same one from 2018 to 2026. So a full cycle holds two waves: 2.63 hours. The eight test sectors agree, every one of them (7 standard errors together). Gaia and ATLAS lean the same way, together by more than 3 standard errors.

**Two telescopes, three outbursts.** TESS saw two short ones. ATLAS independently caught a long one: bright from 8 to 23 December 2022, and once more on the 28th (three images). Its light came from within 0.1 arcseconds of this star.

| Quantity | Value |
|---|---|
| Orbit | 0.10959361 ± 0.00000002 d |
| Deeper minimum (BJD, TDB) | 2459700.0074 ± 0.0004 |
| Half amplitude of the wave: TESS, Gaia, ATLAS | 12.4 ± 0.2 (scale good to a tenth), 12.0 ± 0.9, 13.4 ± 1.4% |
| Difference of the minima (TESS, average) | 8.5 ± 0.7% |
| TESS outbursts, October 2020 and September 2025 | about 4 days (start missed) and 5 days, peaks at TESS magnitude 15.6 and 15.7 |
| ATLAS outburst, December 2022 | 14 to 18 days, near magnitude 15.8 |

## Discussion

**Dwarf nova: firm. Orbit: very probable.** Stellar flares last hours, not days. A steady double wave with unequal minima is what a companion stretched by the white dwarf's pull shows as it turns. An orbit of 1.3151 hours would leave the alternating minima unexplained.

**A hot companion is suggested.** Even a star that fills all the room it has (its Roche lobe) makes a wave of only about 17%. The 12% seen mean that the companion gives most of the light, roughly two thirds or more. The colours then point to about 4,200 K (3,900 to 4,700); usual companions at the edges of the gap have 3,300 K. One that cool could not give so much red light without being brighter in the infrared than WISE measured; its wave would reach about 7% at most. That makes this one a candidate for an evolved donor.

**Limits.** All this assumes that the companion's shape alone makes the wave; a disc with a steady pattern of its own would weaken the case for a hot companion. Only TESS finds the 2.63 hours by itself. The long outburst resembles those of SU UMa stars, but ATLAS took too few images to look for their typical superhumps.

One red spectrum would decide: a 3,300 K star shows much deeper titanium oxide bands than one of 4,200 K. A night of velocities would then weigh the pair.
