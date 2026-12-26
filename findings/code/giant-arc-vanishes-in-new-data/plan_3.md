# Plan 3: the Giant Ring in DESI's galaxies

Frozen 2026-12-25 04:23 UTC, before any DESI galaxy in the ring was counted.
Code at that time: giant_ring.py sha256 bb68ef68a796380fb2ed6fe38248dc163b71e4e0f5d1238791f337a690f7ba7e, lib.py sha256 5fd28285a586801d4169e77bfd9923e9a66b0c0b72dcb1518f950ba4539d0d5d.

## The claim
Lopez & Clowes (MNRAS, 21 December 2026, arXiv 2604.17534) report a Giant Ring about 1 Gpc across that starts from the
Giant Arc and surrounds the Big Ring. It is traced by gas clouds (Mg II absorbers) in SDSS DR16 quasar spectra.
- Predicted ring, drawn through the Giant Arc and a northern arc before the authors looked at the field: 94 clouds, 3.28 sigma,
  so 67.1 expected, an excess of +40% (+-14% from counting).
- Ring seen by eye, with the plane tilted: 95 clouds, 4.04 sigma, +51%.
- Best-fitting ring, the best of a large search: 112 clouds, 4.73 sigma, +56%.

## What was known before this plan
- R. Ou (Zenodo 10.5281/zenodo.23053471, 30 September 2026) tested a ring of slightly different shape in DESI DR1 galaxies and
  found +6 to +9% with a scatter of 7.4%.
- My own count in the Giant Arc's volume gave +4.5%. That volume makes up 18% of the predicted ring and 39% of the part of it
  that DESI has seen. So this test is not fully blind, and the ring without the arc's volume is tested on its own.

## Design numbers (random points and 25 simulated DESI universes only, no DESI galaxy)
| Ring | Seen by DESI | Paper's clouds there / expected | Galaxies expected | Scatter at the same place in 25 simulated universes |
|---|---|---|---|---|
| predicted | 41% | 46 / 27.5 | about 1,580 | 7.7% |
| seen by eye | 47% | 44 / 29.5 | about 1,480 | 7.5% |
| best-fitting | 49% | 59 / 35.3 | about 2,030 | 6.2% |
| predicted, without the arc | 30% | 24 / 16.7 | about 940 | 9.8% |

A real excess of +40% in the predicted ring would stand out at 3 times the scatter in 98% of trials, +30% in 88%, +20% in 36%.
New gas clouds cannot test the ring: DESI quasars that are not in SDSS DR16 should show only 6 clouds in it.

## The test
Count DESI DR1 luminous red galaxies (weighted, NGC, random files 0 and 1) in each ring, 40 Mpc wide, through the full depth
of the paper's data, on the part that DESI covers. The excess is compared with the scatter: the largest of (a) the ring's place
in 25 simulated universes, (b) random places in them, (c) random places in the data more than 25 degrees away.

Red galaxies gather more strongly than gas clouds, so a ring that is real should show at least the claimed excess in them.

## The rule, for the predicted ring (main result)
- Ruled out at the claimed strength: excess + 3 scatters is below +40%.
- Confirmed: the excess is above 3 scatters, and +40% is less than 3 scatters above it.
- Anything else: undecided. In every case the 95% upper limit (excess + 1.645 scatters) is reported.
The same rule is applied to the other rings with their own claimed excess, and to the ring without the arc with +40%.

## Variants, reported whatever they show
Random files 2 and 3; shell 20 and 80 Mpc wide; depth as printed in the paper (0.722 to 0.862).
