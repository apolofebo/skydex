---
id: seven-supernovae-rising-in-tess
name: "Seven supernovae whose early rise TESS recorded: AT 2026vfv (GOTO26gwx) with two peaks, SN 2026icy, AT 2026ymf and four more"
batch_count: 7
short_description: "TESS and ATLAS each saw two peaks of supernova AT 2026vfv; TESS recorded the early rise of six more supernovae"
claim: "TESS and ATLAS each saw two peaks of the supernova AT 2026vfv (GOTO26gwx, discovered by GOTO); TESS followed it from first light on 19 July 2026, about half a day (0.4 to 0.9 days) before the discovery. TESS also recorded the early rise of six more: ATLAS independently detected the early plateau of SN 2026icy (Type Ic), AT 2026ymf from its discovery on and SN 2024ox (Type Iax) six days before its discovery; Gaia independently detected the main rise of SN 2019fmb (Type IIn) and AT 2018jgq at the end of its rise, but AT 2020tgp only in its fade."
claim_type: characterization
kind: supernovae seen by TESS during their rise
uat:
  - Supernovae
  - Light curves
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-25"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/seven-supernovae-rising-in-tess/figure.webp"
  figure_caption: "The seven supernovae in TESS (blue circles) and in a second telescope. The scale is that of the second telescope; TESS is multiplied by one factor per supernova. Day 0 is the start of the rise (dashed; where only a range is known, its middle), for SN 2019fmb the steepening, for AT 2020tgp the top. Dotted: first report (time of its image). SN 2019fmb was known since May 2019. Open circles: TESS images whose level is taken from ATLAS. Yellow: the two peaks of AT 2026vfv. From its ATLAS points the small level measured before the supernova is taken off. Bars: 1 standard error, without the uncertain level of TESS as a whole; points in strong stray light are left out."
coords:
  ra_deg: 29.28774
  dec_deg: -35.31490
  epoch_mjd: null
identifiers:
  - "AT 2026vfv"
  - "GOTO26gwx"
  - "SN 2026icy"
  - "ATLAS26drb"
  - "AT 2026ymf"
  - "ATLAS26jth"
  - "SN 2019fmb"
  - "PS19ahl"
  - "ZTF19aavyvbn"
  - "ATLAS19bbhu"
  - "Gaia DR4 1574258075520255616"
  - "AT 2018jgq"
  - "Gaia18dzi"
  - "DNTTM-SN1"
  - "AT 2020tgp"
  - "Gaia20enl"
  - "MASTER OT J020623.28-584206.4"
  - "SN 2024ox"
  - "ZTF24aaartcf"
  - "ATLAS24azx"
summary_rows:
  - label: AT 2026vfv
    value: "two peaks, days 2 and about 20"
    dim: "First light 19 July 2026, half a day before discovery; no known class"
  - label: SN 2026icy
    value: "a plateau of 2.5 to 4 days"
    dim: "Type Ic; first light 31 March to 1 April 2026; same plateau in ATLAS"
  - label: AT 2026ymf
    value: "fast and blue"
    dim: "First light 7 August 2026, 2.3 days before discovery; no known class"
  - label: SN 2019fmb
    value: "main rise steepens"
    dim: "Type IIn; most likely 24 to 28 August 2019; TESS and Gaia"
  - label: AT 2018jgq and AT 2020tgp
    value: "rising before the first report"
    dim: "By about 15.5 and by at least 13 days; no known class"
  - label: SN 2024ox
    value: "rising 9 days before discovery"
    dim: "Type Iax; TESS, and ATLAS six days before"
