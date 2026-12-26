---
id: supernovae-that-were-something-else
name: "Supernovae that were probably something else: black-hole flares (SN 2022wqo, SN 2022gzi), a restless active nucleus (SN 2018lkg), a dwarf nova (AT 2016isf), and the open case SN 2022saz"
batch_count: 5
short_description: "NEOWISE and SPHEREx independently detected infrared glows of three 2022 supernovae, two probably black-hole flares"
claim: "NEOWISE and SPHEREx independently detected the lasting infrared glow of SN 2022wqo, SN 2022gzi and SN 2022saz, listed as type IIn supernovae in the centres of galaxies. Highly ionised iron in the 2022 spectrum of SN 2022wqo, and an active nucleus seen nine months before SN 2022gzi, make flares of the central black holes the likely cause of these two."
claim_type: characterization
kind: Transients with a second reading
uat:
  - Tidal disruption
  - Active galactic nuclei
  - Supernovae
  - Dwarf novae
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/supernovae-that-were-something-else/figure.webp"
  figure_caption: "Top left: added light of three galaxies at 4.6 micrometres, above the level before the events (dots NEOWISE, squares SPHEREx). Top right: iron and oxygen lines in the Palomar spectrum of SN 2022wqo, 26 October 2022. Middle left: DESI spectrum of the galaxy of SN 2022gzi, June 2021, before the first alert (the wavelength axis is cut at the dotted line). Middle right: added light of the nucleus of UGC 3660 since 2012; quiet levels are uncertain by about 100 microjansky. Bottom left: its rise in January 2020, TESS 6-hour means and ZTF. Bottom right: the outbursts of AT 2016isf; bars are 1 standard error where drawn."
coords:
  ra_deg: 118.06292
  dec_deg: -1.14111
  epoch_mjd: null
identifiers:
  - "SN 2022wqo"
  - "ZTF22abizuah"
  - "ATLAS22bhuy"
  - "WISEA J075215.10-010828.1"
  - "Gaia DR4 3082480543531817088"
  - "SN 2022gzi"
  - "ZTF22aaetqzk"
  - "ATLAS22nuf"
  - "Gaia22cei"
  - "SDSS J174604.85+421634.6"
  - "Gaia DR4 1345908236487838080"
  - "SN 2022saz"
  - "ZTF22abcesfo"
  - "ATLAS22bcvt"
  - "Gaia22dnv"
  - "WISEA J014909.01+083035.0"
  - "Gaia DR4 2569133163113083520"
  - "UGC 3660"
  - "SN 2018lkg"
  - "AT 2025zqk"
  - "ZTF19aakykhn"
  - "Gaia19asm"
  - "GOTO25ihv"
  - "MASTER OT J070634.76+635056.9"
  - "SRGA J070636.4+635109"
  - "WTP14acyxyr"
  - "Gaia DR4 1099887149653797120"
  - "AT 2016isf"
  - "ASASSN-16on"
  - "AT 2021agfm"
  - "Gaia21fnc"
  - "Gaia DR4 4787151895080891264"
summary_rows:
  - label: SN 2022wqo
    value: "probably a black-hole flare"
    dim: "2.90 mJy at 4.6 micrometres, 2.5 x 10^51 erg by 2024; lines of [Fe X], [Fe XI], [Fe XIV]"
  - label: SN 2022gzi
    value: "probably a black-hole flare"
    dim: "2.06 mJy, 1.5 x 10^51 erg by 2024; active nucleus nine months before"
  - label: SN 2022saz
    value: "open: black-hole flare or supernova in thick dust"
    dim: "2.37 mJy, 1.9 x 10^51 erg by 2024; no iron lines, no earlier sign of activity"
  - label: SN 2018lkg = AT 2025zqk
    value: "very probably the nucleus of UGC 3660"
    dim: "Known active nucleus; at least six active periods since 2012"
  - label: AT 2016isf = AT 2021agfm
    value: "dwarf nova"
    dim: "Four outbursts, 2016 to 2021; the star moves across the sky"
