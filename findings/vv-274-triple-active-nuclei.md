---
id: vv-274-triple-active-nuclei
name: "VV 274 and VV 275, candidate triple active galaxy"
batch_count: 4
short_description: "Three colliding galaxies, each with signs of a feeding black hole, plus one pair and two likely pairs in other trios"
claim: "VV 274 and VV 275 (z = 0.060) form a candidate triple active galaxy. The outer two galaxies were a known pair of active nuclei. The gas in the middle one, VV 275a, glows the way a weakly feeding black hole makes it glow, although it only just reaches the limit of what young stars can do in one of three tests, and shocks could do the same. DESI catalogues had already typed it as active; putting the three together is new. Another close trio, J1730+1710 (z = 0.243), holds a pair of active nuclei 31 kpc apart, and two hold a probable pair: J1422+3217 (z = 0.207, 31 kpc) and J0916+0409 (z = 0.314, 27 kpc). We found no earlier report of these pairs."
claim_type: candidate
kind: active-galaxy-group
moving: false
known_host: true
uat:
  - Active galactic nuclei
  - Galaxy mergers
  - Supermassive black holes
  - Interacting galaxies
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutouts:
    - src: findings/assets/vv-274-triple-active-nuclei/film-vv274.webp
      label: "VV 274 (top right) and VV 275, real Legacy Surveys picture. Yellow rings: active nuclei already known as a pair. Pink: the middle nucleus. Below, the hydrogen and nitrogen lines of each, left to right as in the picture"
    - src: findings/assets/vv-274-triple-active-nuclei/film-j1730.webp
      label: "J1730+1710: a nucleus with fast gas (broad lines) and a dust-hidden one, 31 kpc apart. The third galaxy, bottom left, looks like it is forming stars"
    - src: findings/assets/vv-274-triple-active-nuclei/film-j1422.webp
      label: "J1422+3217: a hidden active nucleus inside a ring-shaped spiral and a probable, weaker one below it, 31 kpc apart"
    - src: findings/assets/vv-274-triple-active-nuclei/film-j0916.webp
      label: "J0916+0409: a known quasar and, 27 kpc away, a galaxy that probably hides a second active nucleus"
  crosshair: false
  fov_arcsec: 56
  figure: findings/assets/vv-274-triple-active-nuclei/figure.svg
  figure_caption: "Animated. Top left: VV 274 (galaxy A) and VV 275 (B and C) in the Legacy Surveys. Top right: gas lines of the three nuclei after removing the starlight (grey: data, colour: fit). Bottom: shortest distance of each nucleus from the limit of what young stars can produce, in two separate tests, with errors. Galaxy C sits on the limit in the nitrogen test and beyond it in the sulfur test. The rows with J names are the other trios."
coords:
  ra_deg: 223.874250
  dec_deg: 32.831600
  epoch_mjd: null
identifiers:
  - "VV 274"
  - "VV 275"
  - "UGC 9603"
  - "MCG+06-33-010"
  - "MCG+06-33-009"
  - "MCG+06-33-011"
  - "V1CG 089"
  - "DESI 2843277166379009"
  - "DESI 39632936231767558"
  - "J1730+1710"
  - "DESI 39628199935612875"
  - "DESI 39628199935612770"
  - "J1422+3217"
  - "DESI 39628527858877837"
  - "DESI 39628527858877828"
  - "J0916+0409"
  - "DESI 39627889699720062"
  - "DESI 39627889699720059"
summary_rows:
  - label: "middle nucleus, nitrogen test"
    value: "on the limit: +0.01 ± 0.02 and +0.04 ± 0.04 dex"
    dim: "shortest distance beyond what young stars can do, in two spectra; other ways of removing the starlight give both signs"
  - label: "middle nucleus, sulfur test"
    value: "beyond it: +0.11 ± 0.02 and +0.13 ± 0.05 dex"
    dim: "the oxygen test agrees; hydrogen equivalent width 7.8 Å"
  - label: "VV 274 and VV 275, spacing"
    value: "28, 42 and 67 kpc"
    dim: "middle to B, middle to A, A to B; the stars of A and B differ by about 125 km/s along our view"
  - label: "J1730+1710"
    value: "31 kpc, z = 0.243, both active"
    dim: "broad-line nucleus (about 3,500 km/s) and a hidden one, +0.69 ± 0.16 dex in the nitrogen test; that one is weak, and the DESI catalogue does not flag it as active"
  - label: "J1422+3217"
    value: "31 kpc, z = 0.207, one certain, one probable"
    dim: "hidden nucleus +0.41 ± 0.05 dex; the weaker one +0.32 ± 0.24 dex, and +0.14 ± 0.26 in the sulfur test"
  - label: "J0916+0409"
    value: "27 kpc, z = 0.314, one certain, one probable"
    dim: "known quasar and a hidden nucleus, +0.47 ± 0.18 dex; their speeds differ by 577 km/s, close to our limit of 600"
  - label: "control: 1,556 galaxy trios with DESI spectra"
    value: "6 with two or more active nuclei"
    dim: "6.6 ± 2.5 expected if activity ignored the neighbours, so no excess is seen; a doubling would have been missed one time in three"
