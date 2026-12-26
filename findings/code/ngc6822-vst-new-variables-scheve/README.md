# NGC 6822: 4 new variable-star candidates (VST)

Derived tables and figures for the Skydex entry `ngc6822-vst-new-variables-scheve`. Source data: public ESO VST/OmegaCAM frames, programs 110.25A9.001, 112.266U.001, 113.26YU.001, 114.27U1.001.

Files
- `catalog.csv` - the 4 'new discovery (candidate)' stars (the 5 variables that are not claimed are described in the entry text only): id, position (deg, ICRS), magnitude(s), colour, class label (candidate), amplitude, period or alias set, grade, confirmation, Gaia DR4/DR3 gate columns, SIMBAD/NED 3 arcsec matches, verdict, claim scope.
- `lightcurves.csv` - per-epoch photometry (id, band, epoch_set, mjd, mag, err).
- `gaia_gate.csv` - Gaia DR4 `vari_classifier_result` + `vari_summary` and DR3 `vari_*` results for every star. Where there is no Gaia source the row says "no Gaia source within 1.5 arcsec".
- `figures/<id>.png`, `overview.png`, `lc_stats.csv` - produced by `analyze.py` from the two tables above.
- `revision_tests.csv` - the pre-registered i-band coherence test (chi2 vs constant, intrinsic scatter, von Neumann ratio with a permutation null) for e3-13876 (fails) and e7-7222 (sanity check, passes), r and i.
- `receipts.json` - sha256 and size of every file, the repo commit of `check_finding.py` used, and the dates of the known-object checks.

Run: `python -I -X utf8 analyze.py OUTDIR` (numpy and matplotlib only; reads `catalog.csv` and `lightcurves.csv` next to the script).

Not included: the photometry itself. Forced PSF photometry, the search, the null/injection tests and the confirmation tests were run on local copies of public archive images with a longer pipeline; `analyze.py` re-plots and summarises the published tables only. Class labels and periods are candidates; see the entry text for aliasing and purity caveats.
