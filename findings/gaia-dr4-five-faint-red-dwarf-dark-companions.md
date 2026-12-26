---
id: gaia-dr4-five-faint-red-dwarf-dark-companions
name: Five faint red dwarfs with unseen companions (Gaia DR4)
batch_count: 5
short_description: Five faint red dwarfs on long orbits around unseen objects of about 0.6-1.6 solar masses, probably white dwarfs
claim: 'Five dark companion candidates from raw Gaia DR4 epoch astrometry of faint red dwarfs (G = 18.1-19.5) without a published orbit: Gaia DR4 4839014239358226048, 1.57 (1.03-3.92) Msun; Gaia DR4 34107640967918720, 1.35 (0.78-4.00) Msun; Gaia DR4 356518367589188736, 1.16 (0.70-3.15) Msun; Gaia DR4 2131687960876472704, 0.86 (0.65-1.53) Msun; Gaia DR4 1382534991737382144, 0.58 (0.44-0.91) Msun. Values are medians with 95% ranges, if the companions are dark. Their 3-sigma minimum masses are only 0.37-0.70 Msun. White dwarfs are the likely explanation. A neutron star is possible for the heaviest ones but is not claimed.'
claim_type: new discovery
status: candidate
kind: dark-companion
uat:
- Astrometric binary stars
- Compact objects
- White dwarf stars
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2026-12-25'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  blink_surveys:
  - dss2
  scale_label: 10" (~7,796 AU at 780 pc)
coords:
  ra_deg: 62.5580347
  dec_deg: -42.8547942
  epoch_mjd: 57936.0
identifiers:
- Gaia DR4 4839014239358226048
- Gaia DR4 34107640967918720
- Gaia DR4 356518367589188736
- Gaia DR4 2131687960876472704
- Gaia DR4 1382534991737382144
summary_rows:
- label: '...226048'
  value: 1.57 (1.03-3.92) Msun
  dim: 3-sigma minimum 0.70 · host 0.58 Msun · 780 pc · RA 62.5580, Dec -42.8548
- label: '...918720'
  value: 1.35 (0.78-4.00) Msun
  dim: 3-sigma minimum 0.58 · host 0.58 Msun · 663 pc · RA 44.8054, Dec +15.7194
- label: '...188736'
  value: 1.16 (0.70-3.15) Msun
  dim: 3-sigma minimum 0.43 · host 0.33 Msun · 373 pc · RA 31.4768, Dec +47.9647
- label: '...472704'
  value: 0.86 (0.65-1.53) Msun
  dim: 3-sigma minimum 0.53 · host 0.59 Msun · 671 pc · RA 283.3739, Dec +48.0687
- label: '...382144'
  value: 0.58 (0.44-0.91) Msun
  dim: 3-sigma minimum 0.37 · host 0.22 Msun · 289 pc · RA 245.1195, Dec +43.8436
viewer_data:
  export_pill: Five candidates · 0.6-1.6 Msun if dark · likely white dwarfs
  plot:
    mode: scatter
    x_label: Star brightness (G magnitude, fainter to the right)
    y_label: Companion mass (Sun = 1)
    series:
    - label: '4839014239358226048: 95% range'
      color: '#1d4ed8'
      style: line
      points:
      - - 18.412
        - 1.03
      - - 18.412
        - 3.92
    - label: '34107640967918720: 95% range'
      color: '#b45309'
      style: line
      points:
      - - 18.539
        - 0.78
      - - 18.539
        - 4.0
    - label: '356518367589188736: 95% range'
      color: '#15803d'
      style: line
      points:
      - - 19.513
        - 0.7
      - - 19.513
        - 3.15
    - label: '2131687960876472704: 95% range'
      color: '#7c3aed'
      style: line
      points:
      - - 18.108
        - 0.65
      - - 18.108
        - 1.53
    - label: '1382534991737382144: 95% range'
      color: '#be185d'
      style: line
      points:
      - - 19.286
        - 0.44
      - - 19.286
        - 0.91
    - label: Median mass
      color: '#111827'
      style: points
      points:
      - - 18.412
        - 1.57
      - - 18.539
        - 1.35
      - - 19.513
        - 1.16
      - - 18.108
        - 0.86
      - - 19.286
        - 0.58
    - label: 3-sigma minimum
      color: '#dc2626'
      style: points
      points:
      - - 18.412
        - 0.7
      - - 18.539
        - 0.58
      - - 19.513
        - 0.43
      - - 18.108
        - 0.53
      - - 19.286
        - 0.37
