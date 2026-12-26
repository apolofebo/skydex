---
id: tic-56130899-hidden-dwarf-nova
name: "TIC 56130899: an eclipsing dwarf nova hidden in the light of a Sun-like star"
short_description: "TESS and ASAS-SN independently detected outbursts of an eclipsing dwarf nova hidden beside a Sun-like star"
claim: "TESS and ASAS-SN independently detected the same outbursts (December 2018, November 2020, October 2026) of an eclipsing SU UMa dwarf nova; Gaia and, independently, ZTF place the outburst light about 0.3 to 0.4 arcsec north-west of the G 11.8 star TIC 56130899, so it is probably the star's companion. The eclipses, every 125.277 minutes from 2018 to 2026 and also inside the outbursts, and the superhumps rest on TESS alone."
claim_type: new discovery
kind: eclipsing dwarf nova beside a Sun-like star
uat:
  - Dwarf novae
  - SU Ursae Majoris stars
  - Eclipsing binary stars
  - Wide binary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/tic-56130899-hidden-dwarf-nova/figure.webp"
  figure_caption: "(a) TESS sector 98, quiet light folded on 125.277 minutes: a hump, then a narrow eclipse. Right: a comparison star of similar brightness, folded in the same way. (b) Outbursts of the hidden dwarf nova in ASAS-SN (orange), diluted by the G star's light. Blue bands: TESS sectors 5, 32, 98, 109 and 110. Triangles: outbursts seen by Gaia. (c) Offset of the extra light from the G star (yellow star), measured separately by Gaia (three scans, without that of March 2017) and ZTF (second fit). Grey ring: 0.3 to 0.4 arcsec. Cross: where a motionless background star would stand today. Bars: 1 standard error."
coords:
  ra_deg: 71.07739
  dec_deg: -10.40722
  epoch_mjd: null
identifiers:
  - "TIC 56130899"
  - "Gaia DR3 3184318611867438720"
  - "Gaia DR4 3184318611867438720"
  - "2MASS J04441852-1024256"
  - "GSC 05324-01381"
  - "UCAC4 398-006889"
  - "ZTF18acuxwwc"
  - "ZTF24abqqgfo"
  - "1eRASS J044418.4-102425"
  - "GALEX J044418.5-102424"
summary_rows:
  - label: Orbit
    value: "125.277 minutes"
    dim: "TESS, one clock from 2018 to 2026"
  - label: Eclipse
    value: "7.5 ± 0.5 minutes wide"
    dim: "hides 0.10 % of the G star's light (TESS sector 98)"
  - label: Eclipse in outburst
    value: "6 to 8 % of the extra light"
    dim: "TESS, November 2020 and October 2026: what erupts is what is eclipsed"
  - label: Superhumps
    value: "4.2 and 4.4 % longer than the orbit"
    dim: "TESS, long outbursts of November 2020 and October 2026"
  - label: Offset from the G star
    value: "about 0.3 to 0.4 arcsec to the north-west"
    dim: "Gaia and, independently, ZTF"
  - label: Pair with the G star
    value: "probable, not proven"
    dim: "If so: 319.8 ± 1.2 pc, about 95 to 130 au apart on the sky"
reproduce:
  command: "python3 findings/code/tic-56130899-hidden-dwarf-nova/verify.py"
  files:
    - path: findings/code/tic-56130899-hidden-dwarf-nova/README.md
      label: "What each file is, and how the numbers come about"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/tess_sector005.csv
      label: "TESS sector 5, 2018"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/tess_sector032.csv
      label: "TESS sector 32, 2020"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/tess_sector098.csv
      label: "TESS sector 98, 2025"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/tess_sector109.csv
      label: "TESS sector 109, 2026"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/tess_sector110.csv
      label: "TESS sector 110, 2026"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/comparison_star_sector098.csv
      label: "Comparison star in TESS sector 98"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/tess_controls.csv
      label: "Strength of the clock against 16 stars and 24 empty places"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/asassn_nights.csv
      label: "ASAS-SN brightness, 2013 to 2026"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/gaia_brightness.csv
      label: "Gaia DR4 brightness of TIC 56130899"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/gaia_scans.csv
      label: "Offset along four scan directions of Gaia"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/offsets.csv
      label: "Offsets by Gaia and by ZTF, season by season"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/bright_star_counts.csv
      label: "Gaia stars at least this bright, by latitude (for the chance estimate)"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/galex_sunlike_stars.csv
      label: "GALEX ultraviolet brightness of 90 similar stars nearby"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/ztf_image_positions.csv
      label: "Place of the star in 177 ZTF images, for the second fit"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/tess_photometry.py
      label: "From public TESS cutouts to the light curves"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/tic-56130899-hidden-dwarf-nova/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "TESS full-frame images, sectors 5, 32, 98, 109, 110 (MAST, TESScut); ASAS-SN Sky Patrol; Gaia DR4 epoch photometry, astrometry and spectra; ZTF science images (IRSA); GALEX all-sky survey (VizieR II/335)"
credit:
  observed_by: "NASA TESS; ASAS-SN; ESA Gaia; ZTF; NASA GALEX"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Josh Ludan, with AI agents (Claude); X-ray source and its place on the G star: SRG/eROSITA"
