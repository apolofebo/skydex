# Could a real pair be projected together on both dates?

The image tests and the geometric calculation answer different questions. The geometry guarantees separation under a specified orbit model. The image tests sample performance at various contrasts, angles, positions and noise realizations. Those tests do not guarantee detection at every possible pixel and brightness.

## Assumptions and scale

Use an isolated two-body Kepler orbit with fixed elements over 14 days. Let M be total mass in kg, P period in days, e eccentricity and a relative semimajor axis in km. We use G = 6.67430 × 10⁻²⁰ km³ kg⁻¹ s⁻², so

    a = [G M (86400 P / 2π)²]^(1/3).

The main example covers 55 ≤ P ≤ 85 days, 0 ≤ e ≤ 0.15 and 0.6 ≤ M/10²⁰ ≤ 3. Other tested boxes are in ranges.csv. The period and mass are scenarios. The main box includes the timescale suggested by the Hubble proposal and the measured total mass of Varda–Ilmarë. To illustrate the role of albedo and density, masses.csv converts effective diameter D into two spherical diameters at equal albedo. For the satellite/primary light ratio q, D1 = D/√(1+q) and D2 = D1√q. At bulk density 1 g/cm³ and Δm = 1.30, effective diameters 500 and 870 km would give approximately 0.51 and 2.71 × 10²⁰ kg. Neither a common density nor a common albedo is known. A smaller total mass can reduce the separation.

horizons.csv holds light-time-corrected [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/) vectors in equatorial frame coordinates, AU, target 523794 relative to HST (500@-48), JPL solution 28. The dates are the ESA exposure midpoints, checked against the image headers. The vectors give target distances near 61.09 and 61.20 AU. For dynamical phase subtract distance divided by c from each reception time, then average the six emission times per visit. Their gap is 14.233483 days. UTC differences are adequate here. No leap second crossed the visits. UTC versus dynamical time variation over this interval and differential light travel within the pair are far below the adopted timing allowance. The measured HST sight lines are used for every orbit simulation.

## View-independent lower bound

Write the plane coordinates in units of a. Solve E − e sin E = m for the eccentric anomaly at mean anomaly m. Set

    r(m,e) = (cos E − e, √(1−e²) sin E).

For two positions u,v and a common line of sight, the smallest possible value of the larger projected separation over all viewing directions is

    f(u,v) = |ux vy − uy vx| / max( |u+v|, |u−v| ).

One proof uses the centrally symmetric convex hull of u, −u, v and −v. A line of sight in the orbital plane minimizes the widths since tilting it out of the plane can only increase each projected length. The larger absolute projection onto a perpendicular direction in that plane is the support distance to the hull. Its minimum is the distance from the origin to the nearest edge. The four edge lines have distances equal to the numerator above divided by either of the two edge lengths in the denominator. The collinear case gives zero directly. audit.py independently compares the formula to a scan of 10,000 directions for each of 250 random pairs.

Evaluate f for the two anomalies m ± π gap/P. Reflection about the apsidal line and exchanging the two visits leave f unchanged, so midpoint phases 0 through π suffice. At P = 60 d, M = 10²⁰ kg and e = 0, a = 16,562 km. For a common line of sight and the mean distance the worst orientation still gives about 0.253 arcsec at one visit. examples.csv varies P at fixed example mass. The upper plot is illustrative and samples phase without the margins used below.

## Covering the gaps between samples

For any fixed line of sight the length of a projected vector changes by at most the length of the vector perturbation. The same maximum perturbation bound survives taking a maximum over the two visits and a minimum over viewing directions. We use it to turn the sampled calculation into a conservative envelope over each period and eccentricity interval.