reproduce:
  command: cat findings/code/gaia-dr4-five-faint-red-dwarf-dark-companions/README.md
  files:
  - path: findings/code/gaia-dr4-five-faint-red-dwarf-dark-companions/README.md
    label: Download command and steps
  - path: findings/code/gaia-dr4-five-faint-red-dwarf-dark-companions/summary.json
    label: All quoted numbers
  - path: findings/code/gaia-dr4-five-faint-red-dwarf-dark-companions/orbit.py
    label: Epoch filtering and orbit fitting
  - path: findings/code/gaia-dr4-five-faint-red-dwarf-dark-companions/scan_test.py
    label: Scan-angle test
  - path: findings/code/gaia-dr4-five-faint-red-dwarf-dark-companions/4839014239358226048/analyze.py
    label: Mass floors, splits and orbit ranges (one per star)
  repo: null
  data_inputs: Gaia DR4 EPOCH_ASTROMETRY for five sources (ESA, or Gaia@AIP); Pan-STARRS1 DR2 and ZTF positions; GALEX catalogue (MAST)
credit:
  observed_by: ESA Gaia / DPAC
  measured_by: ESA Gaia DPAC (epoch data); independent refit by the submitter
  found_by: Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis
data:
  survey: Gaia
  release: DR4
  usage_rules: Public ESA Gaia archive data; credit ESA/Gaia/DPAC
known_check:
  date: '2026-12-25'
  sources:
  - SIMBAD (Harvard mirror, 10 arcsec)
  - VizieR (CfA mirror; the search was cut off, so not all catalogues were seen)
  - Zenodo 25122768 (candidates without official orbits)
  - GitHub code search
  - Skydex main and pull requests
  - all gaiadr4 nss_* solution tables
  - gaiadr3 orbit, acceleration, spectroscopic-trend and VIM tables
  - full text of 152 arXiv papers on Gaia DR4 since 2026-11-25
  result: No earlier claim found for any of the five. SIMBAD has no object within 10 arcsec of any. None has a row in the DR3 or DR4 non-single-star tables that we checked. The full OpenOrbit catalogue (arXiv 2612.30798) could not be obtained, so uninterpreted orbits may exist there.
reported_to: not yet
---

## Plain-language summary
Five faint red stars, about 900 to 2,500 light-years away, are each being pulled around by something we cannot see. The unseen objects probably weigh between half and one and a half times the Sun. Most are likely white dwarfs, the small hot cores left behind by stars like the Sun. The heaviest could be a neutron star, but nothing here shows that.

## Introduction
DR4's main orbit tables mostly cover stars brighter than G = 16.5, so many fainter wobbling stars have no published orbit. We searched for dark companions among them. These five passed every test we fixed in advance, but their minimum masses are too low for a page each.

## Methods
The first, second and fourth stars in the table come from a finished search of 13,913 stars. The third and fifth come from a search that covered G = 19-20 at parallax 1.5-15 mas, and G = 17.5-19 at parallax 0.7-1.5 mas within 10 degrees of the Galactic plane. That search was still running when this page was first written and has since finished: 65,210 stars were processed, 33,879 passed the data-quality cuts and were fitted, and no further candidate passed every check.