reproduce:
  command: "python3 findings/code/supernovae-that-were-something-else/verify.py"
  files:
    - path: findings/code/supernovae-that-were-something-else/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/supernovae-that-were-something-else/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/supernovae-that-were-something-else/neowise_visits.csv
      label: "NEOWISE and AllWISE brightness of three galaxies, one mean per visit"
    - path: findings/code/supernovae-that-were-something-else/spherex_exposures.csv
      label: "SPHEREx brightness of three galaxies and four control galaxies"
    - path: findings/code/supernovae-that-were-something-else/host_level.csv
      label: "Infrared level of the same galaxies in WISE images from before 2021"
    - path: findings/code/supernovae-that-were-something-else/ztf_alerts.csv
      label: "ZTF alerts of the three events of 2022"
    - path: findings/code/supernovae-that-were-something-else/gaia_dr4_sources.csv
      label: "The nuclei and the star in Gaia DR4"
    - path: findings/code/supernovae-that-were-something-else/sn2022wqo_lines.csv
      label: "Lines measured in the public classification spectrum of SN 2022wqo (WISeREP object 22023)"
    - path: findings/code/supernovae-that-were-something-else/sn2022gzi_host_desi_2021.csv
      label: "DESI spectrum of the galaxy of SN 2022gzi around its lines"
    - path: findings/code/supernovae-that-were-something-else/ugc3660_light.csv
      label: "Added light of the nucleus of UGC 3660 since 2012: PTF, ZTF, Gaia"
    - path: findings/code/supernovae-that-were-something-else/ugc3660_tess_january_2020.csv
      label: "TESS light curve of UGC 3660, sector 20, 6-hour means"
    - path: findings/code/supernovae-that-were-something-else/at2016isf_light.csv
      label: "Brightness of AT 2016isf: Gaia, SkyMapper, ASAS-SN"
    - path: findings/code/supernovae-that-were-something-else/at2016isf_tess.csv
      label: "TESS light curves of AT 2016isf, sectors 5 and 31, 2-hour medians"
    - path: findings/code/supernovae-that-were-something-else/neowise_photometry.py
      label: "From the NEOWISE tables to the visits"
    - path: findings/code/supernovae-that-were-something-else/spherex_photometry.py
      label: "From the SPHEREx and WISE images to the brightness"
    - path: findings/code/supernovae-that-were-something-else/ugc3660_difference_images.py
      label: "UGC 3660: ZTF and PTF difference images"
    - path: findings/code/supernovae-that-were-something-else/ugc3660_tess_photometry.py
      label: "UGC 3660: from the TESS images to the light curve"
    - path: findings/code/supernovae-that-were-something-else/at2016isf_tess_photometry.py
      label: "AT 2016isf: from the TESS images to the light curve"
    - path: findings/code/supernovae-that-were-something-else/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/supernovae-that-were-something-else/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "NEOWISE and AllWISE single exposures, SPHEREx images and unWISE images (IRSA); ZTF alerts (ALeRCE) and images (IRSA); PTF images (IRSA); TESS full-frame images, sectors 5, 20 and 31 (MAST); Gaia Science Alerts and Gaia DR4 (ESA); SkyMapper DR4; DESI DR1; WISeREP spectra"
credit:
  observed_by: "NEOWISE; SPHEREx; ZTF; PTF; TESS; Gaia; SkyMapper; DESI; Palomar Observatory (spectrum of SN 2022wqo: S. Anand and T. Ahumada, reduced by Y. Sharma, ZTF; from WISeREP)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images, alerts and spectra"
  found_by: "The three events of 2022: ZTF; SN 2018lkg: MASTER; AT 2025zqk: GOTO; AT 2016isf: ASAS-SN; AT 2021agfm: Gaia (TNS reports). Infrared glows and new readings: Josh Ludan, with AI agents (Claude)"
data:
  survey: "NEOWISE; SPHEREx; ZTF; TESS; Gaia"
  release: "NEOWISE-R 2024; SPHEREx quick release 3; DESI DR1; Gaia DR4; TESS sectors 5, 20, 31"
  usage_rules: "Public data. Cite NEOWISE, SPHEREx and IRSA, ZTF and ALeRCE, TESS and MAST, Gaia, SkyMapper, DESI, WISeREP (Yaron & Gal-Yam 2012, PASP 124, 668), and the Transient Name Server reports"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "SIMBAD", "yearly lists of transients 2000 to 2026", "arXiv", "VizieR", "Gaia DR4", "web search", "Skydex"]
  result: "Known: all five events (TNS reports) and the classes they were given. SN 2022gzi and SN 2022saz are in the ZTF sample of superluminous supernovae (arXiv:2408.15086), which weighed whether SN 2022gzi is a contaminant and kept it; arXiv:2611.10140 keeps SN 2022saz, and arXiv:2608.30309 notes a second bump of SN 2022gzi; Gaia DR4 lists the nucleus of SN 2022wqo as an active nucleus. UGC 3660 is a published active nucleus (arXiv:2208.10963; arXiv:2107.05879) and infrared flare (arXiv:2601.22309), and SN 2018lkg was doubted as a supernova before (arXiv:2403.10398). The Gaia alert Gaia21fnc names ASASSN-16on. Not found in earlier reports: the infrared glows and iron lines of the 2022 events, the TESS rise of January 2020, AT 2025zqk as a flare of the same nucleus, AT 2016isf as a dwarf nova. NASA ADS full text, asked under the SN, AT, ZTF and ATLAS names, has no text on these points. Full log: findings/code/supernovae-that-were-something-else/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Five lights in the sky were taken for supernovae by colleagues who had less data than exists today. Two look like meals of black holes, one is a restless galaxy nucleus, one is a binary star in our own Galaxy, and one stays open.

