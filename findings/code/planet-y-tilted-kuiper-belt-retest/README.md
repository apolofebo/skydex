# Is the distant Kuiper belt tilted? Code and data

Public data only: orbits and error matrices from JPL (SBDB) and the Minor Planet Center, 24 and 25 December 2026; archive objects from Zenodo 25157200.

`python3 tilt_test.py` prints every measured tilt of the entry in about five minutes on four cores (`--quick`: fewer swaps, about two minutes). It needs only numpy, scipy and `catalog.csv`. The output of the full run is in `results.txt`, followed by the output of `place_effect.py` and `planet_y.py show`.

| File | What it is |
|---|---|
| `catalog.csv` | One row per object, barycentric orbit in J2000 ecliptic coordinates. Group A: the 46 kept in the 2025 paper. B: in JPL's list on 14 May 2025 but not kept. C: entered later. D: objects without a designation from a public archive search. N: control, 50 to 80 au. Of the 534 candidates counted in the plan, 393 are listed; the others had too uncertain an orbit (pole error above 3 degrees, or fewer than half of the clones inside the limits). The main test uses B and C with a pole error below 1 degree and at least 90 percent of the clones inside 80 to 400 au and beyond 30 au at perihelion. |
| `tilt_test.py` | All tests: the paper's likelihood, the mirror test for chance levels, the false tilt from places of a later date, other limits on orbits and clones, the older method. |
| `place_effect.py` | The false tilt once more, from simulated flat belts instead of mirror twins, and its cause. |
| `sort_objects.py`, `orbits.py`, `common.py` | Download an orbit, draw 90 clones, follow them for 10 million years and sort them with SBDynT (commit 49f917c5; release v1.0.0 has another layout and does not work). The shares in `catalog.csv` came from a faster version, see below. Orbits at JPL and the MPC change with time, so later runs give slightly different shares. |
| `planet_y.py`, `integrator.c` | The paper's example planet, simulated with kept and left-out objects (four parts, about half an hour each). |
| `PLAN.md`, `ADDENDUM-1.md`, `ADDENDUM-2.md`, `DEVIATIONS.md` | The plan (written after a rough first look, before the main test; 02:38 UTC on 25 December 2026), two additions (03:26 and 03:55 UTC), and every later change. |

## Columns of `catalog.csv`

- `epoch_jd`: date of the orbit. `found_jd`: date of the observation marked as the discovery; for five objects and for group N the middle of the half-month in the designation. `station`: observatory code of that observation.
- `pole_err_deg`: rms error of the orbit pole. `share_inside`: share of the 91 clones inside 80 to 400 au and beyond 30 au at perihelion. `resonant_share`: share of the 91 clones that SBDynT calls resonant.
- `arc_days`: days between first and last observation. `condition_code`: JPL's orbit uncertainty, 0 (best) to 9. `orbit_from`: JPL or MPC.

## Installation for `sort_objects.py` and `planet_y.py`

Linux; `planet_y.py` also needs gcc and a processor with AVX-512:

    python3 -m venv env
    env/bin/pip install --timeout 300 jplephem https://github.com/small-body-dynamics/SBDynT/archive/49f917c54b46af89112d3e288c8721f528f7ea9c.zip
    mkdir data && curl -o data/de440s.bsp https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp
    env/bin/python sort_objects.py 11 "2011 BR163"

The archive (402 MB) holds SBDynT's training data; a plain `git clone` brings only pointer files. The first start trains the classifiers and takes a few minutes; after that 11 clones take about 3 minutes per object, 91 clones about 25.

## Licence and citation

For speed, the shares in `catalog.csv` were made with our own integrator and five functions of SBDynT rewritten (`DEVIATIONS.md`, item 3). Those rewrites fall under SBDynT's licence, GPL-3.0, so they are not in this MIT-licensed repository. `sort_objects.py` runs the untouched tool, which gave the same class for 36 of 36 clones in the check described there. Please cite Spencer et al. 2026 (AJ 171, 336) and Volk and Malhotra 2025 (arXiv:2405.05185) for SBDynT, Siraj, Chyba and Tremaine 2025 for the likelihood and the claim, and Giorgi (Zenodo 25157200, CC BY 4.0) for the archive objects.