reproduce:
  command: "python3 findings/code/seven-supernovae-rising-in-tess/verify.py"
  files:
    - path: findings/code/seven-supernovae-rising-in-tess/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/seven-supernovae-rising-in-tess/members.csv
      label: "The seven supernovae: positions, names, classes, start, first report, redshift"
    - path: findings/code/seven-supernovae-rising-in-tess/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/seven-supernovae-rising-in-tess/results.json
      label: "Numbers that verify.py does not recompute, and where they come from"
    - path: findings/code/seven-supernovae-rising-in-tess/at2026vfv_tess.csv
      label: "AT 2026vfv in TESS, half-day steps, both sectors joined"
    - path: findings/code/seven-supernovae-rising-in-tess/at2026vfv_tess_sector106.csv
      label: "AT 2026vfv in TESS, 30-minute steps, three methods, with the scatter of 20 empty places"
    - path: findings/code/seven-supernovae-rising-in-tess/at2026vfv_atlas.csv
      label: "AT 2026vfv in ATLAS, nightly means, as measured (orange level not taken off)"
    - path: findings/code/seven-supernovae-rising-in-tess/sn2026icy_tess.csv
      label: "SN 2026icy in TESS, two-hour steps, four stretches with levels of their own"
    - path: findings/code/seven-supernovae-rising-in-tess/sn2026icy_atlas.csv
      label: "SN 2026icy in ATLAS, nightly means"
    - path: findings/code/seven-supernovae-rising-in-tess/at2026ymf_tess.csv
      label: "AT 2026ymf in TESS, half-day steps, both sectors joined"
    - path: findings/code/seven-supernovae-rising-in-tess/at2026ymf_tess_sector106.csv
      label: "AT 2026ymf in TESS, 30-minute steps, three methods"
    - path: findings/code/seven-supernovae-rising-in-tess/at2026ymf_atlas.csv
      label: "AT 2026ymf in ATLAS, nightly means"
    - path: findings/code/seven-supernovae-rising-in-tess/sn2019fmb_tess.csv
      label: "SN 2019fmb in TESS, half-day steps"
    - path: findings/code/seven-supernovae-rising-in-tess/sn2019fmb_gaia.csv
      label: "SN 2019fmb in Gaia DR4"
    - path: findings/code/seven-supernovae-rising-in-tess/sn2019fmb_ztf.csv
      label: "SN 2019fmb in public ZTF difference images"
    - path: findings/code/seven-supernovae-rising-in-tess/at2018jgq_tess.csv
      label: "AT 2018jgq in TESS, one-hour steps"
    - path: findings/code/seven-supernovae-rising-in-tess/at2018jgq_gaia.csv
      label: "AT 2018jgq in the Gaia alerts"
    - path: findings/code/seven-supernovae-rising-in-tess/at2020tgp_tess.csv
      label: "AT 2020tgp in TESS, one-hour steps, both sectors joined"
    - path: findings/code/seven-supernovae-rising-in-tess/at2020tgp_gaia.csv
      label: "AT 2020tgp in the Gaia alerts"
    - path: findings/code/seven-supernovae-rising-in-tess/sn2024ox_tess.csv
      label: "SN 2024ox in TESS, two-hour steps"
    - path: findings/code/seven-supernovae-rising-in-tess/sn2024ox_atlas.csv
      label: "SN 2024ox in ATLAS, nightly means, with nights from before"
    - path: findings/code/seven-supernovae-rising-in-tess/sectors106_107_tess_pixels.py
      label: "AT 2026vfv, AT 2026ymf: cuts the pixels out of the public TESS images"
    - path: findings/code/seven-supernovae-rising-in-tess/sectors106_107_tess_photometry.py
      label: "AT 2026vfv, AT 2026ymf: from the pixels to the TESS light curves"
    - path: findings/code/seven-supernovae-rising-in-tess/sectors106_107_tess_controls.py
      label: "AT 2026vfv: comparison with empty places; effect of the pointing"
    - path: findings/code/seven-supernovae-rising-in-tess/sectors106_107_first_light.py
      label: "AT 2026vfv, AT 2026ymf: date of first light with seven shapes"
    - path: findings/code/seven-supernovae-rising-in-tess/sectors106_107_atlas_images.py
      label: "AT 2026vfv, AT 2026ymf: fetches cutouts of the public ATLAS images"
    - path: findings/code/seven-supernovae-rising-in-tess/sectors106_107_atlas_photometry.py
      label: "AT 2026vfv, AT 2026ymf: from the ATLAS images to the brightness"
    - path: findings/code/seven-supernovae-rising-in-tess/sectors106_107_join_tess_atlas.py
      label: "AT 2026vfv, AT 2026ymf: joins the two TESS sectors; times of the peaks"
    - path: findings/code/seven-supernovae-rising-in-tess/sn2026icy_sn2024ox_tess_pixels.py
      label: "SN 2026icy, SN 2024ox: two-hour means of the TESS images"
    - path: findings/code/seven-supernovae-rising-in-tess/sn2026icy_sn2024ox_tess_photometry.py
      label: "SN 2026icy, SN 2024ox: TESS light curves and comparison places"
    - path: findings/code/seven-supernovae-rising-in-tess/sn2026icy_sn2024ox_tess_slopes.py
      label: "SN 2026icy, SN 2024ox: how fast the light changes, against 529 places"
    - path: findings/code/seven-supernovae-rising-in-tess/sn2026icy_sn2024ox_atlas_photometry.py
      label: "SN 2026icy, SN 2024ox: brightness in ATLAS difference images"
    - path: findings/code/seven-supernovae-rising-in-tess/sn2019fmb_tess_photometry.py
      label: "SN 2019fmb: from the TESS images to the light curve"
    - path: findings/code/seven-supernovae-rising-in-tess/sn2019fmb_start_of_rise.py
      label: "SN 2019fmb: when the rise steepens, eight shapes"
    - path: findings/code/seven-supernovae-rising-in-tess/sn2019fmb_ztf_photometry.py
      label: "SN 2019fmb: brightness in ZTF difference images"
    - path: findings/code/seven-supernovae-rising-in-tess/at2018jgq_at2020tgp_tess_photometry.py
      label: "AT 2018jgq, AT 2020tgp: TESS light curves"
    - path: findings/code/seven-supernovae-rising-in-tess/at2018jgq_first_light.py
      label: "AT 2018jgq: start of the rise"
    - path: findings/code/seven-supernovae-rising-in-tess/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/seven-supernovae-rising-in-tess/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "TESS full-frame images, sectors 5, 15, 29, 30, 73, 102, 106 and 107 (MAST); ATLAS images (NASA PDS Small Bodies Node, CATCH); Gaia DR4 epoch photometry; Gaia Photometric Science Alerts; ZTF difference images (IRSA); ATLAS-REFCAT2; Gaia DR3"
