---
id: at-2020acpv-dwarf-nova-82-minute-pulse
name: "AT 2020acpv: probably a dwarf nova seen nearly edge-on, whose 2020 outburst TESS filmed pulsing every 82 minutes"
short_description: "MASTER and TESS independently caught a star's 2020 outburst; in TESS its light doubled and halved every 82 minutes."
claim: "AT 2020acpv, reported by the MASTER telescopes in December 2020 as a transient of unknown type, is probably a dwarf nova of the rare WZ Sge type seen nearly edge-on. TESS independently recorded the outburst, about 6 magnitudes high and 18 days long, and TESS alone shows a steady 81.63-minute pulse: 0.77 ± 0.06 mag near the peak, among the largest reported early superhumps, joined days later by a second one 2.3% longer. An ordinary dwarf nova seen edge-on is not excluded."
claim_type: candidate
kind: dwarf nova candidate (WZ Sge type)
uat:
  - Dwarf novae
  - WZ Sagittae stars
  - Cataclysmic variable stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: legacy
  figure: "findings/assets/at-2020acpv-dwarf-nova-82-minute-pulse/figure.webp"
  figure_caption: "Top: the outburst in TESS, one dot per pulse, then half-day averages (open circles, uncertain by about 0.4 mag), with the image in which MASTER found it (square) and the quiet level (dashed). Middle: 17 hours near the peak; each dot is one 10-minute TESS image. Bottom: the 21 pulses nearest the peak averaged, with the slow brightening and fading removed; bars are 1 standard error."
coords:
  ra_deg: 82.46766
  dec_deg: -37.04531
  epoch_mjd: 59197.199
identifiers:
  - "AT 2020acpv"
  - "MASTER OT J052952.42-370243.4"
  - "NSC DR2 157557_336"
  - "Legacy Surveys DR10 10995254562923576"
summary_rows:
  - label: Main pulse
    value: "every 81.63 ± 0.01 minutes"
    dim: "Two unequal humps; probably the orbit of the two stars. WZ Sge itself: 81.63"
  - label: Height near the peak
    value: "0.77 ± 0.06 mag"
    dim: "Peak to trough of the average pulse; includes any eclipse"
  - label: Second pulse
    value: "every 83.5 ± 0.1 minutes"
    dim: "From five to six days after the peak, beside the first"
  - label: Outburst
    value: "magnitude 22.5 to 16.4"
    dim: "Peak on 7 December 2020; lasted about 18 days"
  - label: Distance
    value: "very roughly 4,000 to 7,000 light-years"
    dim: "If it shines like WZ Sge; an estimate, no parallax exists"
reproduce:
  command: "python3 findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/verify.py"
  files:
    - path: findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/README.md
      label: "Data, method, checks and limits in more detail"
    - path: findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/verify.py
      label: "Recomputes the quoted numbers in a second (standard library)"
    - path: findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/light_curve.csv
      label: "TESS light curve, 10-minute images, measured in three ways"
    - path: findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/pulse_image.csv
      label: "Where on the detector the pulse sits"
    - path: findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/controls.csv
      label: "The same test at ten empty places nearby"
    - path: findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/other_sectors.csv
      label: "Seven other TESS sectors, half-day averages"
    - path: findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/late_outburst.csv
      label: "The end of the outburst, TESS sector 33, half-day averages"
    - path: findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/extract.py
      label: "Makes the light curve from the public TESS images"
    - path: findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/other_sectors.py
      label: "Makes the table of the other sectors"
    - path: findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/late_outburst.py
      label: "Measures the end of the outburst with a model of the neighbouring stars"
    - path: findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/measure.py
      label: "Periods, height, errors and simulations (numpy, scipy)"
    - path: findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/measure_output.txt
      label: "What measure.py prints"
    - path: findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/make_figure.py
      label: "Draws the figure"
    - path: findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "TESS full-frame images, sectors 5, 6, 32, 33, 87, 98, 107 and 108 (MAST TESScut); TESS star-shape models (MAST); NOIRLab Source Catalog DR2 and Legacy Surveys DR10 (Astro Data Lab); Gaia DR3 (VizieR)"
credit:
  observed_by: "MASTER; NASA TESS; Dark Energy Camera (DECam)"
  measured_by: "MASTER (discovery magnitude); NOIRLab Source Catalog (quiet star); Josh Ludan, with AI agents (Claude) (TESS light curve)"
  found_by: "The outburst: MASTER, 14 December 2020. Pulses and type: Josh Ludan, with AI agents (Claude)"
data:
  survey: "TESS; MASTER; DECam"
  release: "TESS sectors 5 to 108; Transient Name Server record of AT 2020acpv; NSC DR2; Legacy Surveys DR10"
  usage_rules: "Public data; credit NASA/MIT/TESS and MAST, MASTER, the Transient Name Server, NOIRLab Astro Data Lab and the Legacy Surveys"
