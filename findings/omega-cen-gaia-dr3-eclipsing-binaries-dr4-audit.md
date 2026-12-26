---
id: omega-cen-gaia-dr3-eclipsing-binaries-dr4-audit
name: "160 Gaia-only eclipsing-binary candidates in Omega Centauri"
batch_count: 160
short_description: "None of 160 Gaia DR3 eclipsing-binary candidates in omega Cen keeps its period in Gaia DR4"
claim: "Of 160 proper-motion members of omega Centauri that Gaia DR3 alone classed as eclipsing binaries, none shows its DR3 period (or half or twice it, within 1%) in an error-weighted Lomb-Scargle search of Gaia DR4 G-band epoch photometry. The DR3 period is retired for 147 and the test is inconclusive for 13; the stars themselves may still vary."
claim_type: audit
kind: eclipsing-binary-candidate-audit
uat:
  - "Eclipsing binary stars"
  - "Globular star clusters"
  - "Time series analysis"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-18"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 600
  survey: auto
coords:
  ra_deg: 201.697
  dec_deg: -47.479472
identifiers:
  - "NGC 5139"
  - "Gaia DR3 vari_eclipsing_binary"
  - "Gaia DR4 epoch photometry"
  - "Research note, doi:10.5281/zenodo.25539842"
summary_rows:
  - label: Candidates tested
    value: "160"
    dim: "Gaia DR3 class ECL, cluster members"
  - label: DR3 period kept
    value: "0"
    dim: "within 1% of P, P/2 or 2P"
  - label: Retired / inconclusive
    value: "147 / 13"
    dim: "DR4 epoch photometry"
  - label: Significant DR4 peaks
    value: "102"
    dim: "19 near scanning-law periods"
viewer_data:
  plot:
    mode: scatter
    x_label: "log10 of Gaia DR3 period (d)"
    y_label: "log10 of strongest Gaia DR4 period (d)"
    series:
      - label: "102 sources with a significant DR4 peak (FAP < 1e-3)"
        color: "#2563eb"
        style: points
        points: [[0.967, -1.205], [-0.112, 0.242], [-0.324, -1.091], [0.394, 1.499], [0.616, 1.498], [-0.384, -1.219], [0.227, 1.213], [0.967, -1.205], [-0.139, -1.087], [0.14, 0.068], [-0.087, -0.54], [0.247, -1.129], [0.503, -1.091], [-0.008, -1.052], [0.049, 1.5], [-0.366, 0.029], [-0.435, -1.048], [0.258, -1.057], [-0.079, 0.655], [0.148, -1.098], [0.456, 0.252], [0.226, -1.109], [0.549, -1.082], [-0.34, 1.497], [-0.005, -0.422], [-0.287, -1.017], [-0.13, -0.326], [0.151, 1.496], [-0.238, -1.099], [-0.692, 0.616], [0.408, 0.173], [0.209, -0.06], [-0.604, -1.063], [-0.228, -1.058], [-0.07, -1.221], [-0.092, 0.105], [0.147, -1.107], [-0.447, -0.322], [-0.394, -1.064], [0.522, -0.585], [-0.669, -1.213], [0.412, 1.501], [-0.123, -1.071], [1.39, 0.655], [-0.092, -1.162], [-0.092, -0.709], [-0.096, -1.105], [-0.48, -1.05], [-0.012, -1.094], [0.086, -1.038], [-0.354, -1.212], [-0.162, 0.446], [-0.075, -1.019], [-0.324, -0.181], [-0.015, -0.872], [-0.089, -1.159], [-0.045, -1.047], [0.209, -0.013], [0.801, -1.1], [0.334, -1.088], [0.119, 0.579], [-0.683, -1.135], [-0.134, -1.189], [0.507, -1.175], [-0.174, -1.203], [-0.166, 1.213], [0.467, -1.206], [-0.524, -1.116], [0.817, -1.203], [-0.61, -1.091], [-0.037, -1.108], [-0.27, -0.221], [1.574, -1.205], [-0.15, -0.534], [-0.009, -1.099], [-0.226, -1.161], [-0.571, 0.196], [0.034, 0.249], [-0.662, -1.189], [-0.688, -1.113], [-0.479, -0.992], [-0.667, -1.067], [-0.072, 0.885], [1.013, -1.057], [-0.234, -0.031], [0.005, -0.746], [-0.423, -1.171], [-0.065, -1.083], [-0.668, -1.103], [-0.622, -1.196], [-0.692, -1.208], [-0.477, 1.497], [-0.463, -1.204], [0.967, -1.205], [-0.691, -1.08], [1.372, 1.498], [-0.264, -1.19], [-0.141, -0.337], [-0.136, -1.155], [-0.276, -1.202], [-0.033, 0.892], [0.407, 1.497]]
      - label: "equal periods"
        color: "#6b7280"
        style: line
        points: [[-1, -1], [1.6, 1.6]]
