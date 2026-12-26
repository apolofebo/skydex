# The sign of projected latitude motion in CNEOS-22

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Recover the numbers

Run from this directory. The package includes the data needed for the offline tests. See requirements.txt for tested versions. The detector plate needs Pillow with animated WebP support and DejaVu Sans. The optional NOAA extraction needs the system netCDF C library and requests.

    python3 -B check.py
    python3 -B rates.py
    python3 -B orbits.py
    python3 -B projected.py
    python3 -B plot.py

The first command uses only the standard library. The second uses NumPy. The last two numerical checks require NumPy, Astropy and ERFA. The plot command replaces both derived WebPs under findings/assets.

To retrieve the original archives and regenerate the tables in a new directory, run

    python3 -B extract.py cache replay
    python3 -B detail.py cache replay
    python3 -B catalogue.py cache replay
    for f in replay/*.csv; do diff "$(basename "$f")" "$f"; done

These use the frozen pairs.json. The NASA comparison reads the local target.csv, so check the diff against replay/target.csv. Verify original file hashes against manifest.csv and attachments.csv. To repeat the public catalog selection against current data, run the following in a different directory from the first replay

    python3 -B extract.py cache updated --new

That command also downloads the selected files. Compare updated/pairs.json and updated/states.csv against this snapshot. Only the original 20 pairs enter detail.py. The scripts use day as the key within this selected set, where dates are unique.

## Inputs and selection

The two catalogs were retrieved 25 December 2026. The search used public data only.

* [NASA/JPL CNEOS fireballs](https://ssd-api.jpl.nasa.gov/fireball.api?vel-comp=true), 1,074 records, SHA-256 820c3b8b5341d66d486bfe1d1a9ab685170e8570c30c69167d9e3b773e709914. Data from US Government sensors. See the [API field definitions](https://ssd-api.jpl.nasa.gov/doc/fireball.html).
* [NASA Ames GLM bolide archive](https://neo-bolide.ndc.nasa.gov/service/event/public), 11,611 entries, SHA-256 860500e29c793c3e310104974d27ed7183d19d1963e9744fb6dd458ac6516292. Target ID 62f03736f0bb2870769b3011. A human-published event with two attached GLM lists and other detection recorded as USG.
* [NOAA GOES Open Data](https://registry.opendata.aws/noaa-goes/). Level 2 GLM Lightning Cluster Filter Algorithm data from GOES-16 through GOES-19. Original file names, direct URLs and hashes are in manifest.csv. The two NASA CSVs give a check on event membership using the same GOES detections. Neither the event pixels nor the NASA summaries are extra independent observers.

The JPL rows with complete velocity, latitude, longitude and altitude give 360 states. For each NASA event use the nearest state by time, at most 10 seconds away, with latitude and longitude differences no larger than 4 and 6 degrees. Demand at least two GLM attachments and a minimum attached duration of 0.30 s. For these 20 pairs, 45 of the 46 pointed-to files were available. The GOES-17 file for 1 February 2019 returned HTTP 404. Its GOES-16 data are retained and the event is excluded from paired comparisons. Coverage refers to these particular files. The analysis does not fill adjacent time windows outside the files.

Read the indicated GLM groups within four seconds and within three degrees on both coordinate axes around each JPL record. Decode signed storage, scale and offset and use file start UTC plus observation time offset. The 1,204 target rows match the two NASA CSVs as multisets by time truncated to milliseconds and coordinates rounded to 7 decimals. These decimal places preserve row identity and convey no positional accuracy. Control windows may contain unrelated lightning. They were selected by the same procedure but were not individually matched to the NASA CSVs.

## Tests and interpretation

For each view fit latitude as a linear function of seconds with an intercept. Compare equal group weights to weights proportional to group energy. The latter reduce the leverage of faint groups. Neither is a calibrated uncertainty model. The full sample uses every group, including flagged ones. The fit comparison came after inspecting the spatial pattern. It requires no geographical cut between the two populations.

| Satellite | Groups | Equal weights, deg/s | Energy weights, deg/s | Energy north of 5.75° S |
| --- | ---: | ---: | ---: | ---: |
| GOES-16 | 569 | +0.1434 | −0.0714 | 0.526% |
| GOES-17 | 635 | +0.1677 | −0.0604 | 1.055% |

The rates script reconstructs both slopes from the sums of w, wt, wy, wtt and wty in moments.csv. It repeats the target regressions after dropping each occupied block in turn, with blocks anchored on the JPL reference second. At 200 ms the least negative weighted slopes were −0.0443 and −0.0208 deg/s. The positive slopes stayed above +0.079 deg/s in both views. These are sensitivity ranges. The measurements are autocorrelated and use very few distinct detector pixels. No confidence interval or false alarm rate is inferred. A trim of the northernmost groups with a budget of 1.5% or 2% of group energy reverses the endpoint direction in both views. A budget of 1% misses the GOES-17 reversal. See trim.csv and endpoint_plan.md.

The original objective in plan.md was to constrain speed. A trial stereo line fit using the highest-energy continuous trains split at 0.1 s gaps gave visibly different train endpoints. The last GOES-16 pulse fell outside its train while the GOES-17 train kept the late pulse. A single trajectory is a poor model. I stopped before extending that fit to acceleration or using the planned Polar-IM benchmark. I make no independent speed estimate. The two later planning notes record exploratory changes of question, not pre-registration.

The secondary spatial test uses measured group latitudes south of 5.80° S and north of 5.75° S. One GOES-16 group lies between them. The two bands overlap in time at 18 and 24 exact same-camera timestamps, with median pair separations 0.3083° and 0.2892° in latitude. Later groups above the cut number 79 and 124 after 1.61143 s. Repeating with latitude boundaries 5.70° and 5.80° S checks dependence on the cut. For the control statistic require two quality-zero groups at the same time, 0.20–0.40° apart in latitude and at most 0.15° apart in longitude. Count each eastern timestamp with a matching western split within 2 ms once. There are three such times near 1.423 seconds and up to two after shifting one clock by ±0.1 to ±1.0 s. Another paired event, 26 July 2023, also shows coincidences. Widening the band to 0.15–0.45° admits four other events and narrowing to 0.25–0.35° admits none. No unique physical explanation follows.

The groups are located on the nominal lightning surface. Parallax shifts the two apparent tracks. The plate maps all 2,350 L2 event centers, grouped by coordinates rounded to 0.001° for display. It uses square markers with fixed size and a logarithmic energy stretch per display mode. These symbols do not trace calibrated pixel outlines. Grid intervals are about 0.1° in separate fields centered at 86.95° W and 86.66° W, both 5.79° S. The first frame integrates over the whole event. All other frames cover consecutive 80 ms intervals. A single isolated event in the gap receives the southern display color. The scatterplot shows this intermediate group in gray. The shaded strip at 1.410–1.435 s brackets the matching split timestamps.

## Independent context and limitations

The JPL Earth-fixed vector has a local north component of −9.71 km/s. The projected.py check projects one second of a straight trajectory around the reported location into each camera, intersecting a proxy lightning ellipsoid of equatorial and polar radii 6,392.137 and 6,362.752 km. It uses nominal satellite positions, ignores attitude errors and gives −0.0614 and −0.0585 deg/s. Only the sign is used. The energy-weighted fits share that sign. Agreement in one component cannot establish speed, radiant or origin. No claim is made that NASA estimates velocity by either fit.

The orbits script computes a preliminary point-mass screen with WGS84 positions, Earth rotation added to Earth-fixed velocities, inbound geocentric asymptote, Earth orientation with UTC approximating UT1, and heliocentric Earth velocity from ERFA. It omits drag, radiative selection, lunar perturbations and measurement uncertainties. Of 360 states, 357 admit an unbound Earth approach and seven exceed solar escape speed nominally. For 28 July 2022 the nominal heliocentric speed is 46.98 km/s against escape speed 41.80 km/s. Changing the rotation convention moves the 30 January 2026 event across the nominal boundary. The screen motivates the target and establishes no new interstellar event.

The ordinary possibilities include sensor response or processing artifacts in both GLMs, overlapping lightning, scattering and spatially extended emission. Only a few rows of the detectors drive the pattern. A useful test would compare calibrated instrument response and frame timing against independent fast optical astrometry. This measurement alone cannot identify another body.

## Literature and overlap

[Cloete and Loeb](https://arxiv.org/abs/2602.08956) proposed CNEOS-22. [Duran and Loeb](https://arxiv.org/abs/2609.06745) revisit the velocity calibration and use GLM cross-checks. See [Smith et al.](https://arxiv.org/abs/2106.09189) for GLM detection and [Ozerov et al.](https://arxiv.org/abs/2311.02776) for selection biases. The [CNEOS error study](https://doi.org/10.1051/0004-6361/202554224) and [critical reassessment](https://doi.org/10.1051/0004-6361/202449569) reinforce the need for independent checks.

On 25 December 2026 I checked Skydex listings, arXiv and OpenAlex by CNEOS-22 and date plus interstellar or bolide, Crossref bibliographic matches and Zenodo by CNEOS-22. OpenAlex initially rate-limited queries, then returned both principal references. I found no earlier account of this particular two-camera regression reversal. This is a limited search of indexed literature. Priority is open.