We fitted raw epoch astrometry using DR4's tentative parallax bias. The lightest dark companion on any orbit with P < 300 yr had to exceed the equal-mass main-sequence pair limit by 5%. That had to survive refits on odd and even transits, without each year, and after removing up to eight influential visits. The orbit also had to beat models with extra scan-angle terms, because partly resolved pairs can mimic orbits.

Left out: Gaia DR4 655637001232122880 passed the same tests, but a probably unrelated star 1.4 arcsec away may disturb its positions.

## Results
Masses are in Msun, with 95% ranges in brackets.

| Star (Gaia DR4) | G | Host mass | Distance (pc) | Companion mass | 3-sigma minimum | Lowest split | Period (yr) | Closest approach |
|---|---|---|---|---|---|---|---|---|
| 4839014239358226048 | 18.4 | 0.58 | 780 | 1.57 (1.03-3.92) | 0.70 | 0.50 | 8 (5-40) | 2016.8 |
| 34107640967918720 | 18.5 | 0.58 | 663 | 1.35 (0.78-4.00) | 0.58 | 0.40 | 12 (6-122) | 2017.9 |
| 356518367589188736 | 19.5 | 0.33 | 373 | 1.16 (0.70-3.15) | 0.43 | 0.25 | 31 (8-248) | 2018.8 |
| 2131687960876472704 | 18.1 | 0.59 | 671 | 0.86 (0.65-1.53) | 0.53 | 0.41 | 23 (7-228) | 2018.0 |
| 1382534991737382144 | 19.3 | 0.22 | 289 | 0.58 (0.44-0.91) | 0.37 | 0.26 | 20 (7-207) | 2016.2 |

"Lowest split" is the smallest 3-sigma minimum after leaving out part of the data. Every split still clears the pair limit, by at least 10%.

**Fits.** The orbits fit well: chi2 76, 53, 121, 70, 56 for 76, 69, 135, 77, 76 transits, in table order. Each beats acceleration plus jerk plus scan-angle terms, by BIC differences of 42 to 90.

**Ordinary companions.** One main-sequence star would need at least 1.8 times the mass its light allows, and a close pair at least 1.2 times, over a range of host masses.

**Old survey positions.** We compared Pan-STARRS1 and ZTF positions with the orbit predicted from Gaia alone.

| Star (Gaia DR4) | Years | Straight-line chi2 | Orbit chi2 | Numbers | Nearby stars that fit as badly |
|---|---|---|---|---|---|
| 4839014239358226048 | too far south | | | | |
| 34107640967918720 | 10 | 119 | 82 | 20 | 4 of 24 |
| 356518367589188736 | 3 | 25 | 6 | 6 | not available |
| 2131687960876472704 | 5 | 25 | 4 | 10 | 94 of 112 |
| 1382534991737382144 | 5 | 560 | 32 | 10 | 2 of 31 |

The orbit beats a straight line for all four stars tested, but by our preset rules the test is inconclusive for each. Three have fewer than the 8 years we require. For 34107640967918720, which has enough years, the orbit fits poorly (chance 2e-9). It also fits poorly for 1382534991737382144 (chance 0.0004).

**Ultraviolet.** GALEX shows nothing within 12 arcsec of any of the five. Its exposures would only have shown white dwarfs hotter than about 8,000-15,000 K, so cooler ones remain possible.

## Discussion
- **Candidates only:** no light from any companion has been identified, and nothing independent confirms the orbits.
- **Not neutron star claims:** all five 3-sigma minimums are well below the white dwarf limit of about 1.4 Msun. Faint stars picked for large motion also tend to have best masses that are too high.
- **Loose orbits:** Gaia saw only part of each orbit, so the periods are poorly known.
- **Host masses** come from brightness and distance alone, without spectra.
- **Decisive test:** repeated spectra would test the orbits, and blue spectra could reveal white dwarfs. Gaia DR5's longer time span should narrow the periods.
- Claude Code (Anthropic) did this analysis, and no astronomer has checked it.
