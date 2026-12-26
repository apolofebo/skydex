---
id: outbursts-forgotten-on-harvard-plates
name: "An unnoticed nova of September 1901 (ZTF24aaadpke), early outbursts of UY Vol and the rise of PDS 35 on Harvard plates"
batch_count: 3
short_description: "Harvard plates from two observatories independently show an unnoticed nova of 1901; Tycho confirms a later outburst"
claim: "Harvard plates taken in Cambridge and in Peru independently show the faint star ZTF24aaadpke as a nova of blue magnitude 8.8 in September 1901. Harvard plates also show the neutron-star binary UY Vol active in 1937/38, 1941, 1942 and 1944, decades before its discovery, and the steep rise of the young star PDS 35 between May 1979 and February 1981; Tycho independently saw it bright around 1991."
claim_type: new discovery
kind: outbursts found on archival photographic plates
uat:
  - Classical novae
  - Low-mass x-ray binary stars
  - FU Orionis stars
  - Photographic photometry
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/outbursts-forgotten-on-harvard-plates/figure.webp"
  figure_caption: "Three outbursts on Harvard plates. The small pictures are negatives with north up and east to the left; red ticks mark the place of the star. 1: the nova of 1901. 2: UY Vol; the pictures are sums of all plates of a period (number in brackets), small dots are single plates, large symbols means of an observing season. 3: PDS 35. Bars are 1 standard error."
coords:
  ra_deg: 318.127206
  dec_deg: 2.514051
  epoch_mjd: null
identifiers:
  - "ZTF24aaadpke"
  - "DESI J2112+0230"
  - "Gaia DR3 2692409891423255424"
  - "UY Vol"
  - "EXO 0748-676"
  - "PDS 35"
  - "WRAY 15-488"
  - "NSV 18321"
  - "TYC 8611-1847-1"
  - "Gaia DR3 5256807737168546048"
  - "2MASS J10014810-5912124"
summary_rows:
  - label: ZTF24aaadpke
    value: "nova of September 1901"
    dim: "8.8 on 20 September 1901, 17.2 today; three telescopes"
  - label: UY Vol
    value: "1937/38, 1941, 1942, 1944"
    dim: "blue magnitude 16.8 to 17.7; 101 plates; two telescopes in 1937/38, one later"
  - label: PDS 35
    value: "28 May 1979 to 8 February 1981"
    dim: "steep rise of the known outburst: blue magnitude 13.8 to 12.1; 10.1 by 1983"
reproduce:
  command: "python3 findings/code/outbursts-forgotten-on-harvard-plates/verify.py"
  files:
    - path: findings/code/outbursts-forgotten-on-harvard-plates/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/outbursts-forgotten-on-harvard-plates/objects.csv
      label: "The three stars: names, positions, dates, telescopes"
    - path: findings/code/outbursts-forgotten-on-harvard-plates/nova_1901_plates.csv
      label: "ZTF24aaadpke: eleven plates of 1901 and 1902"
    - path: findings/code/outbursts-forgotten-on-harvard-plates/uy_vol_plates.csv
      label: "UY Vol: brightness on 206 plates, 1933 to 1952"
    - path: findings/code/outbursts-forgotten-on-harvard-plates/pds35_plates.csv
      label: "PDS 35: plate magnitudes, 1890 to 1989"
    - path: findings/code/outbursts-forgotten-on-harvard-plates/other_measurements.csv
      label: "Values from Gaia, Tycho and an IAU Circular"
    - path: findings/code/outbursts-forgotten-on-harvard-plates/stamps.json
      label: "The small pictures of the figure"
    - path: findings/code/outbursts-forgotten-on-harvard-plates/plate_photometry.py
      label: "Brightness of a given place on a plate cutout"
    - path: findings/code/outbursts-forgotten-on-harvard-plates/verify.py
      label: "Recomputes the quoted numbers (standard library)"
    - path: findings/code/outbursts-forgotten-on-harvard-plates/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/outbursts-forgotten-on-harvard-plates/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "DASCH Data Release 7 (scans, plate lists and light curves of the Harvard plates); Gaia DR3 and DR4; Tycho-2; IAU Circular 4039"
credit:
  observed_by: "Harvard College Observatory (Cambridge; Arequipa, Peru; Bloemfontein, South Africa), digitised by DASCH; ESA Hipparcos (Tycho); ESA Gaia"
  measured_by: "Josh Ludan, with AI agents (Claude), from public plate scans"
  found_by: "The outbursts of 1901 to 1944 and the date of the rise of PDS 35: Josh Ludan, with AI agents (Claude). The outburst of PDS 35 itself: Contreras Peña et al. 2019"