For each half-day period cell [P0,P1] and each 0.01-wide eccentricity cell [e0,e1] use cell centers Pc and ec. Sample midpoint mean anomaly on 512 equal intervals of [0,π]. In limits.csv the minimum sampled f is grid_unit. Define v = √((1+e1)/(1−e1)), the largest dimensionless orbital speed per radian of mean anomaly. Differentiating Kepler's equation gives |∂E/∂e| ≤ 1/(1−e1). Differentiating the position also gives a fixed-E contribution bounded by 1/√(1−e1²). From grid_unit we subtract all the following quantities.

* v π/(2 × 512) for the nearest phase grid point.
* v π gap (1/P0 − 1/Pc) for the period grid.
* 0.005 [1/(1−e1) + 1/√(1−e1²)] for the eccentricity grid.
* v 2π TOL/P0 for motion across the visit. TOL is the greatest exposure midpoint displacement from its visit mean plus 0.003 day, about 0.01598 day in total. The extra 259 s covers the 179 s half-exposure and timing margin.
* (1+e1) LOS for the changing view. LOS is the greatest unit-vector chord from the average direction plus 0.00002, about 0.001481. This bounds the change in the orthogonal projection operator and allows motion within an exposure.
* An additional 10⁻⁹ in normalized separation as a numerical margin. The Kepler solver checks the residual of its equation to 10⁻¹⁰ radians. This calculation is a conservative numerical bound under the model, not an interval-arithmetic certification.

Multiply the nonnegative remainder by a at P0 and the minimum mass to obtain a physical lower bound L. The largest possible relative distance B uses a at P1 and the maximum mass, multiplied by (1+e1). Allow the barycenter distance to range from the smallest measured distance minus 100,000 km to the largest plus 100,000 km, denoted d and D. For two rays from the observer to the two bodies, the norm of their vector cross product equals barycenter distance times projected physical separation. Both body distances lie within B of the barycenter distance. Thus the small apparent angle at the more separated visit is at least L d/(D+B)² and at most arcsin[B D/(d−B)²] in radians. geometry.py converts to arcsec. The conservative envelope over all 900 cells is 0.12866–0.78356 arcsec. At least one of the two visits stays in the tested 0.12–0.80 arcsec range throughout its exposures.

## Explicit exceptions

hidden.csv gives two edge-on examples at M = 10²⁰ kg. Place the minor axis along the average line of sight. Center the interval on pericenter. For a circular orbit P = 2 gap = 28.46697 days, both visits can lie at opposite conjunctions. For P = 60 days choose e by solving

    arccos(e) − e √(1−e²) = π gap/P.

At e ≈ 0.426 the positions lie at true anomalies ±90° and project together in the common-view approximation. Using each actual HST direction and time yields center separations under 0.001 arcsec at the exposure midpoints in both examples. These are geometric constructions. Occultation, brightness changes and detailed disk shapes are outside this image-separation argument.

## A prospective four-visit test

future.csv holds geocentric JPL vectors to the target and Sun for October 2027. followup.py evaluates a hypothetical sequence on October 1, 8, 15 and 22 at 00:00 UTC. Solar elongations would range from 166° to 178°. No such visits are asserted to be scheduled. Telescope availability, pointing restrictions and exposure sensitivity have to be checked separately.

For a given phase at these four dates, the largest of the six pairwise bounds f is a lower bound for the maximum separation across all four. We sample 768 intervals over a full cycle, period cells of 0.1 day, and 0.01 eccentricity cells. The same uncertainty margins apply with 2π times the largest offset from the mean emission date replacing π gap in the period-grid term. We allow 0.06 day for each actual exposure relative to the planned visit time, 0.0001 added to the unit-vector chord, and 500,000 km added on either side of the observed distance range.

For M in 1–2 × 10²⁰ kg, proposed.csv gives 0.148–0.347 arcsec at a favorable visit for P = 27–30 days and e ≤ 0.10. For P = 55–65 days and e ≤ 0.45 it gives 0.138–0.765 arcsec. The two cases include the geometries above and cover arbitrary starting phases. A new instrument and data reduction would need their own recovery tests.