data:
  survey: "TESS; ASAS-SN; Gaia; ZTF"
  release: "TESS sectors 5, 32, 98, 109, 110; ASAS-SN Sky Patrol; Gaia DR4; ZTF public images"
  usage_rules: "Public data. Cite NASA/MIT/TESS and MAST; ASAS-SN (Shappee et al. 2014, ApJ 788, 48; Kochanek et al. 2017, PASP 129, 104502); ESA/Gaia/DPAC; ZTF and IRSA; eRASS1"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "VSX (VizieR copy)", "Ritter & Kolb catalogue", "Downes et al. catalogue", "VizieR", "Transient Name Server (stored lists)", "ALeRCE", "Washington Double Star Catalog", "ExoFOP", "web search"]
  result: "A search of NASA ADS on 25 December 2026 under the star's names found no paper. Known before: the X-ray source 1eRASS J044418.4-102425, listed as the corona of the G star (2024A&A...684A.121F); the alerts ZTF18acuxwwc and ZTF24abqqgfo, without a class in ALeRCE. The object is not in VSX, in the catalogues of cataclysmic variables we searched, in the stored lists of the Transient Name Server or among the 48 pairs of 2025PASP..137g4201S. ExoFOP holds no sharp images and no spectra of TIC 56130899, and the archives of ESO, HST, Keck (NIRC2) and Gemini hold no sharp image within 60 arcsec. SIMBAD lists nothing within 20 arcsec. Not checked: the lists of SOAR speckle images. Full log: findings/code/tic-56130899-hidden-dwarf-nova/searches.json."
reported_to: "not yet"
---

## Plain-language summary

A white dwarf that steals gas from a small partner and often flares up has been hiding in the glare of a Sun-like star. TESS sees it eclipse every 125 minutes; if it belongs to the bright star, that star gives us its distance, and later perhaps its age.

## Introduction

In a dwarf nova, gas from a small star piles up around a white dwarf until the disc flares. Few are known to have a Sun-like companion: 12 of the 48 cataclysmic variables with wide companions tabulated by Shariat et al. (2025, PASP 137, 074201), by our cut. Their closest pair is 1.05 arcsec apart; ours isn't listed. Spectra betray closer cases: the eclipsing EC 19314-5915 also shows a G star (Buckley et al. 1992, MNRAS 258, 285).

## Methods

We measured TESS images of five sectors, with 16 stars of similar brightness and 24 empty places as controls. Inside the outbursts we took out the superhumps (waves slightly slower than the orbit) before looking for the eclipse. Gaia DR4 (four scan directions in outburst, 2015 to 2017) and ZTF images (outburst minus quiet nights) each give the place of the extra light.

## Results

**An eclipsing dwarf nova 0.3 to 0.4 arcsec from TIC 56130899.**

| What | Value | Data |
|---|---|---|
| Middle of eclipse, BJD(TDB) | 2461020.04064(27) + 0.08699791(2) E | TESS 2018 to 2026 |
| Eclipse | 7.5 ± 0.5 minutes wide at half depth; hides 0.10 % of the G star's light | TESS sector 98 |
| Eclipse during outbursts | hides 6 to 8 % of the extra light; 12 to 28 sigma in each of five stretches | TESS sectors 32 and 109 |
| Superhumps, November 2020 | 11.029(4) per day, 4.2 % slower than the orbit | TESS sector 32 |
| Superhumps, October 2026 | about 10.75, then 11.010(5) per day, 7 and 4.4 % slower | TESS sector 109 |
| Offset from the G star, Gaia, three scans | 0.17 ± 0.04 west, 0.20 ± 0.03 arcsec north | 2015 and 2016 |
| The same with the scan of 8 March 2017 | 0.25 ± 0.02 west, 0.27 ± 0.02 arcsec north | 2015 to 2017 |
| Offset, ZTF g | 0.24 ± 0.06 west, 0.34 ± 0.06 arcsec north | 2018 to 2026 |
| Offset, ZTF r (centre of the star saturated) | 0.16 ± 0.06 west, 0.13 ± 0.12 arcsec north | 2018 to 2026 |
| Offset, ZTF, second fit (share of the extra light measured) | g: 0.24 ± 0.04 west, 0.32 ± 0.05 north; r: 0.25 ± 0.06 west, 0.23 ± 0.09 arcsec north | 177 images, 2018 to 2026 |

The quiet light repeats a hump and a narrow dip every 125.277 minutes, on one clock since 2018; no control shows it. The dip reaches 16 sigma in sector 98 and 8 in sector 110, shuffled cycles at most 4.4.

**One object, not two.** In both long outbursts the eclipse goes on, on the same clock, and takes its share of the extra light: what erupts is what is eclipsed. The superhumps mark an SU UMa star. ASAS-SN saw the same outbursts as TESS, among 46 brightenings since 2014. Gaia caught four, three of them also seen by ASAS-SN; ZTF ten.

**The place rests on Gaia and ZTF**, which each see the outburst light shifted to the north-west; TESS and ASAS-SN are too coarse. Gaia lists no other star within 25 arcsec. GALEX saw far-ultraviolet light of magnitude 17.7; the next brightest of 90 similar stars nearby reaches 21.2.

## Discussion

**Probably a pair, not proven.** For it: by chance, about one star in 100 million has a cataclysmic variable this close; among the 2.65 million Gaia stars at least this bright we expect 0.1 cases. At the star's distance the outbursts have ordinary brightness. Gaia's three scans and ZTF favour common motion (chi-squared 8.3, against 30.0 for a motionless background star; 6.8 against 13.4 with ZTF's scale free). Gaia alone can't tell. If paired, they are 319.8 ± 1.2 pc away and 95 to 130 au apart on the sky.

**What would settle it:** a sharp image. A companion still stands at 0.3 to 0.4 arcsec, a background star now at 0.7 to 0.8.

**X-rays.** Freund et al. (2024, A&A 684, A121) list the X-ray source as the G star's corona; the hidden system is another candidate.

**Limits.** The dwarf nova's quiet brightness can't be separated from the star's. Gaia recorded the star twice on 8 March 2017, which may distort that scan: 0.37 arcsec with it, 0.26 without; ZTF's second fit: 0.39.

A search of NASA ADS on 25 December 2026 under the star's names found no paper.
