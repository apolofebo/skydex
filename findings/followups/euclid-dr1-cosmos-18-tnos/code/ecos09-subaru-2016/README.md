# ECOS09 and H364715

Candidate linkage by Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI). The proposed result is the association between the 2016 and 2024 tracks. The 2016 observations already share one identifier in the MPC Isolated Tracklet File. David Jiménez Alba (@Belzedar94) reported the 2024 detections.

## Replay

Run python3 -B replay.py using Python 3.12 with NumPy, pandas, SciPy, astropy and jplephem. The script checks times or positions against the source rows and refits the 31 observations, then repeats the two omitted-night tests. It also checks saved rival fits and nearest records. All replay inputs are included. No archive access is needed.

In a working copy run python3 -B arc.py for all eight-planet fits, python3 -B contrast.py for all 162 two-body comparisons and python3 -B figures.py with Pillow and DejaVu Sans to rebuild both graphics. These steps overwrite derived tables or illustrations. The illustrations show predicted coordinates and measurement errors. The sky path represents an observer at Earth’s center and excludes the small topocentric or spacecraft displacement of the observations. The markers show the model endpoints.

## Credits and provenance

- MPC Isolated Tracklet File, T09 Subaru Telescope at Maunakea. Original reporters of H364715, March 4 and March 7, 2016. The nine 80-column records are preserved with file line numbers in raw.csv. The discovery flags and track labels are from the source file. I do not claim authorship of the measurements.
- ESA Euclid and the Euclid Consortium, VIS DR1 Foundation COSMOS observations on November 22–27, 2024. David Jiménez Alba’s catalog and spacecraft vectors are at https://doi.org/10.5281/zenodo.25100526 and https://github.com/Belzedar94/euclid-dr1-cosmos-18-tnos. The release license accompanies the data. The published [gallery](https://github.com/Belzedar94/euclid-dr1-cosmos-18-tnos/blob/6f76b53636aec97c5c6b2ae49c66c5f3c3ae5ff3/media/euclid_cosmos_18_verified_gallery.png) provides image context.
- epochs.csv is euclid_cosmos_18_epochs.csv from macrogrants/skydex at db903312e0ea14616c307b38fb1b1d6c7f41f26d under findings/code/euclid-dr1-cosmos-18-tnos. euclid.csv contains the header and 22 ECOS09 rows. ec09.psv selects the table header and ECOS09 rows from euclid_cosmos_18_ades.psv at the same commit. The ADES positions and uncertainties come from this prior work.
- JPL Solar System Dynamics, DE440s and orbital elements, and MPC orbital elements and observatory codes. Data checked on December 25, 2026. The lists change over time. A later copy may give different results.

## Full reconstruction

Place the following public resources next to the scripts using these local names. Check sha256sum -c inputs.sha256. All times in the source records are UTC. Rebuild in a fresh copy.

- itf.gz from https://minorplanetcenter.net/iau/ITF/itf.txt.gz
- mpc.gz from https://minorplanetcenter.net/iau/MPCORB/MPCORB.DAT.gz
- num.gz from https://ssd.jpl.nasa.gov/dat/ELEMENTS.NUMBR.gz
- unnum.gz from https://ssd.jpl.nasa.gov/dat/ELEMENTS.UNNUM.gz
- de440s.bsp from https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp
- obscodes.txt is a snapshot of https://minorplanetcenter.net/iau/lists/ObsCodes.html

    python3 -B nights.py
    python3 -B ingest.py
    python3 -B arc.py
    python3 -B contrast.py --build
    python3 -B forecast.py
    python3 -B known.py
    python3 -B replay.py

nights.py processes all 28,601 T09 records from the two dates, retaining within-night groups of at least two distinct times. Of 7,183 groups, 165 have a fitted sky speed under 10 arcsec per hour. All cross-night pairs within 410 arcsec of their respective centroids in a fixed tangent approximation enter the test, without matching identifiers, directions, magnitudes or colors. This gives nine pairs, including five with shared identifiers. The enumeration is conditional on these particular dates, site and angular cuts.

