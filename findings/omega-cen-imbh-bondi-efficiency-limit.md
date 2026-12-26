---
id: omega-cen-imbh-bondi-efficiency-limit
name: "How faint is the suspected black hole in Omega Centauri?"
short_description: "If Omega Centauri hosts a middleweight black hole, it turns almost none of its gas supply into light"
claim: "For a gas density like that of 47 Tucanae, published radio, X-ray and infrared non-detections limit the Bondi radiative efficiency (bolometric luminosity over Bondi accretion rate times c^2) of the candidate intermediate-mass black hole in omega Centauri to below 3.0e-10 at 8,200 Msun and 1.1e-11 at 40,000 Msun (95% credible, radiatively inefficient flow). Without the radio data, which rely on the fundamental plane of black hole activity, the limits are 1.4e-8 and 8.1e-10."
claim_type: null-result
kind: accretion-limit
uat:
  - "Intermediate-mass black holes"
  - "Globular star clusters"
  - "Accretion"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-08-15"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 180
  survey: auto
coords:
  ra_deg: 201.697
  dec_deg: -47.479472
identifiers:
  - "NGC 5139"
  - "Mahida et al. 2026 (arXiv:2512.09649)"
  - "Haggard et al. 2013"
  - "Paper, doi:10.5281/zenodo.25385960"
summary_rows:
  - label: "Limit at 8,200 Msun"
    value: "3.0e-10"
    dim: "1.4e-8 without radio"
  - label: "Limit at 40,000 Msun"
    value: "1.1e-11"
    dim: "8.1e-10 without radio"
  - label: "Radio input"
    value: "1.1 uJy/beam rms"
    dim: "ATCA, 7.25 GHz, 170 h"
  - label: "With a tenth of the gas"
    value: "1.8e-9 at 8,200 Msun"
    dim: "4.5e-11 at 40,000 Msun"
viewer_data:
  plot:
    mode: scatter
    x_label: "log10(assumed black hole mass / Msun)"
    y_label: "log10(95% upper limit on Bondi radiative efficiency)"
    series:
      - label: "radiatively inefficient flow"
        color: "#2563eb"
        style: line
        points: [[3.0, -7.288], [3.05, -7.412], [3.1, -7.535], [3.15, -7.659], [3.2, -7.786], [3.25, -7.91], [3.3, -8.033], [3.35, -8.157], [3.4, -8.282], [3.45, -8.407], [3.5, -8.528], [3.55, -8.65], [3.6, -8.773], [3.65, -8.897], [3.7, -9.016], [3.75, -9.134], [3.8, -9.253], [3.85, -9.372], [3.9, -9.491], [3.95, -9.607], [4.0, -9.719], [4.05, -9.832], [4.1, -9.943], [4.15, -10.053], [4.2, -10.161], [4.25, -10.268], [4.3, -10.373], [4.35, -10.476], [4.4, -10.576], [4.45, -10.674], [4.5, -10.77], [4.55, -10.864], [4.6, -10.955], [4.65, -11.044], [4.7, -11.131], [4.75, -11.216], [4.8, -11.301], [4.85, -11.377], [4.9, -11.453], [4.95, -11.528], [5.0, -11.604]]
      - label: "jet-dominated flow"
        color: "#0d9488"
        style: line
        points: [[3.0, -6.95], [3.05, -7.073], [3.1, -7.198], [3.15, -7.319], [3.2, -7.44], [3.25, -7.563], [3.3, -7.688], [3.35, -7.811], [3.4, -7.932], [3.45, -8.054], [3.5, -8.178], [3.55, -8.303], [3.6, -8.423], [3.65, -8.543], [3.7, -8.665], [3.75, -8.788], [3.8, -8.908], [3.85, -9.026], [3.9, -9.144], [3.95, -9.262], [4.0, -9.38], [4.05, -9.498], [4.1, -9.611], [4.15, -9.723], [4.2, -9.834], [4.25, -9.945], [4.3, -10.054], [4.35, -10.162], [4.4, -10.268], [4.45, -10.372], [4.5, -10.474], [4.55, -10.573], [4.6, -10.671], [4.65, -10.766], [4.7, -10.859], [4.75, -10.95], [4.8, -11.039], [4.85, -11.126], [4.9, -11.212], [4.95, -11.295], [5.0, -11.372]]
      - label: "radiatively inefficient flow, no radio data"
        color: "#dc2626"
        style: line
        points: [[3.0, -6.161], [3.05, -6.253], [3.1, -6.345], [3.15, -6.438], [3.2, -6.531], [3.25, -6.623], [3.3, -6.716], [3.35, -6.809], [3.4, -6.902], [3.45, -6.994], [3.5, -7.084], [3.55, -7.175], [3.6, -7.267], [3.65, -7.358], [3.7, -7.45], [3.75, -7.541], [3.8, -7.633], [3.85, -7.725], [3.9, -7.817], [3.95, -7.909], [4.0, -8.002], [4.05, -8.092], [4.1, -8.182], [4.15, -8.272], [4.2, -8.362], [4.25, -8.453], [4.3, -8.544], [4.35, -8.635], [4.4, -8.726], [4.45, -8.817], [4.5, -8.908], [4.55, -9.0], [4.6, -9.088], [4.65, -9.177], [4.7, -9.265], [4.75, -9.355], [4.8, -9.444], [4.85, -9.534], [4.9, -9.624], [4.95, -9.714], [5.0, -9.804]]
