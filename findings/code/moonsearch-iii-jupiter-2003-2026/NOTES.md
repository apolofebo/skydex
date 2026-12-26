# MoonSearch III · 26 December 2026

## Reading the release

The [six candidate pages](https://sso.fullnode.pro/n-sats/#moonsearch-iii) show the images, comparison fields, residuals and links to interactive PyRoOrb fits. The [methods and acknowledgements](https://sso.fullnode.pro/n-sats/methods/#dec26) describe the measurements. The local labels carry no official designation or discovery priority.

Use catalog.csv as the index. Its 147 positions include 70 from the MPC Isolated Tracklet File and 77 measured in archival images. There are 68 candidate and UTC date combinations across 38 dates. Fifteen measurements combine exposures at the expected motion. Each stack contributes one position. Two single exposures replace ITF measurements. The release includes 135 magnitudes. Missing values are unknown, including the blended 8 February 2003 stack for J-C1C88A. Treat archive magnitudes as approximate, often tied to Pan-STARRS1 r even for other instrumental filters. Colour, faint-source selection and blending can dominate the quoted random errors.

- Each ADES 2022 PSV contains the measured directions and available errors for one object. Join it to observations.csv by candidate and UTC. The original ITF labels appear in trkSub. The ITF record identifiers and observing stations distinguish individual measurements. The archive labels identify local measurements.
- In exposures.csv join candidate and measurement to candidate and id. Read frame as text. Each row names one constituent image. The same telescope visit can record more than one candidate. Use the listed frame IDs to retrieve the observations from [CADC](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/), [NOIRLab](https://astroarchive.noirlab.edu/) or [SMOKA](https://smoka.nao.ac.jp/).
- In observations.csv use fit_RA_deg and fit_Dec_deg for numerical residuals. Eight USNO-A2 positions of JW-56EA46 include the EFCC18 catalogue correction in these columns. The ADES files retain the measured directions. East means ΔRA cos(Dec). North means ΔDec. Residuals are observed minus calculated in arcseconds.
- Use effective_sigma_E_as, effective_sigma_N_as and fit_corr for the joint solution. Effective errors already include a 0.20″ floor per axis and a factor of √(N/3) for groups larger than three with successive gaps up to 12 hours. A centroid error describes the measurement, while an adopted error also allows for unmodelled effects. The web comparison uses diagonal uncertainties.
- In orbits.json the states are heliocentric ICRS at the indicated JD TDB, in au and au/day. Covariance matrices follow x, y, z, vx, vy, vz. The osculating elements refer to the Jupiter system barycentre in the J2000 ecliptic. Jupiter Fitter uses DE440, Jupiter J2 and J4, Io, Europa, Ganymede, Callisto, Himalia and Amalthea. An independent fit can differ with model, initial state and weighting.
- Compute radial RMS as the square root of the unweighted mean of east squared plus north squared. In seasons.csv a gap exceeding 140 days starts a new season. Each test refits the retained data and predicts the omitted positions on the selected branch. The ITF-only refits in the table are retrospective. The original searches sometimes used additional observations. Formal uncertainties condition on the selected orbit and model. Neither test measures the global rate of chance associations.

## Two additions on 26 December 2026

The [first release](https://github.com/macrogrants/skydex/tree/dc1167ddd431f2e94473910ba5280b05d4ddadf5/findings/code/moonsearch-iii-jupiter-2003-2026) contained four orbits and 88 positions. The additional 59 positions extend the same study. They contribute 21 ITF measurements and 38 archival positions on 102 exposures. The earlier orbit solutions, measurements and gallery are unchanged. The two new fits use the original ITF directions and a 0.35″ input uncertainty per axis where no errors were reported. The archive r magnitudes are approximate Pan-STARRS r estimates. The exposure table gives the physical filters.

### JD-30932A4A89-B

A trial nine-position linkage missed two DECam detections in August 2021 by 7.22″ and 6.09″. The eight ITF positions of branch B, j1c0091 and j1c004a, predicted them within 0.51″ and 0.77″. Only the stronger detection entered the fit. The eight-point orbit alone extrapolates poorly. The March 2017 source was displaced by about 65″ along the long axis of the search region. Positions from 24 and 26 March guided the checks on 23 and 25 March.

We retained 29 individual archival measurements with local signal to noise of at least three. After the first joint fit we excluded CFHT exposure 1215139p because two other images showed a positive residual at the same sky position. Including the suspect frame gives 0.260″ RMS over 38 measurements. Requiring signal to noise of at least four leaves 30 measurements including the ITF and gives 0.240″ RMS. In archive-predictions.csv the fit to the 29 image positions predicts all eight ITF measurements with a maximum error of 0.446″. The gallery crosses use a different diagnostic, omitting the whole season shown.

### J-F303DF

[Aditya Singh’s control list](https://github.com/adonis-singh/jovian-candidate/blob/2c2b949a491a0e079781d909b279dd99570ab9bb/orbit/controls.json#L14) already paired j4c013a and j2139c2. The additional 2011 ITF track as02c2b contributes five positions. Four lack reported magnitudes. Each of nine moving stacks contributes one measurement at a weighted epoch. See exposure-weights.csv for the 73 constituent exposures.

In early-predictions.csv the 19-position solution predicts three CFHT positions before they entered the fit. Three of the fourteen images from 8 July 2010 had already been inspected. We checked the remaining eleven separately before measuring the complete stack. On 12 July the two split peaks agree to 0.19″, although the signal is weak in one half. The 26 February 2003 stack has only three exposures. The result for 10 July 2010 depended on the reference sky, so we excluded that night and other weak 2003 trials. Motion alignment, reuse of the selected branch and inspection of multiple search regions limit independence. We have no calibrated survey-wide false-positive rate.

## JW-56EA46 and the gallery

The forecast in forecast.csv used 16 ITF positions and 13 previously measured archival positions, including other dates in 2017. The seven Subaru positions entered only after prediction. Two Suprime-Cam measurements on 11 March 2005 extend the sampling between the CFHT seasons. One requires separation from a stationary source. A third image supplied no fitted position.

Five Hyper Suprime-Cam exposures on 24 February 2017 span 114.78 minutes. The observed displacement was −18.685″ east and +9.808″ north. The forecast was −18.728″ and +9.803″. The vector difference was 0.044″ and the five prediction residuals give 0.137″ radial RMS. Two exposure times agree with station 568 observations 355157110 and 355157111 to within 0.5 seconds. I replaced those rows to avoid counting the exposures twice.

The gallery shows the same 25.6″ field centred at RA 199.9269703°, Dec −6.8576479° in all five exposures. Each is a 290 s HSC-r2 observation from programme o17231. The images show the response to a stellar profile trailed at the expected motion on a common local noise scale. Blank strips mark unavailable pixels. The fourth exposure is near a detector edge. The crosshairs mark freely measured centres. The coordinates on SkyDex refer to the first image. The filtered values alone do not give a detection probability.

### External comparison

[Jovian Moon Hunt](https://github.com/thunkii/jovian-moon-hunt/blob/b4fade6e5bb8a3e226aeae74723f3823259581b3/SOURCES.md#L59-L65) lists JW-56EA46 as j17E21a, J-C1C88A as j4c3seb, JW-2D4E47 as j4c1201 and JD-E853F0683D as j005c3. The catalogue includes the original 88 positions. These shared positions provide no independent test.

In comparison.csv each line number refers to their [archived W84 measurements](https://github.com/thunkii/jovian-moon-hunt/blob/b4fade6e5bb8a3e226aeae74723f3823259581b3/catalog/multi_opp_moons_astrometry.mpc#L20902-L20916). The separations use the unchanged 36-position solution. Six timestamps on 24 and 26 March come within 1.2 s of frames in two of our DECam stacks. Treat these as possible repeated exposures. The other three dates are absent from the fitted data. Selection of these positions by another catalogue may also depend on orbital predictions. All nine remain outside our solution.

## Other tests

- J-C1C88A. The 2003 CFHT measurements helped locate the 2005 Subaru source. The retrospective ITF-only orbit alone misses the archive positions by 156.5″ RMS. Searches in the wider uncertainty region followed inspection of the field. With all of 2021 omitted the prediction RMS is 0.536″. Nightly offsets persist with different force models. I retained all 18 positions.
- JW-2D4E47. The 2017 formal one-sigma semiaxes from eight ITF points were about 94″ and 7.9″. Five HSC positions at a common offset favour the same source across the sequence. The extended orbit then predicts the two 2016 positions to within 0.38″ each. Both December 2024 nights use j1c009a. The nearby j1c009c track remains separate.
- JD-E853F0683D. The 2017 Subaru and DECam measurements test the ITF orbit within a known season. Excluding the entire 2017 season leaves only two seasons. Additional dates would be particularly valuable here.

## Identification checks

I compared the 147 directions against nominal satellite predictions from 115 JPL, 107 MPC and 36 local orbits. These lists overlap. The closest nominal separation was 102.7″. For the first gallery exposure, a SkyBoT query centred on the measured direction at Subaru returned (454158) at 23.54″ separation. Nearby stationary sources in NED do not follow the moving sequence.

SkyDex flagged two nearby fields at other epochs. I predicted each orbit at the dates and stations of the compared observations. The closest separations from the tabulated measurements in [James Mifflin’s four linkages](https://skydex.org/jupiter-itf-2011-2026) and the [two Kuiper belt recoveries](https://skydex.org/two-rubin-outer-classical-kbo-decam-recoveries) were 505.9″ and 1144.0″ respectively. The wider comparison also included Jovian Moon Hunt and Aditya Singh’s published measurements. The four shared records are listed above. For the two additions I also checked [JML001](https://skydex.org/u1-jovian-link). Its nearest listed position was over 1,298″ away. For each of the 102 added archival exposures, the MPC snapshot returned no entry within 15 s and 10″ per tangent-plane axis of the fitted position. Uncertain and unpublished orbits can escape these checks. We welcome independent measurements and new observing epochs.

## Credit

Anton Sibilev with OpenAI Codex. Credit the original MPC contributors, the observing teams, CFHT and CADC, the Víctor M. Blanco 4 m Telescope and DECam at CTIO, NOIRLab, Gaia DR3 and Pan-STARRS1 DR2. See the [project acknowledgements](https://sso.fullnode.pro/n-sats/#sources) for the archive credits. Based in part on data collected at Subaru Telescope and obtained from the SMOKA, which is operated by the Astronomy Data Center, National Astronomical Observatory of Japan.
