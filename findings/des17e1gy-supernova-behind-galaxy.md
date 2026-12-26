---
id: des17e1gy-supernova-behind-galaxy
name: "DES17E1gy: a supernova about 8 times too bright, seen past the edge of a galaxy"
batch_count: null
short_description: "A 2017 supernova about 8 times too bright for its distance, probably magnified by the galaxy in front of it"
claim: "Candidate: the Dark Energy Survey transient DES17E1gy (September 2017, never typed) matches a normal type Ia supernova at redshift 1.139, about 8 times (likely range 6 to 10) brighter than such a supernova should be, 1.45 arcsec from the centre of a galaxy at redshift 0.45 that acts as a gravitational lens."
claim_type: new candidate
kind: gravitationally lensed supernova
uat:
  - Type Ia supernovae
  - Strong gravitational lensing
  - Gravitational microlensing
moving: false
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: "2026-12-25"
viewer: figure
images:
  cutout: findings/assets/des17e1gy-supernova-behind-galaxy/cutout.webp
  cutout_label: "Real Dark Energy Camera images, December 2016 to January 2018, z, i, r as red, green, blue (N up, E left). Each date is an average of exposures; the picture between two dates is a blend."
  crosshair: false
  fov_arcsec: 12
  figure: findings/assets/des17e1gy-supernova-behind-galaxy/figure.webp
  figure_caption: "Top: measured brightness against a type Ia at redshift 1.139, made 8 times brighter (blue) and at its normal brightness (orange). Bottom left: the extra line in the public spectrum of the front galaxy. Bottom right: the galaxy behind, in 140 images from before the supernova."
coords:
  ra_deg: 8.24176
  dec_deg: -42.31214
  epoch_mjd: null
identifiers:
  - "DES17E1gy"
  - "DES SNID 1773257"
summary_rows:
  - label: "peak"
    value: "10 September 2017"
    dim: "z 21.8, i 22.2, r 23.1; nothing seen in g"
  - label: "redshift behind"
    value: "1.139"
    dim: "from one emission line, read as [O II]; the light curve alone gives 1.14 (0.95 to 1.30, 95%) if it is a type Ia"
  - label: "redshift of the front galaxy"
    value: "0.4496"
    dim: "old stars, 185 ± 40 km/s"
  - label: "too bright by"
    value: "2.2 ± 0.2 mag"
    dim: "about 8 times, likely range 6 to 10"
  - label: "front galaxy as a smooth lens"
    value: "1.3 to 1.9 times"
    dim: "possible range 1.1 to 2.7"
  - label: "second image"
    value: "none seen"
    dim: "below about 7 to 13% of the main image (3 sigma)"
viewer_data: {}
reproduce:
  command: "python3 findings/code/des17e1gy-supernova-behind-galaxy/fit_lightcurve.py"
  files:
    - path: findings/code/des17e1gy-supernova-behind-galaxy/fit_lightcurve.py
      label: "Light-curve fit at any redshift, and the infrared prediction"
    - path: findings/code/des17e1gy-supernova-behind-galaxy/fit_line.py
      label: "Fit of the extra emission line"
    - path: findings/code/des17e1gy-supernova-behind-galaxy/lens_numbers.py
      label: "Magnification by a simple smooth lens"
    - path: findings/code/des17e1gy-supernova-behind-galaxy/lightcurve.csv
      label: "DES g, r, i, z and VISTA J fluxes (microjansky)"
    - path: findings/code/des17e1gy-supernova-behind-galaxy/spectrum_line_region.csv
      label: "Stack of the 13 OzDES exposures around the line"
    - path: findings/code/des17e1gy-supernova-behind-galaxy/vista_J_filter.csv
      label: "VISTA J filter curve"
    - path: findings/code/des17e1gy-supernova-behind-galaxy/frames_used.csv
      label: "Dark Energy Camera exposures in the film"
  repo: null
  data_inputs: "DES-SN5YR light curves (Zenodo 14332953); OzDES DR2 spectra (Data Central); VISTA VEILS images (ESO archive); Dark Energy Camera images (Legacy Surveys)"
