---
# Do not type three dashes in a row anywhere in this block: the checker cuts the file there.
id: decam-gaia-faint-l-dwarf-companions
name: "11 candidate ultracool companions of nearby stars, one a possible L subdwarf"
batch_count: 11
short_description: "Eleven faint red objects that move in step with nearby stars; one may be a rare metal-poor L dwarf"
claim: "Candidate list: 11 faint red DECam sources with the colours and brightness of M8 to L5 dwarfs whose NOIRLab Source Catalog DR2 proper motions match those of Gaia DR3 stars at 65 to 172 pc, at projected separations of 488 to 8,907 au. The lead, beside a metal-poor thick-disc K dwarf, has the blue J - K colour expected of an L subdwarf. A public infrared spectrum of one of them, J1421+0143, taken by another team in April 2025, matches an L dwarf (best type L4, range L1 to L8). The other ten have no spectra, and none has its own parallax."
claim_type: new discovery
status: candidate
kind: ultracool-dwarf-companion-candidates
uat:
  - L dwarfs
  - Wide binary stars
  - Substellar companion stars
  - Proper motions
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-21"

viewer: data-plot

# Lead object of the batch (first row of catalog.csv)
coords:
  ra_deg: 12.576252607595212
  dec_deg: -9.933145322916143
  epoch_mjd: 58168.05823566215

identifiers:
  - "NSC DR2 114962_3715"
  - "NSC DR2 173960_5560"
  - "NSC DR2 185532_1286"
  - "NSC DR2 103378_1169"
  - "NSC DR2 158068_1134"
  - "NSC DR2 168506_9392"
  - "NSC DR2 117545_1501"
  - "NSC DR2 111950_463"
  - "NSC DR2 95282_2177"
  - "NSC DR2 50651_3598"
  - "NSC DR2 50404_4620"
  - "Gaia DR3 2473727547034291968"
  - "Gaia DR3 4937737983963737984"
  - "Gaia DR3 4713099477711227776"
  - "Gaia DR3 3826414440208227968"
  - "Gaia DR3 4821231154904320128"
  - "Gaia DR3 6539897777647947520"
  - "Gaia DR3 2460042235040286848"
  - "Gaia DR3 3243750483819776896"
  - "Gaia DR3 3666547438098996992"
  - "Gaia DR3 741240544164660608"
  - "Gaia DR3 1887466916314100352"
  # other names of the stars
  - "LTT 478"
  - "LP 706-37"
  - "NLTT 2794"
  - "G 270-80"
  - "2MASS J00501626-0956102"
  - "UPM J0204-5012"
  - "2MASS J02043691-5012268"
  - "SCR J0200-6243"
  - "2MASS J02004087-6243394"
  - "LP 608-41"
  - "2MASS J23080382-4537418"
  - "PM I01561-1124"
  - "PM I03390-0752"
  - "PM I14211+0144"
  - "TYC 2232-741-1"
  # other names of the faint objects
  - "CWISE J005018.25-095558.8"
  - "CWISE J020042.40-624336.1"
  - "ULAS J095207.27-030111.4"
  - "CWISE J230802.45-453709.2"
  - "CWISE J015609.81-112439.2"
  - "2MASS J03390167-0752111"
  - "ULAS J142112.16+014330.8"
  - "2MASS J10165634+2856300"
  - "2MASS J22424221+2903161"

images:
  cutouts:
    - src: "findings/assets/decam-gaia-faint-l-dwarf-companions/lead_2015-12-27.webp"
      label: "2015-12-27, DECam z"
    - src: "findings/assets/decam-gaia-faint-l-dwarf-companions/lead_2018-09-16.webp"
      label: "2018-09-16, DECam z"
  fov_arcsec: 40
  survey: legacy
  blink_surveys: []
  scale_label: '10" (1,431 au at 143 pc)'
  figure: "findings/assets/decam-gaia-faint-l-dwarf-companions/lead_two_epochs.webp"
  figure_caption: "Lead object on two dates: it moved 0.55 arcsec with the star (green cross) while the field stayed fixed"

