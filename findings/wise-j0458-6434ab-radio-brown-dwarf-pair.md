---
id: wise-j0458-6434ab-radio-brown-dwarf-pair
name: "WISE J0458+6434AB: radio waves from a pair of cold brown dwarfs (T8.5 + T9) at 9.2 parsecs, detected by LOFAR and the VLA"
batch_count: null
short_description: "LOFAR and the VLA independently detected radio waves from a brown dwarf pair, among the coolest known to emit them"
claim: "LOFAR (144 MHz, circularly polarised, −0.37 ± 0.06 mJy) and the VLA (3 GHz, 0.42 ± 0.07 mJy on average, moving with the pair) independently detected radio waves from WISE J0458+6434AB, a T8.5 + T9 brown dwarf pair at 9.2 parsecs. It is the latest in type of the ten T dwarf systems with a radio detection that we know of; which of the two dwarfs emits is unknown."
claim_type: new discovery
kind: radio emission of cold brown dwarfs
uat:
  - T dwarfs
  - Brown dwarfs
  - Magnetospheric radio emissions
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/wise-j0458-6434ab-radio-brown-dwarf-pair/figure.webp"
  figure_caption: "Dark is bright; the open cross marks where the pair should be on that date. Top left: circularly polarised signal in four LOFAR images added together (sign reversed). Top middle: four VLA images added along the path of the pair. Top right: measured radio positions with 1 standard error, on the path of the pair since 2010. Below: the VLA date by date; in 2020 the pair was fainter than 0.44 mJy."
coords:
  ra_deg: 74.72630
  dec_deg: 64.58218
  epoch_mjd: null
identifiers:
  - "WISE J0458+6434AB"
  - "WISEP J045853.90+643452.6"
  - "WISEPA J045853.89+643452.9"
  - "WISE J045853.90+643451.9"
  - "WISEA J045853.91+643452.6"
  - "CWISE J045854.08+643454.1"
  - "CNS5 1242"
  - "WDS J04589+6435AB"
  - "ILTJ045854.31+643455.8"
summary_rows:
  - label: LOFAR, 144 MHz
    value: "−0.37 ± 0.06 mJy circular"
    dim: "0.90 ± 0.09 mJy in total light; about 40 to 55 percent polarised"
  - label: VLA, 3 GHz
    value: "0.42 ± 0.07 mJy"
    dim: "mean of 2017, 2020, 2023 and 2025; not seen in 2020"
  - label: Motion of the VLA source
    value: "0.25 east, 0.34 north"
    dim: "arcsec per year; the pair moves 0.22 and 0.30"
  - label: Rank
    value: "latest type of ten"
    dim: "before it: WISE J0623−0456 and WISE J1517+0529, both T8"
  - label: Which dwarf emits
    value: "unknown"
    dim: "0.3 arcsec apart, not separated in these images"
reproduce:
  command: "python3 findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/verify.py"
  files:
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/verify.py
      label: "Recomputes every quoted number in seconds (standard library)"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/vla_epochs.csv
      label: "VLA: brightness at the expected place on each date"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/vla_tests.csv
      label: "VLA: all dates together, motion, empty tracks"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/vla_stack.csv
      label: "VLA image added along the path of the pair, as numbers"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/vla_dates.csv
      label: "VLA images of the four dates, as numbers"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/lofar_epochs.csv
      label: "LOFAR: total light, circular polarisation and leakage in four images"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/lofar_tests.csv
      label: "LOFAR: the four images together, and empty places"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/lofar_stack.csv
      label: "LOFAR image of the pair, as numbers"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/lotss_sources_1deg.csv
      label: "LoTSS DR3 sources within 1 degree, for the chance of a random match"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/radio_t_dwarfs.csv
      label: "T dwarfs with a radio detection in print, with references"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/track.py
      label: "Expected place of the pair on a date"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/fetch_lofar.py
      label: "Reads the rows needed from the public LOFAR images"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/measure_lofar.py
      label: "From the LOFAR images to the tables"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/measure_vla.py
      label: "From the VLA images to the tables"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/export_vla_dates.py
      label: "Cuts the four VLA images for the figure"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "LoTSS DR3 images of pointings P072+64, P072+67, P078+64, P078+67 (repository.surf.nl) and catalogue (vo.astron.nl); VLASS quick-look images 1.1, 2.1, 3.1, 4.1 of tile T26t04 (CADC)"
credit:
  observed_by: "LOFAR (LoTSS); NSF Karl G. Jansky Very Large Array (VLASS)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images"
  found_by: "The pair: WISE and Keck (arXiv:1011.2279, arXiv:1106.3142). Its radio emission: Josh Ludan, with AI agents (Claude)"