reproduce:
  command: "python3 findings/code/vv-274-triple-active-nuclei/check_nuclei.py"
  files:
    - path: findings/code/vv-274-triple-active-nuclei/check_nuclei.py
      label: Removes the starlight and measures every nucleus from the public spectra (about one minute)
    - path: findings/code/vv-274-triple-active-nuclei/nuclei.csv
      label: Positions, redshifts and spectrum numbers
    - path: findings/code/vv-274-triple-active-nuclei/measured.csv
      label: Line strengths, ratios, shortest distances from the limits and errors
    - path: findings/code/vv-274-triple-active-nuclei/sdss-1647-53531-0107.csv
      label: SDSS spectrum of galaxy B, copied here because the SDSS server was unreliable
    - path: findings/code/vv-274-triple-active-nuclei/old_stars.py
      label: Tests whether old stars could light the weak nucleus of J1730+1710, against 6,745 similar DESI galaxies
    - path: findings/code/vv-274-triple-active-nuclei/search/read.py
      label: Search step 1, reads the DESI DR1 active galaxy catalogue
    - path: findings/code/vv-274-triple-active-nuclei/search/sdss.py
      label: Search step 2, downloads the SDSS redshifts
    - path: findings/code/vv-274-triple-active-nuclei/search/groups.py
      label: Search step 3, links spectra into close groups
    - path: findings/code/vv-274-triple-active-nuclei/search/cls.py
      label: Search step 4, activity type of each spectrum
    - path: findings/code/vv-274-triple-active-nuclei/search/cls2.py
      label: Search step 5, adds the hydrogen rule and lists the groups
    - path: findings/code/vv-274-triple-active-nuclei/search/control.py
      label: Control with activity labels swapped between similar galaxies
    - path: findings/code/vv-274-triple-active-nuclei/search/leak.py
      label: Leak of a bright nucleus into neighbouring DESI fibres
  data_inputs: "DESI DR1 spectra from data.desi.lbl.gov; one SDSS spectrum; star templates from github.com/micappe/ppxf_data. The search scripts also need the 8.7 GB DESI DR1 file agnqso_desi.fits"
credit:
  observed_by: "DESI Collaboration (DR1); Sloan Digital Sky Survey; DESI Legacy Surveys. Galaxies A and B were listed as a pair of active nuclei by Liu et al. 2011 (ApJ 737, 101); the middle nucleus is typed as active in the DESI DR1 AGN/Galaxy Classification catalogue and by Pucha et al. 2026 (arXiv:2606.02699)"
  measured_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic)"
data:
  survey: "DESI DR1 and SDSS spectra; Legacy Surveys pictures; VLASS and LOFAR radio and WISE infrared surveys as checks"
  release: "DESI DR1 (iron, AGN/Galaxy Classification catalogue v1.0); SDSS DR20; Legacy Surveys DR9"
  usage_rules: "All public. DESI DR1 is CC BY 4.0."
known_check:
  date: "2026-12-25"
  sources:
    - "Pucha et al. 2026 (arXiv:2606.02699, Zenodo 21539891, 323,893 active nuclei from DESI DR1 line ratios): lists the middle nucleus twice, once for each spectrum"
    - "DESI DR1 AGN/Galaxy Classification catalogue: types the middle nucleus LINER in all three tests; the weak nucleus of J1730+1710 has no active flag there"
    - "Liu et al. 2011: lists A and B as a pair"
    - "Compact groups of Lee et al. 2017 (ApJ 835, 280): list this trio as V1CG 089; the middle galaxy, which had no SDSS spectrum then, is not marked active"
    - "Big MAC catalogue DR1 (dual and multiple active nuclei in papers up to 2020) and DESI DR1 quasar pairs (arXiv:2505.03103): apart from the known pair A and B, none of the four systems"
    - "Cosmic Pairs (arXiv:2607.27390): its object table is not public. By its rules it should hold the middle nucleus and A as a pair"
    - "Million Quasars v8: holds the middle galaxy as a narrow-line object, possibly by mix-up with B"
    - "About 30 papers on dual and triple active nuclei, NED, OpenAlex, Zenodo, Skydex. SIMBAD did not answer"
  result: "All three nuclei have been typed as active before. We found nobody who puts them together as a triple, and no earlier report of the other three pairs. Not found means not found in these sources on this date."