summary_rows:
  - label: candidates
    value: "11 DECam sources, one of them with a spectrum"
    dim: "hosts at 65 to 172 pc; separations 6.0 to 91.6 arcsec, 488 to 8907 au projected"
  - label: first spectrum
    value: "J1421+0143 is an L dwarf: best match L4, range L1 to L8"
    dim: "IRTF/SpeX, 2025-04-27, pair chosen and observed by the team of Zenghua Zhang; M_J = 13.0 at the star's 72 pc, normal for L4"
  - label: lead
    value: "J005018.30-095559.3, 32.9 arcsec (4706 au) from Gaia DR3 2473727547034291968"
    dim: "host at 143.1 pc, G = 12.48"
  - label: lead motion
    value: "+45.2 ± 9.3, -188.1 ± 9.8 mas/yr"
    dim: "host +32.6, -197.1 mas/yr (Gaia DR3)"
  - label: lead photometry
    value: "i = 21.25, z = 19.54 (DECam, AB)"
    dim: "M_z = 13.8 if it is at the distance of the host"
  - label: chance pairs
    value: "a few of the 8 nearby pairs, close to none of the 3 fast ones"
    dim: "control ring at 10,000 to 20,000 au: about 4 expected among 23 nearby objects (17 already published); no red match for the fast stars"
  - label: lead colour
    value: "J - K = 0.73 ± 0.06 (VHS)"
    dim: "a normal dwarf with its z - J has 1.06; the eight nearby candidates have 1.22 to 1.50 where measured"
  - label: metal-poor stars
    value: "[Fe/H] -0.39 to -0.74 (lead), -0.40 to -0.71 (J0204-5012)"
    dim: "range of published estimates from Gaia spectra: Zhang et al. 2023, Gaia DR3 GSP-Spec, Kordopatis et al. 2023, Huson et al. 2025, Ye et al. 2025"

viewer_data:
  export_pill: "Proper motion of each candidate against that of its host star"
  plot:
    mode: scatter
    x_label: "Proper motion of the host star (mas/yr, Gaia DR3)"
    y_label: "Proper motion of the candidate (mas/yr, NSC DR2, 1 sigma)"
    legend_pos: top-left
    series:
      - label: "Equal motion (reference line, not data)"
        style: line
        color: "#64748b"
        points:
          - [-220, -220]
          - [200, 200]
      - label: "Other 10 candidates, motion in RA"
        style: points
        color: "#1d4ed8"
        points:
          - [161.05, 163.53, 3.82]
          - [154.54, 155.94, 2.30]
          - [-162.06, -152.50, 5.21]
          - [63.82, 54.87, 7.23]
          - [-22.71, -23.47, 9.29]
          - [90.00, 91.08, 8.88]
          - [10.13, 12.54, 4.59]
          - [-90.99, -93.97, 5.54]
          - [-85.56, -71.61, 8.72]
          - [38.28, 49.13, 4.03]
      - label: "Other 10 candidates, motion in Dec"
        style: points
        color: "#b45309"
        points:
          - [102.38, 104.01, 3.85]
          - [-98.08, -103.97, 2.30]
          - [131.18, 136.62, 5.45]
          - [110.31, 110.96, 7.25]
          - [-94.31, -101.37, 9.25]
          - [-9.28, 0.13, 8.84]
          - [-86.61, -89.04, 4.71]
          - [-97.43, -97.50, 5.45]
          - [-7.54, -10.17, 9.35]
          - [32.44, 29.74, 5.12]
      - label: "Lead J0050-0955, RA and Dec"
        style: points
        color: "#dc2626"
        points:
          - [32.61, 45.21, 9.26]
          - [-197.11, -188.10, 9.76]

reproduce:
  files:
    - path: findings/code/decam-gaia-faint-l-dwarf-companions/catalog.csv
      label: "Candidates and host stars: NSC DR2 and Gaia DR3 catalogue values"
    - path: findings/code/decam-gaia-faint-l-dwarf-companions/ACKNOWLEDGEMENTS.txt
      label: "Full acknowledgement texts asked for by NSC DR2, Astro Data Lab and Gaia"
    - path: findings/code/decam-gaia-faint-l-dwarf-companions/two_epoch_positions.csv
      label: "Shift of each candidate between two DECam images, against the shift of its star"
    - path: findings/code/decam-gaia-faint-l-dwarf-companions/photometry_types.csv
      label: "DECam, VHS, UKIDSS, 2MASS and CatWISE magnitudes, with the type each set of colours gives"
    - path: findings/code/decam-gaia-faint-l-dwarf-companions/irtf/type_spectrum.py
      label: "Compares the spectrum of J1421+0143 with 30 known dwarfs, M0 to T9 (needs only numpy)"
    - path: findings/code/decam-gaia-faint-l-dwarf-companions/irtf/reduce_spectrum.py
      label: "From the public telescope frames to the spectrum"
    - path: findings/code/decam-gaia-faint-l-dwarf-companions/irtf/companion_spectrum.csv
      label: "Spectrum of J1421+0143, 0.95 to 2.40 micrometres"
    - path: findings/code/decam-gaia-faint-l-dwarf-companions/irtf/spectrum_steps.csv
      label: "The same spectrum averaged in steps, with each of the three frame pairs"
    - path: findings/code/decam-gaia-faint-l-dwarf-companions/irtf/known_dwarfs.csv
      label: "The 30 known dwarfs in the same steps, with names and references"
  repo: null
  data_inputs: "Astro Data Lab: nsc_dr2.object (more than 4 detections over more than 700 days, proper-motion errors below 10 mas/yr) around gaia_dr3.gaia_source stars with parallax S/N above 20, G below 18 and Dec below +32: parallax above 10 mas and motion above 80 mas/yr, or parallax above 2 mas and motion above 180 mas/yr; DECam images from the NOIRLab Astro Data Archive; IRTF/SpeX frames of programme 2025A040, 2025-04-27, from the IRTF archive at IRSA"