data:
  survey: "LOFAR Two-metre Sky Survey; VLA Sky Survey"
  release: "LoTSS DR3; VLASS epochs 1.1, 2.1, 3.1, 4.1 (quick look)"
  usage_rules: "Public data. Cite LoTSS DR3 (arXiv:2602.15949), VLASS and the NRAO, and the CADC"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "arXiv (listings and 19 full texts)", "SIMBAD", "VizieR", "Zenodo", "LoTSS DR3 catalogue", "Skydex", "web search"]
  result: "No earlier radio detection of this pair, and no published limit, was found. The LOFAR source is in the public LoTSS DR3 catalogue without an identification. Three texts in NASA ADS join the name with radio terms, and none is known to report radio waves from the pair: a 2026 review (2026ARA&A..64..409F) names it for its JWST spectrum, a study of 2015 (arXiv:1502.01346) for its infrared light curve, and a thesis of 2015 (2015PhDT.......216A) is on Virtual Observatory searches. SIMBAD lists 34 papers on the pair, none on radio emission. A LOFAR search of ten T and Y dwarfs (arXiv:2301.01003) names only the one it detected; it appeared in January 2023, days after the earliest LOFAR image used here. On Skydex the pair is in tables of jwst-brown-dwarf-phosphine-census (infrared spectra) and roman-1085-vega-wide-companions-null (brightness of known cold dwarfs). The NRAO archive is offline, so an unpublished VLA observation cannot be excluded. Full log: findings/code/wise-j0458-6434ab-radio-brown-dwarf-pair/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Two brown dwarfs, balls of gas too light to shine like stars, circle each other 30 light-years away, about as hot as a kitchen oven. LOFAR and the VLA independently detected radio waves from this pair, a sign of magnetic fields and perhaps of aurorae.

## Introduction

Radio waves reveal the magnetic fields of brown dwarfs. We know of nine T dwarf systems with a radio detection in print, the latest two of type T8: WISE J0623−0456 (Rose et al. 2023, arXiv:2306.15219) and WISE J1517+0529 (de Ruiter et al. 2026, arXiv:2610.36336). We know of no detected Y dwarf (limits: Kao et al. 2019, MNRAS 487, 1994). WISE J0458+6434AB has types T8.5 and T9 (Leggett et al. 2019, arXiv:1907.07798) or T9.5 (Burgasser et al. 2012, arXiv:1110.4664). JWST found acetylene in its atmosphere, which models do not explain; aurorae are one possible cause, but the methane glow that marks them on another brown dwarf is absent (Matthews et al. 2025, arXiv:2502.13610).

## Methods

We measured public images of LoTSS DR3 (LOFAR) and the VLA Sky Survey where the known motion puts the pair on each date. Chance is judged from 397,155 empty tracks (VLA) and 70,604 empty pixels (LOFAR); a few thousand of each are independent.

## Results

| Telescope | Date | Brightness (mJy) |
|---|---|---|
| LOFAR, 144 MHz, total light | December 2022 to August 2023 | 0.90 ± 0.09 |
| LOFAR, circular polarisation | the same, four images | −0.37 ± 0.06 |
| VLA, 3 GHz | 11 October 2017 | 0.73 ± 0.13 |
| VLA | 25 August 2020 | −0.16 ± 0.15 (not seen) |
| VLA | 9 February 2023 | 0.50 ± 0.13 |
| VLA | 6 September 2025 | 0.48 ± 0.14 |
| VLA, four dates together | | 0.42 ± 0.07 |

**LOFAR.** The source (ILTJ045854.31+643455.8 in LoTSS DR3, not identified there) lies 0.56 arcsec from the expected place (errors 0.41 and 0.34 arcsec) and 4.3 arcsec from where the pair was in 2010. About 40 to 55 percent of its light is circularly polarised (four images together: 6 sigma). Two of them show it with the same sign, 29 December 2022 (5.0) and 14 July 2023 (3.8); the noisier two do not. Leakage of total light, about 1 percent in bright neighbours, would give 0.01 mJy.

**VLA.** The four dates together give 6 sigma, above every empty track. The source moves 0.25 (0.20 to 0.30) arcsec per year east and 0.34 (0.28 to 0.39) north, the pair 0.22 and 0.30. A source standing still fits worse (Δχ² = 22; 13 with the VLA alone). The brightness varies: a constant source has a chance below 1 in 1,000.

**Chance.** A LOFAR source falls within 1 arcsec of a random place once in 6,000 cases. We checked 2,600 dwarfs, so polarisation and motion decide, not the place alone. Pan-STARRS lists nothing within 11.9 arcsec.

**Rank.** By type the pair is the latest that we know of. By temperature (about 600 and 500 K) it matches WISE J0623−0456 (624 ± 40 K) if the warmer dwarf emits.

## Discussion

The strong circular polarisation points to a cyclotron maser, as in aurorae: likely, not proven. A source the size of Jupiter would need a brightness temperature of 7 × 10¹² K at 144 MHz, above the 10¹² K limit of incoherent emission; one three times wider would not. If the 3 GHz emission is a maser too, the magnetic field reaches at least 1.1 kilogauss.

**Limits.** Which dwarf emits is unknown (0.3 arcsec apart), as is the polarisation at 3 GHz. No LOFAR image exceeds 4 sigma in a single pixel.

**What would settle it:** several hours with the VLA, polarisation included: pulses at the rotation period (perhaps 3 hours, Rajan et al. 2015, arXiv:1502.01346) would prove the maser.
