---
id: gaia23clq-star-behind-crab-nebula-dust
name: "A dusty filament of the Crab Nebula is probably passing in front of a star (Gaia23clq)"
short_description: "Gaia and ZTF independently detected deep fades of a star at the tip of a dusty filament of the Crab Nebula"
claim: "Gaia and ZTF independently detected the same fade of a star 56 arcseconds from the Crab pulsar in September 2023 (1.35 mag in G, 1.15 in r), and Hubble alone shows an earlier one of 0.42 mag in March 2012. The likely cause is dust in a filament of the Crab Nebula that has moved onto the star; if the star lies behind the nebula, which is probable but not proven, the filament's brightest part should cross it in about 2030 to 2038."
claim_type: characterization
kind: Star dimmed by dust of a supernova remnant
uat:
  - Supernova remnants
  - Interstellar dust extinction
  - Stellar occultation
  - Variable stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/gaia23clq-star-behind-crab-nebula-dust/figure.webp"
  figure_caption: "Top: the filament in the light of neutral oxygen in 1999 and 2024 (Hubble) and at 21 micrometres (Webb); the circle marks the star. Middle: the star from 2010 to 2026. Below left: the drop of September 2023; the bar spans the range of the green value. Below right: brightness of the gas that passes the star, read from old images and the measured motion; grey: when the star was dimmed."
coords:
  ra_deg: 83.61764
  dec_deg: 22.00854
  epoch_mjd: null
identifiers:
  - "Gaia23clq"
  - "AT 2023tfp"
  - "ZTF22abmstyc"
  - "Gaia DR4 3403818138212572032"
  - "Gaia DR3 3403818138212572032"
  - "2MASS J05342822+2200307"
summary_rows:
  - label: September 2023
    value: "1.35 mag in G, 1.15 in r"
    dim: "Gaia and ZTF, one day apart; about 2 to 2.5 in g"
  - label: March 2012
    value: "0.42 ± 0.02 mag"
    dim: "Hubble alone, 550 nm"
  - label: Gas at the star
    value: "0.071 arcsec per year"
    dim: "670 km/s across the sky at 2 kpc; receding at about 570 km/s"
  - label: Forecast
    value: "about 2030 to 2038"
    dim: "The brightest gas of the filament crosses the star, peak near 2033 to 2036"
  - label: Star
    value: "G 16.86"
    dim: "Type unknown: no spectrum known to us. Behind the nebula at 1.5 standard errors"
reproduce:
  command: "python3 findings/code/gaia23clq-star-behind-crab-nebula-dust/verify.py"
  files:
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/results.json
      label: "Measured values that verify.py takes as given"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/ztf.csv
      label: "ZTF light curves of the star and a neighbour star"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/gaia_alerts.csv
      label: "Gaia light curve from the alert page"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/hubble_f550m.csv
      label: "Hubble brightness of the star and a neighbour, 2010 to 2016"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/hubble_2024.csv
      label: "Hubble, February 2024 against 2015, seven stars"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/hubble_1994_2008.csv
      label: "Hubble brightness of the star, 1994 to 2008, and three narrow bands in 2024"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/soar.csv
      label: "SOAR images of 2010 to 2013"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/jwst_stars.csv
      label: "JWST brightness of the star and its neighbours, 1.6 to 11.3 micrometres"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/sitelle_spectrum.csv
      label: "CFHT SITELLE spectrum at the star and around it"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/gas_path.csv
      label: "Brightness of the gas along the way to the star, 2008 to 2042"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/map_oi_1999.csv
      label: "Oxygen gas around the star, Hubble 1999"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/map_oi_2024.csv
      label: "Oxygen gas around the star, Hubble 2024"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/map_jwst_21um_2023.csv
      label: "JWST image at 21 micrometres, 2023"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/gaia_dr4_stars_near_crab.csv
      label: "Gaia DR4 stars brighter than G 17.5 within 2.5 arcminutes"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/gaia_fading_alerts.csv
      label: "Fading alerts of Gaia for stars brighter than G 17.5"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/image_measurements.py
      label: "From the Hubble and JWST images to maps, brightness and gas path"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/early_hubble.py
      label: "From the Hubble exposures of 1994 to 2008 to the table"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/hubble_1999.py
      label: "The Hubble image of 24 October 1999 with full pixels in the star"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/sitelle_reader.py
      label: "Reads the few needed pixels of the public SITELLE cube and fits the velocity"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/soar_photometry.py
      label: "From the SOAR images to the table"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/gaia23clq-star-behind-crab-nebula-dust/searches.json
      label: "Log of the catalogue, archive and literature searches"
  data_inputs: "Gaia Science Alerts; Gaia DR4; ZTF light curves (IRSA); Hubble programmes 5206, 5354, 6129, 7407, 8222, 11234, 12434, 12748, 12912, 13109, 13196, 13510, 13772, 14329 and 17500 and JWST programme 1714 (MAST); CFHT SITELLE cube 2826976 (CADC); SOAR images (NOIRLab Astro Data Archive)"