credit:
  observed_by: "NASA TESS; ATLAS; ESA Gaia; ZTF; discoveries by GOTO, ATLAS, Pan-STARRS, MASTER and ZTF"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images; Gaia magnitudes by ESA/Gaia"
  found_by: "Supernovae (TNS names): GOTO (AT 2026vfv), ATLAS (SN 2026icy, AT 2026ymf), Pan-STARRS (SN 2019fmb), MASTER (AT 2020tgp), ZTF (SN 2024ox); AT 2018jgq was reported as DNTTM-SN1 (ATel 12256). Their early rise in TESS: Josh Ludan, with AI agents (Claude)"
data:
  survey: "TESS; ATLAS; Gaia"
  release: "TESS sectors 5, 15, 29, 30, 73, 102, 106, 107; ATLAS images in the NASA Planetary Data System; Gaia DR4 and Gaia alerts"
  usage_rules: "Public data. Cite NASA/MIT/TESS and MAST, ATLAS and the NASA PDS Small Bodies Node, ATLAS-REFCAT2 (arXiv:1809.09157), ESA/Gaia/DPAC and the Gaia Photometric Science Alerts, ZTF and IRSA, and the Transient Name Server reports of the discoverers"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "Transient Name Server (stored lists)", "Latest Supernovae (Rochester)", "TESS transients pages at MIT", "NED", "arXiv", "web search", "Skydex"]
  result: "Known: all seven sources, three with a class. A search of NASA ADS on 25 December 2026 under their names and those of their hosts found only TNS reports, two papers on the precursor of SN 2019fmb (arXiv:2010.11196, arXiv:2403.10398) and the telegram that reported AT 2018jgq (ATel 12256; we saw only its title and first lines); neither paper uses TESS data of SN 2019fmb. arXiv:2411.07287 has SN 2019fmb in its sample without TESS data. The TESS transients pages at MIT hold automatic light curves of AT 2018jgq, AT 2020tgp and SN 2024ox. In the tables of arXiv:2010.06596, arXiv:1904.02171 and arXiv:2307.11815 we looked for AT 2026vfv, AT 2026ymf, SN 2019fmb, AT 2018jgq and AT 2020tgp, and in the last one for SN 2024ox: none is listed; SN 2026icy is younger than all three. POISE classified SN 2026icy and follows it. None of the seven is on Skydex by position. Not checked: WISeREP and other archives of spectra. Full log: findings/code/seven-supernovae-rising-in-tess/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Supernovae are usually found days after the explosion. The space telescope TESS, watching the same field for weeks, caught the early rise of these seven. The most striking, AT 2026vfv, brightened, faded and brightened again.

## Introduction

Vallely et al. (2021, arXiv:2010.06596) and Fausnaugh et al. (2021, arXiv:1904.02171; 2023, arXiv:2307.11815) studied early supernova light in TESS; our three older supernovae are not in their tables. Two peaks were seen before in SN 2017jgh with Kepler (Armstrong et al. 2021, arXiv:2108.06654) and SN 2021zby with TESS (Wang et al. 2023, arXiv:2211.03811), both Type IIb.

## Methods

We subtracted quiet images from public TESS images, fitted each rise with several shapes and measured empty places for comparison. Public ATLAS images were measured separately; Gaia magnitudes are Gaia's own.

## Results