reported_to: "not yet"
---

## Plain-language summary
When galaxies collide, the giant black holes in their centres can start to feed. Candidate systems where two feed at once now number in the thousands, but only three with three at once are confirmed nearby (Schwartzman et al. 2025). VV 274 and VV 275 are a chain of three colliding galaxies about 800 million light-years away. The outer two were known to be active, and public spectra show that the one in the middle may be too.

## Introduction
A large DESI study listed over 7,000 candidate pairs of active galaxies but deliberately left out groups of three or more. We searched those groups.

## Methods
We combined 20 million DESI DR1 and SDSS spectra and found 18,395 groups with three or more separate spectra, each within 50 kpc and 600 km/s of another (2,000 km/s for distant quasars). In 46 groups, three or more spectra were flagged as active. Most were false: one bright nucleus whose light leaks into fibres placed on the same galaxy. In DESI, a broad-line nucleus shows up in 74% of neighbouring fibres 1.6 to 2 arcsec away, but in none of 115 at 5 to 7 arcsec. The pairs reported here are 5.9 to 9.2 arcsec apart, and the three nuclei of VV 274 and VV 275 at least 24. After the first look we added a rule that judges nuclei by their red hydrogen line, meant for those with faint blue hydrogen but applied to all. It marks the middle nucleus of VV 274 and VV 275 as active in one of its two spectra. We then removed the starlight from each spectrum and compared the gas lines with the most that star formation can produce.

## Results
The middle galaxy, VV 275a, was observed on two nights in 2022. Both spectra put it beyond the limit in the sulfur and oxygen tests, whichever way we remove the starlight. In the nitrogen test it sits on the limit. Its hydrogen glow is too strong for old stars, and about a fifth of it comes from a separate, narrow component that looks like star formation; the rest lies more clearly beyond the limit. It shows no broad lines, and neither radio nor infrared data show an extra sign of a black hole.

In J1730+1710 two nuclei are active, one with broad lines and one that passes both tests. The second has little hydrogen light (4 Å), which old stars could make, but its green oxygen line is stronger than in 99% of similar galaxies. J1422+3217 and J0916+0409 each hold one certain active nucleus. The second one in each has the right nitrogen and oxygen lines, but its blue hydrogen line is not detected, so it is only probable.

## Discussion
The middle nucleus is a candidate, not a proof. Its lines are of the weak type called LINER. In published models (Allen et al. 2008), a shock of 180 to 290 km/s explains them as well as a weakly feeding black hole does. Such a shock would need at least four times the power that the galaxy's young stars can supply, so the collision or an outflow from a black hole would have to drive it.

A Chandra exposure of about 20,000 seconds could show three separate X-ray points brighter than ordinary X-ray stars can make, which would make this one of the few confirmed triples. A faint result would not rule out a hidden black hole. The probable nuclei in J1422+3217 and J0916+0409 need deeper spectra.

## Corrections
2026-12-25, after we remeasured every nucleus with separate code:
- We had presented activity in the middle galaxy as new. DESI's own catalogue and Pucha et al. (2026) had already typed it as active.
- VV 274 is only the northern galaxy. The other two are VV 275, so the name is now VV 274 and VV 275.
- The middle nucleus is on the limit in the nitrogen test. We had written that it lies just above, and that other starlight models keep it there; they put it on either side.
- J1422+3217 and J0916+0409 are now called one certain and one probable nucleus each. We had said that two nuclei are active in every trio, and that the second one in J1422+3217 passes the sulfur test; it does not.
- Distances from the limits were measured straight up in the diagram, which made them look too large (+2.9 dex is now +0.69). They are now the shortest distances.
- The hydrogen equivalent width is 7.8 Å, not 9. The stars of the two outer galaxies differ by about 125 km/s, not less than 70; that was the gas.
- The ROSAT X-rays most likely come from a background quasar at z = 0.53, not from this group, so we removed them.
- Our control trios have DESI spectra for all three galaxies, so they do not include VV 274 and VV 275. The control tests the search as a whole, not this system.