reproduce:
  command: "python3 -c \"import csv; [print(r['mass_msun'],'Msun: limit',r['eps95_riaf'],', without radio',r['eps95_riaf_no_radio']) for r in csv.DictReader(open('findings/code/omega-cen-imbh-bondi-efficiency-limit/eps95_by_mass.csv')) if r['row']=='quoted']\""
  files:
    - path: findings/code/omega-cen-imbh-bondi-efficiency-limit/eps95_by_mass.csv
      label: "95% limits on the Bondi radiative efficiency for four flow models at 41 masses, plus the three quoted masses"
  repo: "https://doi.org/10.5281/zenodo.25385960"
  data_inputs: "Published non-detections: Mahida et al. (2026, ATCA), Haggard et al. (2013, Chandra), Chen et al. (2026, JWST)."
credit:
  observed_by: "ATCA (Mahida et al. 2026), Chandra (Haggard et al. 2013), JWST (Chen et al. 2026)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "ATCA, Chandra and JWST limits from the literature"
  release: "Published values as of 2026-12"
  usage_rules: "Derived from published values; no proprietary observations."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex index (skydex.org/llms.txt) and GitHub code search of macrogrants/skydex, 2026-12-24"
    - "arXiv, OpenAlex and Zenodo title/abstract searches (2026-12-24)"
    - "Mahida et al. 2026; Haggard et al. 2013; Tremou et al. 2018"
  result: "No Skydex entry found on accretion limits for omega Centauri. Mahida et al. (2026) and the JWST team published their own limits from single bands, and a deposit of accretion budgets for an 8,200 Msun black hole (doi:10.5281/zenodo.24219017, 2026-11-14) computes a Bondi rate without combining these non-detections. No other combined limit on this efficiency was found."
reported_to: "Zenodo doi:10.5281/zenodo.25385960 (2026-12-24); no journal submission yet"
---

## Plain-language summary
Stars at the centre of Omega Centauri move as if an unseen black hole were pulling on them, yet no telescope has seen it glow. We work out how faint that makes it: at 8,200 solar masses, it would turn at most about 3 parts in 10 billion of the energy in its estimated gas supply into light.

## Introduction
Mahida et al. (2026) found no radio source at the proposed centres in 170 hours of ATCA data and derived their own efficiency limit. A combined limit from radio, X-ray and infrared data, with the uncertainty in gas density and distance carried through, shows how much of the constraint rests on each band.

## Methods
We modelled the light expected from gas captured at the Bondi rate, with the mass fixed and eight uncertain quantities drawn from priors, including the gas density (median 0.23 cm^-3, width 0.5 dex) and the scatter of the fundamental plane (0.88 dex). Three flow models were compared with the published limits. The calculation was repeated with the radio data removed.

## Results
For a radiatively inefficient flow the 95% limits are 6.2e-10, 3.0e-10 and 1.1e-11 at 6,000, 8,200 and 40,000 Msun. A jet-dominated flow gives limits about twice as high. The infrared data never set the limit.

## Discussion
The non-detections belong to the cited teams; this entry adds the combined limit. It depends on the fundamental plane, whose use at such low luminosity is disputed, so readers who distrust it should use the values without radio data. The gas density in omega Centauri has not been measured. The value assumed here is borrowed from 47 Tucanae and may be 3 to 8 times too high; with a tenth of it the limits weaken to 1.8e-9 and 4.5e-11 at 8,200 and 40,000 Msun. The efficiency defined here also differs from the one in Mahida et al. (2026), so the numbers cannot be compared directly. A pulsar-based measurement of the gas density would be the most useful next step. The limits do not show whether a black hole is present.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from a large language model (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