credit:
  observed_by: "Dark Energy Survey (Dark Energy Camera, Blanco telescope); OzDES (Anglo-Australian Telescope); VEILS (VISTA)"
  measured_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"
  found_by: "Transient found by the Dark Energy Survey in 2017. Lens candidate found by Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"
data:
  survey: "Dark Energy Survey supernova programme; OzDES; VEILS"
  release: "DES-SN5YR; OzDES DR2; public ESO and Legacy Surveys images"
  usage_rules: "All data are public."
known_check:
  date: "2026-12-25"
  sources:
    - "arXiv full text of about 45 papers on DES transients and lensed supernovae, searched by name, number and position, including the 50 final systems of DeepZipper II (arXiv:2204.05924)"
    - "Published lists of DES superluminous, fast and core-collapse supernovae"
    - "Published lens lists, lenscat and VizieR catalogues at this position"
    - "Astronomer's Telegrams with DES classifications of 2017 and 2018 (eight checked)"
    - "OpenAlex, INSPIRE, Zenodo, arXiv listings and web search"
  result: "Named only in the two bulk DES light-curve releases, without a type and with the front galaxy's redshift. No lens or lensed supernova reported here. SIMBAD, MAST, SLED and the TNS pages could not be opened that day."
reported_to: "not yet"
---

## Plain-language summary
In September 2017 a camera in Chile recorded a supernova that looked as if it sat in a galaxy whose light travels 4.7 billion years to us. Its colours and timing instead match an ordinary type Ia supernova far behind that galaxy (8.2 billion years), except that it is about 8 times too bright, and the likely reason is that the galaxy in front, with the stars in it, bent and focused its light toward us.

## Introduction
Only about six supernovae lensed by a single galaxy have a spectrum of their own, and most were noticed because they showed several images. Type Ia supernovae have a known brightness, so a lensed one can also be found because it is too bright, even with one image. We searched 24,179 archived light curves from five surveys that way, and this is the strongest untyped case.

## Methods
We fitted each light curve at free redshift with normal type Ia and core-collapse models and kept those that only fit as a brightened type Ia; the same search also ranks PS1-10afx, the known lensed supernova of 2010, first in its survey. For DES17E1gy we then measured 143 public camera frames again, 13 public OzDES spectra of the front galaxy and VISTA infrared images. As a control, 20,000 stacks of other fibres from the same spectra gave a peak this strong once at any wavelength, and never near this one.

## Results
A type Ia at redshift 1.139 fits r, i, z and J (chi2 84 for 82 points), and predicts the infrared J flux from the visible light alone (measured over predicted 0.97 ± 0.08). The spectrum of the front galaxy holds a line at 7975 Å that does not belong to that galaxy; it is as wide as the [O II] pair at redshift 1.139, and a fainter galaxy whose colours give a similar redshift (0.93 to 1.14) lies under the supernova.

| Quantity | Value |
|---|---|
| Brighter than a normal type Ia | 2.2 ± 0.2 mag, about 8 times (6 to 10) |
| Expected from the front galaxy as a smooth lens | 1.3 to 1.9 times (possible 1.1 to 2.7) |
| Left to explain | about 3 to 6 times |
| Second image | none above 7 to 13% of the first |

Our leading explanation for the rest is microlensing: a star of the front galaxy lying almost exactly in line. Our simulations give the total needed in roughly 1 in 100 supernovae at such a place, and about 0.1 to 0.2 such events in the whole survey.

## Discussion
This is a candidate, not a confirmed lens. There is no spectrum of the supernova itself, the redshift rests on one line whose strength changes from night to night (probably because the galaxy sits at the edge of the fibre), and the microlensing is inferred, not seen. An unusually flat lens, an unseen small galaxy group, a new kind of luminous supernova, or a very bright, dusty type Ib/c at redshift 0.45 are less likely but not excluded; two other untyped DES events also look like type Ia supernovae about 4 times too bright, and ordinary dusty ones could explain those. The deciding check is a deep spectrum of the galaxy behind: a second line at redshift 1.139 would fix the distance, and a sharp space image would show how strong the lens is.
