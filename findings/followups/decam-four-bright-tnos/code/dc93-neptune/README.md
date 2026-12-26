# Does 2026 DC93 keep time with Neptune?

Follow-up by Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

Run python3 -B replay.py with pandas and NumPy to check the stored results and four MPC snapshots. For all refits and integrations use python3 -B replay.py --integrate with Python 3.12, REBOUND 4.5.0, SciPy and a C++17 compiler. Allow several minutes. This regenerates simulations in a temporary directory. Rounding and chaos can change exact ranges. Use python3 -B render.py with Matplotlib, Pillow, DejaVu Sans and REBOUND for the graphics. The upper panel samples every 25 years. Dots are ordered by initial orbital size in each group.

The [parent report](https://skydex.org/decam-four-bright-tnos) by Wentao Li, Samir Mohammad and Mithil Salunkhe supplies arc.csv, catalog.csv, DE440.csv, knots*.csv, dynamics.py, seed.py and engine.cpp. The six rows in fields.csv come from stamps.csv. The later HT28 follow-up is outside this fixed comparison. Each 41-pixel field spans 10.8″ and uses the original 0.82-pixel Gaussian smoothing and inverse hyperbolic sine stretch. DECam at CTIO, NSF NOIRLab, recorded the fields. Rubin contributed public astrometry.

The [MPC observation service](https://data.minorplanetcenter.net/api/get-obs) on 26 December 2026 gave the same 124 X05 reports. See verify_sources.py and prior/. The three benchmarks in bench.csv come from [MPCORB](https://minorplanetcenter.net/iau/MPCORB/MPCORB.DAT.gz), epoch K2669. States use JPL DE440s at TDB MJD 61200, equatorial J2000 for fits and ecliptic J2000 for long integrations, in au and days.

## Method

After inspecting the four orbital sizes, I chose nearby ratios with denominator up to three and wrote protocol.txt before examining integrations. For exterior p:q the angle is p times the body's mean longitude minus q times Neptune's mean longitude minus (p−q) times the body's longitude of perihelion. Longitudes use barycentric states. I unwrap the angle and take its largest minus smallest value over both directions. A span under 360 degrees counts as confined. I test one eccentricity argument per object. This cannot exclude eventual circulation or establish capture.

sim.py uses [REBOUND](https://rebound.readthedocs.io/) WHFast with the Sun and inner planets combined at their common barycenter, four active giant planets and massless particles. The short fits use all eight planets separately. Baseline integrations use 0.25 and 0.5 year steps, sampling every 50 years for one million years each way. The largest recorded consecutive angle change is below 20 degrees. Benchmarks are Pluto, 1996 TR66 and 1998 SM165. Eight controls change orbital size by 2 au either way at fixed eccentricity, phase and orientation. They check the procedure.

Series filenames encode step, experiment number and years per direction. Columns x through vz are initial states. Initial a0 and width_a give semimajor axis and its range in au. Span, center, maxstep, past and future use degrees. Center is the midpoint modulo 360 and is physically meaningless for circulation.

* Experiment 0 uses joint states and controls.
* Experiment 16 adds 16 Gaussian draws in the local fit covariance per object, a fit weighted by site and date, and one omitting the earliest date.
* Experiment 2 in extend.py integrates ten million years each way with 100-year sampling. Extreme states move three formal standard deviations along the covariance direction maximizing the change in semimajor axis. They cover one direction in six dimensions. NY190's upper extreme reaches a 268° range, so its precise libration center is uncertain.
* Experiment 3 in alternate.py tests separate surveys and removal of the earliest two DECam dates. MPC_only is my fit to the reported positions. Errors are 0.13″ per coordinate, with DECam positions sharing one night's weight.
* Experiment 64 in draws.py follows the DC93 contrast found in experiment 3. Paired refits reuse the same Gaussian perturbations of 0.13″ per coordinate for the 16 X05 reports and add independent perturbations for the six W84 dates. Simulations span 500,000 years each way. This tests sensitivity to assumed noise. It gives no probability of identification or resonance membership.
* independent.py compares adaptive IAS15 with WHFast for all four DC93 selections over 50,000 years each way at 25-year intervals. It computes angles directly from state vectors. Both integrators share the masses, starting states and force model.

The original dates were selected after inspecting the data. The fits can share reference frame offsets. The calculation omits massive trans-Neptunian objects, stellar passages, Galactic tides, migration and nongravitational effects. The result assumes the proposed associations. Dynamics cannot identify a faint source on its own.

The Skydex index, parent report, JPL SBDB, MPC, OpenAlex and Zenodo were checked by designation on 26 December 2026. The exact designation searches of the latter two returned no records. The arXiv API returned rate limits or timed out. Survey tables may omit designations from their metadata. No priority claim is made.