For the initial broad exploratory search across earlier seasons, also use a C++17 compiler and gzip. These steps generate large temporary catalogs.

    g++ -O3 -std=c++17 prep.cpp -o prep
    g++ -O3 -std=c++17 parse.cpp -o parse
    gzip -dc itf.gz | ./prep > compact.csv
    gzip -dc itf.gz | ./parse > itf.csv
    python3 -B browse.py

The archive snapshot has 8,922,460 physical lines. The 1990–2026 filter in parse.cpp widens the sky cone with elapsed time and keeps unknown magnitudes or objects at 20.5 mag or fainter. It retains 1,304,711 optical positions. The subset of slow, nearly linear groups has 24,419 nightly tracks with rates under 12 arcsec per hour, span over 0.035 h and sky residual below 0.85 arcsec. The script tries an approximate range and radial-speed grid for each Euclid candidate and transports the allowed orbits to those nights. The output includes the H364715 matches to ECOS09. The two preliminary misses of 284 and 291 arcsec reflect coarse sampling of an orbit family. Several single-night matches rank higher on that coarse score. I selected the promising repeat track after inspecting dates, fitted rates and brightness. A parallel search included Roman and public Rubin targets. This package reproduces the Euclid branch.

## Modeling assumptions and limits

The final fit uses JPL DE440s positions of the Sun and eight planetary barycenters sampled every eight days, cubic interpolation, DOP853 test-particle integration, iterative light time, and a tangent plane at each measured direction. UTC is converted to TDB. Topocentric T09 vectors use the MPC station constants and the Earth rotation matrix with zero polar motion. The 2024 positions use the reported Euclid barycentric vectors. A direct check against Earth plus the released geocentric vectors agrees to within 0.003 km. Residuals are model minus observed in arcseconds, east and north. The fit assumes independent 0.058 arcsec Euclid ADES uncertainties and 0.16 arcsec Subaru errors per axis. The latter is a working assumption for faint archival observations. Sky RMS uses both axes together.

The elements are barycentric osculating values in the J2000 ecliptic at the fixed epoch in state.csv, with gravitational parameter equal to the sum of the included masses. Position and velocity in state.csv are equatorial au and au/day. fits.csv gives tangent offsets in arcsec, range in au and velocity components in km/s relative to a basis at the mean Euclid direction. covariance.csv uses that parameter order. Formal errors assume the linkage and model are correct. The night_offsets test adds a common error per integer UTC day of 0.10 arcsec for Subaru and 0.04 arcsec for Euclid. The early and late Euclid fits each retain just part of the 2024 data. Raw pixel quality, unmodeled systematics and other possible survey identifications remain open.

The association comparison uses independent two-body refits with the same 0.05 arcsec weight for every Euclid object and 0.16 arcsec for Subaru. It permits ranges of 20–100 au and line-of-sight speeds of ±7 km/s. The scaled error in alternatives.csv is the square root of chi-square per degree of freedom. For no magnitude restriction, or a maximum discrepancy of 1, 1.5 or 2 magnitudes between the mean of each Subaru night and the published VIS value, only ECOS09 paired with H364715 scores below two. A 0.5 mag limit excludes it. Subaru used different filters, i and g, on the two nights. The tests were developed after finding the pair. A local fit can miss other solutions. These counts do not give a false-alarm probability.

known.py screens 9,805 MPC and 9,832 JPL elliptical rows with a ≥12 au and element epochs between MJD 35000 and 61700. The two lists largely overlap. Numerical propagation and approximate light-time correction use the observer vectors for the first exposure of each Subaru night and the first Euclid observation. Separation columns in nearest.csv are arcseconds. Poorly determined orbits, other classes of objects, recent reports and unpublished work can escape this check. The parent entry and earlier follow-up on ECOS01 and ECOS07 were reviewed. A comprehensive literature and official identity check was unavailable. No claim of priority or designation is made.

forecast.csv contains conditional geocentric predictions at 06:00 UTC, among them December 26, 2026 and January–March 2027. Angles are degrees, rates arcsec per hour, formal ellipse axes arcsec and PA east of north. The axes use finite differences along a Cholesky factor of the local covariance. max_fit_shift is the largest separation from the nominal prediction among the selected sensitivity fits. A site-specific calculation, broader uncertainty allowance and renewed identity checks would be needed before observing.