data:
  survey: "DASCH (Harvard plates); Tycho; Gaia"
  release: "DASCH DR7; Tycho-2; Gaia DR3 and DR4"
  usage_rules: "Public data. This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. Cite Grindlay et al. 2012 (arXiv:1211.1051), ESA Gaia and Tycho-2."
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "SIMBAD", "VSX, GCVS and NSV (VizieR)", "arXiv", "Transient Name Server (stored lists)", "IAU Circulars of 1985", "web search", "Skydex"]
  result: "Known: ZTF24aaadpke as a nova-like star (VSX) and magnetic cataclysmic variable (DESI list, VizieR J/ApJS/282/26), not as a nova; UY Vol from its outbursts of 1985 to 2008 and 2024/25; the outburst of PDS 35 (arXiv:1904.04068), placed there between 1980 and 1984. We found no earlier report of the outbursts of 1901 and 1937 to 1944 or of the date of the rise of PDS 35. The search of old plates for UY Vol by its discoverers used sky survey plates, not Harvard plates (1985PASP...97.1092W). A study of 25 X-ray binaries that used Harvard plates (arXiv:2507.13515) has nothing before about 1982 for UY Vol. The Skydex entry harvard-plates-four-bh-outbursts (25 December 2026) has outbursts of four black-hole binaries, none of these three stars; a list of dwarf-nova eruptions on Harvard plates (S. Premkrishna, GitHub, 22 December 2026) has none either. Full log: findings/code/outbursts-forgotten-on-harvard-plates/searches.json."
reported_to: "not yet"
---

## Plain-language summary

In September 1901 a star in the small constellation Equuleus flared up at least two-thousandfold and faded within weeks. Nobody seems to have noticed, but three telescopes of Harvard College Observatory had photographed it. Old Harvard plates also show forgotten outbursts of a neutron star, and when a young star flared up.

## Introduction

Harvard photographed the whole sky from about 1885 to 1989; the DASCH project has scanned the plates (Grindlay et al. 2012, arXiv:1211.1051). They show how binaries with neutron stars and black holes behaved before X-ray satellites. Old outbursts of A0620-00 (1917) and XTE J1118+480 (1927, 1928, 1934) were found on them, the latter by the DASCH team (Schaefer 2025, arXiv:2507.13515), and lately those of four more black-hole binaries (Skydex, harvard-plates-four-bh-outbursts).

## Methods

We searched the DASCH light curves of about 3,400 accreting stars and several hundred dusty ones. On the plate scans we then measured the place of each candidate, tied to Gaia stars, with empty places nearby and plates from other years as controls.

## Results

| Star (RA, Dec) | Seen on the plates | Blue magnitude | Telescopes |
|---|---|---|---|
| ZTF24aaadpke (318.12721, +2.51405) | nova, 17 September to 14 November 1901 | 8.8 → 15.0; today 17.2 | 8-inch and 1.5-inch, Cambridge; 8-inch, Peru |
| UY Vol (117.14042, −67.75208) | active December 1937 to April 1938; 1941; 1942; March 1944 | 16.8 to 17.7 | 1937/38: 10-inch and 8-inch; later 10-inch alone |
| PDS 35 (150.45047, −59.20348) | steep rise between 28 May 1979 and 8 February 1981 | 13.8 → 12.1; 10.1 by 1983 | Damon camera; Tycho (10.4 around 1991) |

**The nova.** An hour-long plate from Peru on 6 September shows nothing at the place, though neighbours of magnitude 14.7 are there. The star stood at about 9.4 on 17 September, 8.82 ± 0.22 on 20 September, 13.87 ± 0.11 on 4 October and 14.97 ± 0.24 on 14 November; the 8-inch plates put it within 2 arcseconds of the Gaia star. The Gaia DR4 parallax (0.10 ± 0.06 mas) means more than 3.7 kpc (3 standard errors), so it outshone absolute magnitude −4: far too bright for a dwarf nova. Its top probably fell between the first two dates.

**UY Vol = EXO 0748-676.** It was found in outburst in 1985, and a sky survey plate from before shows nothing down to magnitude 23 (Wade et al. 1985, PASP 97, 1092). That outburst ended in 2008, the next lasted ten months in 2024/25 (Knight et al. 2026, arXiv:2610.00495). On 50 plates from 1933 to April 1937 it is absent. Two 8-inch plates of 10 and 11 December 1937 show it (3.5 and 3.8 standard errors), as do 40 plates of the 10-inch until April 1938 taken together. It was gone in the winter of 1938/39 and on 24 January 1941, back at 17.0 from February to May 1941, as bright as in 1985, near 17.7 in 1942 and March 1944, and gone by 1945. Two plates of 1952 make another outburst probable.

**PDS 35.** Contreras Peña et al. (2019, arXiv:1904.04068) found this outburst and placed it between 1980, when a sky survey picture still shows the star faint, and 1984; it now counts as an FU Orionis star (Carvalho & Hillenbrand 2026, arXiv:2604.19975). On the blue plates it stood near 14.7 before 1955 and near 13.7 from 1971 to May 1979, had reached 12.1 on 8 February 1981 and 10.1 by January 1983.

## Discussion

**Limits.** No spectrum of the 1901 nova is known to us. The activity of UY Vol in 1941 to 1944 rests on one telescope. Whether UY Vol rested between 1941 and 1944 is open.

**What would settle it:** a deep image of ZTF24aaadpke in the light of hydrogen. Gas thrown out in 1901 at 1,000 km/s would now form a shell about 5 arcseconds in radius at 5 kpc.