| Supernova (RA, Dec) | Class | Start of the rise in TESS (UT) | Days before first report | Top in TESS (mag) | Second instrument | Redshift |
|---|---|---|---|---|---|---|
| AT 2026vfv = GOTO26gwx (29.28774, −35.31490) | none known | 19 July 2026, 7 h (−10, +4 h) | 0.5 (0.4 to 0.9) | 18.8, then 18.5 | ATLAS: o = 18.95 ± 0.10 (21 July), 19.48 ± 0.11 (25 and 26 July), 18.71 ± 0.06 (3 to 16 August) | photometric: 0.022 or 0.056 |
| SN 2026icy = ATLAS26drb (266.54091, −61.33100) | Ic (from 12 April, before the top) | between 31 March 2026, 17 h, and 1 April, 12 h | 0.9 to 1.7 | not measured | ATLAS: o = 18.4 (2 April), 16.7 (21 April) | 0.0164 |
| AT 2026ymf = ATLAS26jth (29.72199, −36.13724) | none known | 7 August 2026, 7 h (−14, +17 h) | 2.3 (1.6 to 2.9) | 18.0 | ATLAS: c = 17.86 ± 0.03 (9 August) | 0.0308 |
| SN 2019fmb = PS19ahl (186.68220, +56.07600) | IIn | steepening: most likely 24 to 28 August 2019, at the earliest 10 August | known since May | 17.0 or brighter | Gaia: G = 17.45 (7 September), 17.01 (18 September) | 0.0154 |
| AT 2018jgq = Gaia18dzi (109.26783, −68.62686) | none known | about 16 November 2018, 4 h (+8 h; earlier possible) | about 15.5 | 17.7 | Gaia: G = 17.79 (20 November) | photometric: 0.024 |
| AT 2020tgp = Gaia20enl (31.59717, −58.70185) | none known | 26 August 2020 or earlier | at least 13 | 16.0 ± 0.2 | Gaia: G = 16.66 (28 September), fading | photometric: 0.013 |
| SN 2024ox = ZTF24aaartcf (255.55378, +56.19669) | Iax | 22 to 26 December 2023, depending on the shape | 11 to 15 | after the sector | ATLAS: o = 18.96 ± 0.14 (31 December) | 0.030 |

**AT 2026vfv.** First light is followed by a first peak (day 2), a minimum (day 6.5) and a second peak (about day 20, 17 to 23). ATLAS by itself shows both peaks: the drop to the minimum has 3.4 sigma, the second rise 6.8 sigma. The minimum rests on two nights, 2 sigma apart. The two peaks resemble those of Type IIb supernovae, but the class is open.

**SN 2026icy** brightened for a day, stood still for 2.5 to 4 days at about a fifth of its brightness of 21 April, then climbed on. TESS jumped in pointing as the standstill began, but ATLAS alone shows it (2 to 6 April). The cause is open: cooling envelope, surrounding gas, companion or shallow nickel. The Type Ic iPTF15dtg also had an early peak (Taddia et al. 2016, arXiv:1605.02491).

**AT 2026ymf** reached an absolute cyan magnitude of −17.8 (host dust not counted), was still blue on day 14 (c − o = −0.04 ± 0.10) and faded in orange by 1.1 mag in 9 days and more than 2.7 mag in 24: too fast for a Type Ia.

**SN 2019fmb** shone faintly for months before (Strotjohann et al. 2021, arXiv:2010.11196; Reguitti et al. 2024, arXiv:2403.10398). We date the steepening of its main rise, not the explosion.

**AT 2018jgq** rose in five days, then stayed level for eleven; its start rests on 0.6 quiet days, in a crowded field.

**AT 2020tgp** kept rising for at least 25 days; Gaia's rough spectra resemble Types Ib, Ic and IIb, a likeness only.

**SN 2024ox** was rising in TESS nine days before its discovery; its rise of about three weeks fits its class (Magee et al. 2025, arXiv:2506.02118).

## Discussion

**Limits.** We know of no spectra for the four without a class (WISeREP not checked). After gaps and pointing jumps, TESS levels of the 2026 supernovae come from ATLAS; AT 2020tgp's is uncertain by a sixth of its top. Stray light hides 24 to 27 August 2019 (SN 2019fmb), a gap the likely start of SN 2024ox.

**Known before.** MIT's TESS transients pages hold automatic light curves of AT 2018jgq, AT 2020tgp and SN 2024ox. A search of NASA ADS on 25 December 2026 under the names of all seven and their hosts found only TNS reports, the two papers on SN 2019fmb above and ATel 12256 on AT 2018jgq.

**What would settle it:** a spectrum of AT 2026vfv taken by others between July and September 2026, and a redshift of its host AM 0154-353.
