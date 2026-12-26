# Plan, written 2026-12-25 04:37 UTC, before any new transit was timed or any published ephemeris compared
Question: which published transit times of exoplanets are on the wrong clock, where did the error enter, and which published conclusions lean on them?
Background: barycentric times must be in TDB. Times left in UTC are early by D = TDB-UTC (64.18 s in 1999-2005, 65.18 s from 2006, 66.18 s from 2009, 67.18 s from July 2012, 68.18 s from July 2015, 69.18 s from 2017). A repeated conversion makes them late by D.

## Not blind (known before this plan)
WASP-121 b, TrES-1 b, WASP-80 b, WASP-17 b (our entries of 2026-12-22 and 2026-12-24). TrES-3 b (Christiansen+2011), WASP-127 b (Lam+2017) and WASP-151 b (Demangeon+2018) were picked by an earlier scan because they run 67 to 91 s early; they start as suspects, not as random picks.
Seen before this plan: the published TOI-2109 b times of arXiv:2609.26894 (JWST lies 1 to 6 s from the line of the other data, so no clock error there).

## Reference clock
TESS SPOC 2-minute light curves (time stamps in TDB), all public sectors to 109. One mid-time per sector, one shared transit shape per planet, straight-line trend per transit. 5 s added in quadrature per sector. Linear ephemeris; errors scaled by sqrt(reduced chi2) when that is above 1.
A planet is dropped from the counts if the NASA archive flags transit timing variations, if its TESS times scatter with reduced chi2 above 3 about a constant period, or if it has fewer than 2 sectors or less than 1 year between them.

## What is tested
A. NASA Exoplanet Archive table ps: every published mid-time (T0) of a non-Kepler, non-K2 planet, with its error and time label.
B. Single literature transit times in the Ivshina & Winn (2022) database, averaged per planet and source paper.
C. Literature times as used by ExoClock (offsets from its literature page), per planet and source.
D. Kepler planets: each archive ephemeris against the final Kepler table (DR25) at the same epoch; DR25's own clock is checked with TESS on deep transits. Known: Kepler times were in UTC until the 2013 reprocessing (MAST notice of 29 November 2012).

## Rules
Offset d = published minus TESS line at that orbit; s = published error and line error in quadrature. Testable if s <= 22 s.
- on TDB: |d| <= 2s and |d+D| > 2s (and the likelihood ratio against UTC above 20)
- on UTC: |d+D| <= 2s and |d| >= 3s
- converted twice: |d-D| <= 2s and |d| >= 3s
- light travel time missing or doubled: same rule with the light travel time L of that date, only if |L| >= 3s
- else: unclear
Chance rate: errors scatter to both sides alike, so the number of "converted twice" cases without support in the papers bounds the false alarms among the "on UTC" cases. Also a fake test with D replaced by -2D, 2D, -D/2.
Population: mixture of three Gaussians (0, -D, +D) with a common extra scatter plus a broad outlier part, fitted per label class (BJD, BJD-TDB, HJD, BJD-UTC).

## Cause
For every "on UTC" or "converted twice" case read the source paper. "Shown" needs the offset and the paper's own words (or printed values that differ from the listed ones by D). Offset alone is "consistent with". A real orbit change can also make old times early, so an offset alone never counts as shown.
Say where the error entered: the paper, the archive label, or a later compilation. A paper that says UTC made no error.

## Consequences
Refit every published period-change or timing claim that uses a flagged set, with and without the correction, same method and error bars as the claim where possible.

## Checks
Second timing code (raw SAP flux, other transit shape) for every planet named in the write-up. Published TESS times (Ivshina & Winn 2022) compared with ours. Leave-one-sector-out for each named case.
Anything changed after this file goes in DEVIATIONS.txt.