credit:
  observed_by: "The teams that took the public Dark Energy Camera (DECam) images at the CTIO Blanco 4 m telescope, for the lead images programme 2014B-0404 (PI Schlegel), through the NOIRLab Source Catalog DR2 and the NOIRLab Astro Data Archive; ESA Gaia (DPAC). The spectrum of J1421+0143: Zenghua Zhang (principal investigator) and team, IRTF programme 2025A040, who chose this star and companion as a pair and observed both on 2025-04-27, before this entry"
  measured_by: "NOIRLab Source Catalog DR2 (Nidever et al. 2021, AJ 161, 192); Gaia DR3 (Gaia Collaboration, Vallenari et al. 2023, A&A 674, A1); infrared magnitudes from VHS, UKIDSS, 2MASS and CatWISE2020; host metallicities from the papers named above; positions in the DECam images and the type of J1421+0143 from the public IRTF frames measured by Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic) running the search; J1421+0143 was already a target, as a companion of the same star, of the team of Zenghua Zhang in April 2025"

data:
  survey: "NOIRLab Source Catalog (DECam), Gaia, IRTF/SpeX"
  release: "NSC DR2; Gaia DR3"
  usage_rules: "All public data. NSF NOIRLab is operated by the Association of Universities for Research in Astronomy (AURA) under a cooperative agreement with the National Science Foundation. This research uses services or data provided by the Astro Data Lab, which is part of the Community Science and Data Center (CSDC) Program of NSF NOIRLab. This project used data obtained with the Dark Energy Camera (DECam), which was constructed by the Dark Energy Survey (DES) collaboration (full funding text in ACKNOWLEDGEMENTS.txt). This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement. The Infrared Telescope Facility (IRTF) is operated by the University of Hawaii under contract with NASA; its frames come from the archive at the NASA/IPAC Infrared Science Archive. This research has benefitted from the SpeX Prism Spectral Libraries, maintained by Adam Burgasser."

known_check:
  date: "2026-12-22"
  sources:
    - "Skydex: no duplicate among 2,290 other entries with its own checker (2026-12-24); about 3,090 tables linked from 1,956 entries searched by position (2026-12-22)"
    - "Gaia DR4 source table at each position and the DR4 list of multiple stars (2026-12-22)"
    - "VizieR (Harvard mirror): 23 tables of ultracool dwarfs and wide pairs, among them the Washington Double Star Catalog, El-Badry et al. 2021, Skrzypek et al. 2016 and dal Ponte et al. 2023 (2026-12-22)"
    - "Companion lists of Kiwy et al. 2022, Rothermich et al. 2024, Baig et al. 2024 and Schneider et al. 2026 (2026-12-22)"
    - "UltracoolSheet v2.1.0, zenodo.org/records/15802304: 3,957 ultracool dwarfs, none within 2 arcmin of any of the 11 (2026-12-22)"
    - "SIMBAD by name only, through the resolver at vizier.cfa.harvard.edu: none of the 11 stars is typed as a double star, and no B component is filed under the 5 stars that have catalogue names; of the companions only J0952-0301 and J1421+0143 were found, each as a lone brown dwarf candidate (2026-12-22)"
    - "OpenAlex full-text search for the names of the stars and companions: no match (2026-12-22)"
    - "Not checked: SIMBAD by position, which did not answer on 2026-12-22, and the ADS full-text search"
    - "Telescope archives for spectra at the 11 positions, among them IRTF, ESO, Keck, Gemini, SDSS and LAMOST: one, the IRTF spectrum of J1421+0143 (2026-12-25)"
    - "arXiv for a paper on the IRTF pair: none found (2026-12-25)"
  result: "None of the 11 is listed as a companion of its star in these sources. Three were already listed as single photometric L dwarfs (J0952-0301, J2308-4537 and J1421+0143), so only their link to the star is new; for J1421+0143 the IRTF archive shows that another team had made that link by April 2025. Not found means not found in these sources on this date."

