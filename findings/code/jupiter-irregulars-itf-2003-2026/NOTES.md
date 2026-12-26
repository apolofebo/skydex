# Three possible moons of Jupiter

The local labels identify proposed linkages. None implies an official designation or priority. The study was assembled on 23–24 December 2026. MPC acknowledged the original ITF linkages on 24 December. The 33 archival positions are separate research measurements.

## Start with the observations

[Browse the images and fits](https://sso.fullnode.pro/n-sats/). Each page provides a report, individual exposures, a comparison where available and a Jupiter-centred PyRoOrb session. The orbit on the page is the Jupiter Fitter solution. The interactive view fits the measurements again in PyRoOrb.

| Study | ITF | Single images | Moving stacks | Positions | Seasons | Arc | Joint RMS | Largest omitted-season RMS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [J-FE07F9](https://sso.fullnode.pro/n-sats/j-fe07f9/) | 13 | 14 | 6 | 33 | 7 | 22.95 yr | 0.229″ | 0.339″ |
| [JW-174BF7](https://sso.fullnode.pro/n-sats/jw-174bf7/) | 16 | 3 | 1 | 20 | 5 | 21.84 yr | 0.293″ | 0.442″ |
| [J-A4CE1C](https://sso.fullnode.pro/n-sats/j-a4ce1c/) | 13 | 7 | 2 | 22 | 6 | 21.77 yr | 0.263″ | 0.631″ |

The ITF input consists of 20 tracklets with 42 distinct observation IDs. A submission label can recur on several nights. Use tracks.csv to reconstruct each set. Preserve case and leading zeroes. Some images contain several proposed objects at separate positions. There are 65 candidate–exposure combinations and 57 distinct exposures. Count a group of images aligned on the predicted motion once. Its constituent frames describe the measurement and do not add observations to the fit.

## What to compare

1. For each candidate, open its text file in PyRoOrb with Jupiter selected and a gravity-only model. The original ITF rows retain their MPC80 labels. The other labels are local. The three text files are for numerical tests. They mix single positions and stack estimates. They are unsuitable for direct submission as new single exposures.
2. Check membership before comparing residuals. With the full input, automatic starts in PyRoOrb 0.9.5 retained 33, 20 and 22 positions respectively. Unweighted radial RMS values were 0.230″, 0.300″ and 0.261″. The live PyRoOrb 0.9.4 links start from an ITF fit and use the higher precision fit coordinates and weights, so the last digits can differ.
3. For an ITF-only test use the original MPC80 rows marked ITF in observations.csv. The J-FE07F9 automatic start kept just five of thirteen. The supplied ITF-only solution initialized from the early ITF branch recovers all thirteen at 0.306″ RMS. The other two ITF-only fits gave 0.312″ and 0.300″. Starting points select a branch. A different branch may still fit part of an arc.
4. For the reported fits, take the square root of the mean of the sums of the squared east and north residuals per position. East includes the declination factor. The observed positions and the coordinates used after catalogue correction have separate columns. Preserve the original times and station codes. Never apply the EFCC18 correction a second time.
5. To test each season, remove all measurements between the two dates inclusive and fit the remaining positions on the selected branch. Compare sky positions at the withheld times and observatories. In the singles test remove all stacked rows first. A blank value indicates a season with no singles. The single remaining DECam measurement in the 2018 season of J-A4CE1C is a one-point test.

## Dynamics and uncertainty

Jupiter Fitter 2 uses solar and planetary forces, the offset between Jupiter and its system barycentre, Jupiter's J₂ and J₄, and separate contributions from Io, Europa, Ganymede, Callisto, Himalia and Amalthea. The comparison column labelled point uses a single Jupiter-system mass. A separate PyRoOrb solution uses ASSIST and DE440. Resolving Jupiter's system helped all five omitted-season predictions for JW-174BF7. Its worst season error went from 0.624″ to 0.442″. For J-A4CE1C the worst PyRoOrb season error was smaller than the Jupiter Fitter value. The gain depends on the observations and model.

The joint states in orbits.json are heliocentric equatorial Cartesian coordinates and velocities in au and au/day at the stated TDB Julian date. Elements are osculating relative to the Jupiter system barycentre in the J2000 ecliptic. The covariances describe local curvature on the selected solution under the adopted weights. They omit branch ambiguity, search selection, unmodelled systematics and errors common to a field. The seasons and positions helped select these solutions. The checks measure consistency after that selection. They cannot give a discovery probability.

## Telescope evidence

The independent archive images were located using evolving orbit predictions. The fitted centre could move relative to the predicted direction. Some measurements use a search for a local maximum in images aligned at an assumed rate. The archive is a selected sample, and a motion stack depends on that rate. The offsets in frames.csv refer to the search direction for each frame. For a stack they represent a common position offset. Do not interpret them as individual centroids.

For the illustrated JW-174BF7 sequence, the orbit with 16 ITF positions and a March 2017 DECam group predicted motion in three CFHT images on 27 February 2003. A check at all three predicted positions in every frame gives a three-by-three response matrix in motion.csv. The response at the correct time is 5.23, 2.86 and 3.72 in local noise units. The largest positive off-time value is 0.84. None of 511 displaced controls reached the smallest on-minus-off contrast of the three exposures. Motion reversal gave a combined response of −0.84 versus +5.34 in the predicted direction. These are local controls after selection, with shared exposures.

The three images show the point-source filter response on one fixed 18″ field with north up and east left. All use the same arcsinh display law after robust local normalization. Markers are the measured centres. The linked study pages provide less processed cutouts, the original search directions and comparison images. The plotted residuals use the final joint fits.

All 33 added positions have approximate photometry. Nine ITF positions lack a reported magnitude. Pr denotes a Pan-STARRS1 r equivalent. VR uses a same-detector scale tied to NSC DR2. The one-character MPC80 field leaves VR blank. See the CSV for instrumental filters, scale, uncertainty estimate and flags. Field scatter and noise do not cover all colour, background or blending effects. The nine stack estimates are excluded from the live fit's absolute magnitude calculation.

## Ways the associations could fail

- J-FE07F9 ends with a singleton on 21 January 2026. The remaining ITF positions predict it to 0.208″ on this branch. Four archive measurements already represented in the ITF were excluded. The 11 May 2018 group is sensitive to background subtraction.
- JW-174BF7 has a night-to-night east residual change at station 304 in September 2010. The means move from −0.393″ to +0.375″. Two known moons measured at matching times show different changes. No shared correction was imposed. A background star affects the March 2017 group. The 2024 tracklets 00000IvQ9J and 00000IvQ9K can each be added separately to 15 official positions of S/2010 J 5 with RMS 0.296″ and 0.363″. Each such fit misses the other pair by over 82″. Including both pairs yields 19.045″ RMS on the tested branch. Other branches remain possible.
- J-A4CE1C has two ITF nights at each of three apparitions. The ITF-only orbit is weak under removal of a season, and there are alternative associations for parts of the arc. The two-exposure February 2003 stack is sensitive to background subtraction. All six seasons remain represented by 20 positions after both stacks are removed.

## Scope of the identity checks

On 24 December I checked the ITF observation IDs and the current ownership in the MPC replica, then compared the 75 positions with 115 JPL, 107 MPC and 36 local nominal orbit models. These models overlap in object identity. The closest nominal separation was 188.4″. The table nearest.csv gives the nearest family member per epoch. A poor nominal prediction cannot exclude a known satellite.

For comparisons.csv I propagated each proposed orbit to the times and stations of other published or previously studied positions. The comparison sets include 1,845 rows from the [Jovian Moon Hunt](https://github.com/thunkii/jovian-moon-hunt) material by Sam Deen and collaborators, 85 from [James Mifflin](https://skydex.org/jupiter-itf-2011-2026), 16 from [Aditya Singh's JMRD258 study](https://skydex.org/jmrd258) and 114 from earlier MoonSearch Jupiter studies including the follow-up to Mifflin's case K. Rows can recur between sources. The table reports the nearest projected direction in each set. It does not test every combination of short arcs. An unpublished overlap remains possible.

The automated field check flagged the single ZTF alert ZTF20achvtwf from 2020. At its reported sky position it is 10.52″, 14.41″ and 19.81″ from the three CFHT measurements of 2003. It provides no extra position for this arc. SIMBAD, several Gaia services and the automated SkyBoT query were unavailable during preflight. A smaller SkyBoT query returned an empty response, which I treat as inconclusive. The local Gaia DR3 plate references, Pan-STARRS1 field data and time-dependent satellite comparisons are separate checks. The field catalogues have magnitude limits, so a fainter blend remains possible.

## Acknowledgements

Original ITF observers and the Minor Planet Center retain credit for the starting measurements. CFHT imaging used MegaPrime/MegaCam, a joint CFHT and CEA/DAPNIA project, accessed through CADC. We acknowledge the Indigenous Hawaiian community and the privilege of working with observations from Maunakea. The displayed images are from programme 03AC17, PI B. Gladman. DECam images were obtained on the Víctor M. Blanco 4 m telescope at CTIO, NSF NOIRLab. Construction of DECam for the Dark Energy Survey was supported by the US Department of Energy. Archive references and programme IDs appear in frames.csv. Other reference data include Gaia, Pan-STARRS1 and NOIRLab Source Catalog DR2. Anton Sibilev conducted the linkage and recovery study with OpenAI Codex.