## Introduction

A black hole that suddenly swallows gas and a supernova inside dense gas can show the same bright hydrogen lines. Dust around a black hole then glows in the infrared for years, and dwarf novae betray themselves by erupting again. AT 2022rze, once listed as a superluminous supernova, was traced to an active nucleus by the same team (arXiv:2505.23731).

## Methods

We measured NEOWISE and SPHEREx images of the three galaxies separately (four control galaxies agree to 7 %), read public spectra (WISeREP, DESI), and joined public light curves of the other two.

## Results

All three events of 2022 lie within 0.15 arcseconds of their galaxy's nucleus.

| Object (RA, Dec) | Reported as | What the data show | Seen by | Most likely |
|---|---|---|---|---|
| SN 2022wqo (118.06292, −1.14111), z 0.0935 | IIn | 4.6 µm: +2.90 mJy (March 2023), +1.07 ± 0.14 (October 2026); 2.5 × 10⁵¹ erg by March 2024; iron lines | NEOWISE, SPHEREx, Palomar | black-hole flare |
| SN 2022gzi (266.52017, +42.27625), z 0.0896 | IIn, superluminous | +2.06 mJy (August 2022), +0.97 ± 0.16 (August 2026); 1.5 × 10⁵¹ erg by March 2024 | NEOWISE, SPHEREx, DESI | black-hole flare |
| SN 2022saz (27.28750, +8.50978), z 0.080 | IIn, superluminous | +2.37 mJy (July 2024), +2.23 ± 0.15 (July 2026); 1.9 × 10⁵¹ erg by July 2024 | NEOWISE, SPHEREx | open: black-hole flare or supernova in thick dust |
| SN 2018lkg = AT 2025zqk (106.64507, +63.84892), z 0.014 | IIn | g 17.46 → 16.67 → 17.05 on 3, 16 and 28 January 2020 | ZTF, TESS, Gaia | very probably the active nucleus of UGC 3660 |
| AT 2016isf = AT 2021agfm (72.03572, −46.47622) | probable supernova | outbursts on 5 Dec 2016 (V 16.9), 23 Nov 2018 and 11 Nov 2020 (T 16.7), 11 Dec 2021 (G 17.0); quiet G 19.8 | ASAS-SN, TESS, SkyMapper, Gaia | dwarf nova |

**SN 2022wqo.** The public classification spectrum (26 October 2022, near the top) shows [Fe X], [Fe XI] and [Fe XIV] at 10 to 16 times their errors. [O I] cannot mimic [Fe X]: its stronger line at 6300 is absent. [Fe X] has about 0.6 of the light of [O III]; 0.2 is the usual border to ordinary active nuclei (arXiv:2601.20964). It reaches at least 1.6 × 10⁴⁰ erg/s, 50 times the best in SN 2005ip, a type IIn supernova with such lines (arXiv:0809.5079). The tidal disruption AT 2022upj showed them at its peak too (arXiv:2406.11972).

**SN 2022gzi.** A DESI spectrum nine months before the first alert shows an active nucleus: [O III] several times Hβ, [N II] 0.7 of Hα. Pessi et al. (2025, arXiv:2408.15086) found it the reddest of 107 superluminous supernovae, weighed whether it was a contaminant, and kept it pending further study.

**SN 2022saz.** We see no iron lines, no earlier activity. ePESSTO+ also compared it with type Ia and Ic supernovae (2022TNSAN.195); a study of 106 superluminous supernovae keeps it (arXiv:2611.10140).

**UGC 3660.** Its nucleus is a known Seyfert 1.8 (arXiv:2208.10963) with an infrared flare (arXiv:2601.22309). Reguitti et al. (2024, arXiv:2403.10398) already doubted the supernova and showed the outburst of 2013. We add that AT 2025zqk sits on the same nucleus, and that its light doubled within two weeks in January 2020 (ZTF), a rise TESS shows hour by hour. It was active at least six times between 2012 and 2026.

**AT 2016isf.** ASAS-SN announced a probable supernova in a faint galaxy (ATel 9827); Gaia's alert already links both names. The star moves by 2.6 milliarcseconds a year (over 14 errors on each axis), so it belongs to our Galaxy.

## Discussion

**Limits.** The energies assume simple black bodies. A very bright supernova in thick dust is excluded for none of the three. We found no spectrum of SN 2022wqo's galaxy from before 2022, so its iron lines may be older; Gaia DR4 calls that nucleus active, from a flicker of only 6 % before 2020. "Black hole" is inferred from place, energy and lines; no useful X-ray observation exists. SN 2018lkg may include a torn star. We know no spectrum of AT 2016isf.

**What would settle it:** one new spectrum of each galaxy (iron lines faded or gone, broad hydrogen lines) and a short X-ray exposure.