reported_to: "not yet"
---

## Plain-language summary
We found eleven faint red objects that travel across the sky in step with much brighter stars, as companions would. Their colours place them at the border between the smallest stars and brown dwarfs. The most interesting one sits beside a metal-poor star that moves like the old stars of the Milky Way's thick disc, and its colours hint that it is metal-poor too. One of the others, J1421+0143, now has a spectrum: another team had picked the same pair and observed it with NASA's infrared telescope in Hawaii in April 2025. It shows a very cool L dwarf, a type that covers the smallest stars and the warmest brown dwarfs. The other ten remain candidates without spectra.

## Introduction
A companion shares the distance, age and chemical make-up of its star, which are hard to measure for a lone ultracool dwarf (type M7 or later). Metal-poor ones, called subdwarfs, test models of cool atmospheres and are rare as companions: Zhang et al. (2026, arXiv:2606.00300) name two wide L subdwarf companions among the known cases.

## Methods
We compared motions in the NOIRLab Source Catalog DR2 with 84,337 Gaia DR3 stars within 100 pc that move faster than 80 mas/yr, and with 29,607 more, most at 100 to 500 pc, that move faster than 180 mas/yr. The archive returned nothing around 13,472 of the first set. We kept star-like sources within a projected 10,000 au that match the star's motion (chi-square below 9, with 3 mas/yr added to the errors) and fit a late M or L dwarf at its distance. We then measured each one in two DECam z images taken 2.7 to 5.1 years apart: all eleven moved with their star (chi-square 0.1 to 2.9 for two axes) and none stood still (167 or more). Types come from the colour templates of Carnero Rosell et al. (2019).

For J1421+0143 we reduced the public frames of the IRTF (SpeX, prism mode): 30 minutes on the companion and 8 on its star. The star, whose colour is that of an M4 to M5 dwarf, served to remove the effect of the air and the instrument. We then compared the shapes inside the three infrared windows with 30 known dwarfs. To test the result, we hid known dwarfs in the noise of empty parts of the same frames and typed them the same way.

## Results
The lead, J0050-0955, is 32.9 arcsec (4,706 au) from the K dwarf LTT 478 at 143 pc. In 2.7 years it moved 0.126 arcsec east and 0.533 arcsec south (± 0.017); the star predicts 0.097 and 0.534. Pan-STARRS, VHS and CatWISE positions alone agree. The star moves at 155 km/s relative to the local standard of rest. The companion looks like type M9 or L0, but its J − K of 0.73 ± 0.06 is bluer than the normal 1.06, a known mark of subdwarfs.

J0204-5012 and J0200-6243, both near M8, also belong to thick-disc stars. The other eight, all within 100 pc, have colours of types L0 to L5; J1016+2856 has too few bands for a type.

J1421+0143 is the first with a spectrum. It drops on both sides of each window, the mark of water vapour in a very cool atmosphere. The best match is L4. Hidden dwarfs of types M5 to M8 never looked as cool in 400 trials each. For types just outside L1 to L8, the hidden dwarfs matched their own type as poorly as J1421+0143 does in fewer than 3% of 300 trials. Its colours had given L3, and its brightness at the star's distance (72 pc) is normal for L4, so type, distance and motion all agree with a companion.

![Top: the light of J1421+0143 on the detector, frames added up. Bottom: its spectrum in steps (white) with known dwarfs of type M5 (red, dashed) and L4 (blue), each scaled in every window.](findings/assets/decam-gaia-faint-l-dwarf-companions/j1421_spectrum.webp)

## Discussion
The nearby search gave 23 faint objects, 17 of them in published pairs; it recovered 12 of 23 published pairs used as a test. A control ring predicts about four chance matches, so a few of the eight nearby candidates may be unrelated. The fast stars gave no red match in a control ring three times larger. J1421+0143, J1016+2856 and J2242+2903 come from looser cuts set after we saw the first results, so J1016+2856 and J2242+2903 are weaker; J1421+0143 now has its spectrum. That spectrum is faint and was taken low in the sky (airmass 2.1 to 2.6), so it cannot narrow the type or say whether the object is just above or below the limit for a star. The stars of J0525-3735 and J0204-5012 have high Gaia RUWE (21 and 2.5) and may be close doubles, which makes their distances less certain. A near-infrared spectrum of each of the other ten is the deciding test.

## Corrections

- 2026-12-25: The first version said that no companion had a spectrum. J1421+0143 had one, public since April 2026, from a team that knew the pair before us. The credit, the claim and the results now say so.