known_check:
  date: "2026-12-23"
  sources: ["Transient Name Server (copy in the Rochester supernova list)", "VSX (VizieR copy)", "Ritter-Kolb and Downes catalogues", "ASAS-SN catalogue II/366", "Gaia DR3", "arXiv", "Crossref", "Europe PMC", "Zenodo", "vsnet-alert", "Skydex"]
  result: "The outburst was known: MASTER, 14 December 2020, type unknown. We found no earlier report of its type, its pulses or its TESS light curve. No entry within 30 arcsec in VSX (version of October 2026), the Ritter-Kolb and Downes catalogues of cataclysmic variables or the ASAS-SN variables; not in Gaia DR3 or DR4 (nearest source 24.5 arcsec away). Both names give nothing in arXiv, Crossref, Europe PMC and Zenodo, and no title of vsnet-alert in December 2020 and January 2021 carries them. The TESS study of WZ Sge stars arXiv:2511.04175 does not name it. The catalogue of TESS periods of cataclysmic variables arXiv:2603.03539 rests on 2-minute data, and this star is not in the TESS Input Catalog; its full table was not compared. Skydex has nothing within 4 arcsec. Not reached: SIMBAD. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not checked: the Transient Name Server itself, The Astronomer's Telegram, ASAS-SN light curves. Full log: findings/code/at-2020acpv-dwarf-nova-82-minute-pulse/searches.json."
reported_to: "not yet"
---

## Plain-language summary

On 14 December 2020 the MASTER telescopes reported AT 2020acpv, a new light in the sky of unknown type. TESS had been filming that spot for weeks: near its peak the light doubled and halved every 82 minutes. It is probably a dwarf nova, seen almost edge-on.

## Introduction

In a dwarf nova a white dwarf draws gas from a small companion, and the disc of gas flares up now and then. In the rare WZ Sge type the disc first pulses in step with the orbit ("early superhumps"), most strongly when seen edge-on. Days later a slightly slower pulse sets in.

## Methods

We found the star in a search of TESS images for new sources and measured its light in the public 10-minute images, after subtracting images taken before the outburst. In later images we also modelled neighbouring stars, whose light drifts in. Checks: empty places, the same spot before the outburst, and simulated data with a single period.

## Results

**MASTER and TESS both saw the outburst**, at magnitude 18.4 and about 18.1 at the same hour. The star, normally at 22.5, rose to 16.4 within about a day, faded quickly for four days and then more slowly. TESS still saw it near magnitude 19.4 from 18 to 22 December; by 25 December it was gone.

**The pulses come from TESS alone.** The main one is there from the rise on, holds its period to about ten seconds over 4.7 days, and sits within 4 arcseconds of the star; the nearest Gaia star is 24 arcseconds away. Empty places, and this spot before the outburst, do not show it. Searched separately, the images of 18 to 22 December show it again, at 81.65 minutes.

| Quantity | Value |
|---|---|
| Main period | 81.63 ± 0.01 minutes |
| Average pulse near the peak, peak to trough | 0.77 ± 0.06 mag (about 0.83 without the blur of 10-minute images) |
| Second period, from five to six days after the peak | 83.5 ± 0.1 minutes |
| Two periods fit better than one by (chi square) | 123; at most 18 in 300 simulations |
| Peak | 7 December 2020, magnitude 16.4 (TESS) |
| Fades out | 22 to 25 December 2020 (TESS) |
| Quiet star, 2013 to 2018 (DECam) | g 22.45, r 22.62 |

## Discussion

**Early superhumps fit best.** The pulse was there during the rise, kept time, has their usual two unequal humps, and was joined days later by a slower one. WZ Sge stars also tend to fade quickly at first, then slowly (arXiv:1507.07659). The pulse is among the largest reported early superhumps: PNV J00444033+4113068 reached 0.7 mag including its eclipse (arXiv:2208.04251); most stay below 0.05. That points to a nearly edge-on view.

**What speaks against it.** The outburst was short (three to four weeks are usual, arXiv:2512.13132) and low: when the second pulse appeared, the star stood only about 4 magnitudes above its quiet level; WZ Sge stars average 6.4 ± 0.7, ordinary short-period dwarf novae (SU UMa type) 4.3 ± 1.1 (arXiv:1507.07659). But an edge-on disc looks fainter, by about 2 magnitudes if the known trend holds for so strong a pulse (arXiv:2202.02956); MASTER J005740, a WZ Sge star with eclipses, stood at 4.2. The main rival is an SU UMa star seen edge-on. A grazing eclipse may deepen the minimum; 10-minute images cannot decide.

The second period exceeds the first by 2.3%. If this pulse is still growing (stage A), the companion has about 6% of the white dwarf's mass; if fully grown (stage B), about 11% (arXiv:2201.02945). TESS cannot decide.

Six other TESS sectors from 2018 to 2026 show no outburst brighter than about magnitude 18.

One night at a large telescope would help most: if it has eclipses, the quiet star (magnitude 22.5) dips sharply every 81.6 minutes.