credit:
  observed_by: "ESA Gaia; ZTF; NASA/ESA Hubble; NASA/ESA/CSA JWST; CFHT; SOAR"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images and light curves"
  found_by: "The fade of September 2023: Gaia Science Alerts (Gaia23clq, AT 2023tfp). The fade of 2012, the filament at the star and the forecast: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; ZTF; Hubble; JWST"
  release: "Gaia Science Alerts, Gaia DR4, ZTF public light curves, MAST archive in December 2026"
  usage_rules: "Public data. Cite ESA Gaia, DPAC and the Photometric Science Alerts Team, ZTF and IRSA, the Hubble and JWST programmes through MAST, CFHT and CADC, SOAR and NOIRLab"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "arXiv", "SIMBAD (Harvard mirror)", "VizieR", "VSX (VizieR copy)", "Gaia Science Alerts", "Skydex"]
  result: "Known: the Gaia alert of September 2023 (dimming and reddening of a source in the Crab), the same object as AT 2023tfp and ZTF22abmstyc, and a VSX entry with the guess NL/VY: (cataclysmic). NASA ADS has only the discovery report of the alert. SIMBAD lists a plain star. The fade of 2012, the filament at the star and the forecast were found nowhere. No spectrum of the star in the archives of MAST, ESO, Keck, Gemini, CADC and LAMOST. Full log: findings/code/gaia23clq-star-behind-crab-nebula-dust/searches.json."
reported_to: "not yet"
---

## Plain-language summary

A star seen close to the heart of the Crab Nebula has faded and recovered at least twice. A dusty filament thrown out by the supernova of 1054 is now drifting over its position, and is probably the cause.

## Introduction

Dust in the Crab is known from its glow (arXiv:2406.00172) and as dark globules, 400 to 2,000 au in radius (arXiv:1610.08449), seen mainly on the near side (arXiv:2512.11103). A star behind the nebula tests much finer dust. Gaia announced the fade of September 2023 as "dimming and reddening of a Gaia source in the Crab nebula" (Gaia23clq, AT 2023tfp). VSX suspects a cataclysmic variable.

## Methods

We measured the star in public Gaia, ZTF, Hubble, JWST and SOAR data against neighbour stars, and the gas in Hubble images and a CFHT SITELLE spectral cube.

## Results

| Date | Telescope | Fainter than usual (mag) |
|---|---|---|
| 12 March 2012 | Hubble, 550 nm | 0.42 ± 0.02 |
| 14 September 2023 | ZTF | 1.15 in r, about 2 to 2.5 in g |
| 15 September 2023 | Gaia | 1.35 in G; 1.15 under two hours later |
| 23 February 2024 | Hubble, 547 nm | 0.28 ± 0.02 |
| 28 July 2024 | ZTF | 1.3 to 1.5 in r |

**Fades.** From July 2023 to April 2024 the star was mostly 0.2 (r) to 0.4 mag (g) too faint, with drops of days on top. Hubble alone saw the fade of 2012, on four dates from January to April. SOAR images are normal on 28 December 2011, unclear on 5 February 2012 (0.09 ± 0.05).

**Before 2012.** On 18 Hubble dates from 1994 to 2001 the star was normal within 0.2 mag, as on 29 January 2008.

**The filament.** In 2024 its tip lay on the star; in 1999 the same gas was 1.7″ away. It moves 0.071″ per year (670 km/s at 2 kpc) away from the centre of the explosion and recedes at about 570 km/s, which puts it half a parsec behind that centre. At 21 μm, where warm dust and sulphur shine, JWST sees the filament reach the star.

**No warm dust of its own.** Its light at 11.3 against 4.8 μm (JWST) is 1.3 ± 0.3 times that of 15 neighbours.

**Small clumps.** The drop of September 2023 took about five days. A clump moving with the gas would be about 2 au wide; radio echoes of the pulsar show gas structures of 0.1 to 5 au (arXiv:2310.07007).

## Discussion

**Rivals.** Colour and brightness fit an ordinary F star, steady to 0.02 mag from 2015 to 2022, not a cataclysmic variable or dusty giant. An orbiting body that caused both fades should have dimmed it in 1999 to 2001; Hubble saw it normal on ten dates.

**Chance.** By January 2025 Gaia had published 308 fading alerts for the 218 million stars brighter than G 17.5. For the 41 such stars within 2.5′ of the Crab's centre, one unrelated fade has a chance of 1 in 17,000. This is no proof: it was estimated after the event and a look through 1,110 fading alerts.

**Limits.** The parallaxes (star 0.388 ± 0.054 mas, pulsar 0.498 ± 0.051) put the star behind the nebula at only 1.5 standard errors. In 2012 the filament's tip was still 0.8″ away: that fade needs a fainter wisp ahead of it. One star in ten there has gas as bright on it by chance. Green fades about twice as much as red, against 1.4 times for ordinary dust.

**What would settle it:** sodium absorption at +570 km/s in the star's spectrum, or new fades when the filament's brightest gas crosses it in about 2030 to 2038, peak near 2033 to 2036.