reproduce:
  command: "python3 -c \"import csv; r=list(csv.DictReader(open('findings/code/omega-cen-gaia-dr3-eclipsing-binaries-dr4-audit/periods_160.csv'))); print(len(r), sum(x['verdict']=='RETIRED' for x in r), sum(float(x['FAP'] or 1)<1e-3 for x in r))\""
  files:
    - path: findings/code/omega-cen-gaia-dr3-eclipsing-binaries-dr4-audit/periods_160.csv
      label: "DR3 and DR4 periods, false-alarm probabilities, epochs, DR4 class and verdict for all 160 sources"
  repo: "https://github.com/PostOakLabs/OCS"
  data_inputs: "Gaia DR3 vari_eclipsing_binary; Gaia DR4 epoch photometry and dr3_neighbourhood (ESA Gaia archive)."
credit:
  observed_by: "ESA Gaia"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia DR3 and DR4"
  release: "Gaia DR4 (2026-12-02)"
  usage_rules: "Public archive data; no proprietary observations."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex index (macrogrants/skydex main f9f2e39c, all entries in findings/, 2026-12-22; entries added up to fce0d87, 2026-12-24)"
    - "arXiv, OpenAlex and Zenodo title/abstract searches (2026-12-22, repeated 2026-12-24)"
    - "SIMBAD (identifiers of the 160 sources)"
    - "Kaluzny et al. 1996, 1997, 2004; Weldrake et al. 2007; Clement 2017 variable-star catalogues"
  result: "No Skydex entry or paper found that tests these candidates in DR4. 'Gaia-only' means absent from the catalogues listed here, not that the star is new."
reported_to: "Zenodo doi:10.5281/zenodo.25539842 (2026-12-24); no journal submission yet"
---

## Plain-language summary
Gaia's third data release listed 160 stars in the globular cluster Omega Centauri as pairs of stars that eclipse each other, with no earlier record of them as variables. We looked for the same periods in the longer Gaia DR4 light curves and found none of them.

## Introduction
Gaia DR3 gave the eclipsing-binary class to 273 sources within 0.5 degrees of NGC 5139; 175 are proper-motion members, and 160 of those match no earlier variable-star catalogue. The field is crowded (124 of the 160 carry a strict blend flag), so an independent test was needed before counting them as binaries.

## Methods
We located all 160 in DR4 and ran a one-harmonic, error-weighted Lomb-Scargle search over 0.06 to 40 d on the G-band epoch photometry. A period is retired if the source has at least 10 clean transits, a baseline of at least two DR3 periods and no significant peak (false-alarm probability below 0.001) within 1% of P, P/2 or 2P. We also ran an unweighted search and compared the peaks with the periods of Gaia's scanning law.

## Results
No DR3 period is recovered: 147 are retired and 13 are inconclusive. There are significant DR4 peaks in 102 sources, but 57 lie below 0.09 d, near the edge of the period grid, and 19 lie within 1% of a scanning-law period (31.5 d or 0.0625 d). The unweighted search finds 41 peaks and also recovers no DR3 period.

## Discussion
A retired period means only that it did not reproduce in this search; the star may still be variable and a member. DR4 photometric errors are not yet fully renormalised, the false-alarm values are not corrected for 160 trials, and we did not test the cause of the extra peaks. Twelve of the 13 inconclusive sources are listed as duplicate sources in DR4. Independent time-series photometry that separates close neighbours would test each case.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from a large language model (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
