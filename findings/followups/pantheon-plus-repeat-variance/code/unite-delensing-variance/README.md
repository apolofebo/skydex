# Where Unite's lensing variance changes

All commands below run in this directory. Tested with CPython 3.12 and the versions in requirements.txt. Keep Python assertions enabled. The offline replay needs only NumPy and pandas.

```sh
python3 -B replay.py
python3 -m pip install -r requirements.txt
python3 -B audit.py cache rebuilt
python3 -B replay.py rebuilt
python3 -B plot.py figures
python3 -B field.py cache figures
```

The offline replay builds a covariance matrix from the supplied triangle, runs the eigenvalue and redshift permutation checks and evaluates the supplied likelihood profiles and prediction modes. The full audit fetches nine files at [Unite 432f1df](https://github.com/RyanCamo/Unite/tree/432f1dfd0338c714440b4dd3ee2d799de1e35988) using sources.csv and checks SHA-256 before use. It recreates eight result tables in a separate directory. The figures use the supplied tables. To plot a rebuild, copy the scripts and jades.csv into the rebuilt directory and run the plotting commands there. Floating point rounding and modes in near-degenerate subspaces can differ between BLAS implementations. Compare aggregate diagnostics.

## Direct test

1. Match both Hubble diagrams by row, requiring equal identifiers, survey, redshifts and MUERR. Check that the metadata distance shift is minus LENSDMU. Invert the **full** precision matrix by Cholesky decomposition and check its product with the original. Taking a submatrix first would condition on the remaining rows.
2. Keep zHD > 0.2 and LENSDMU = 0. Verify that all 206 distances are unchanged and LENSDMUERR also vanishes. This exploratory cut emphasizes the redshift-dependent term. A zero may encode missing information. No claim is made about foreground coverage or magnification. events.csv keeps the original order of all 2,884 rows. unchanged.csv stores the selected covariance upper triangle including its diagonal in NumPy row order.
3. Write S for that block, D for diag(MUERR²), and L for diag[(0.055 zHD)²]. If S is the sum of independent statistical variance D − fL and a separate positive semidefinite remainder, then R = S − D + fL must be positive semidefinite. The smallest admissible f equals minus the smallest eigenvalue of L^(−1/2) (S − D) L^(−1/2). This tests a **common fraction** under a specified model. Off-diagonal statistical terms or other changes in independent variance could alter its interpretation.
4. Count eigenvalues of R below −10⁻⁸ mag². The formal threshold f = 1.000007 differs slightly from one at numerical precision. Even decreasing every MUERR and increasing every zHD by 0.000005, half their tabulated last digit, gives f = 0.999562. Across 100 random permutations of redshifts, 80–98 negative eigenvalues remain at f = 1. This checks row alignment. It carries no formal significance level. At zHD cuts 0.1, 0.2, 0.3 and 0.5 the diagonal counts are 87/406, 87/206, 87/186 and 66/127.

## Reconstructing the change

The direct test uses no external covariance components. The following separate reconstruction assumes the [external weights and key matching](https://skydex.org/pantheon-plus-repeat-variance/followups/unite-external-weights.md) tested previously. Subtract the mapped duplicate and three velocity matrices, each with unit weight. external.csv reports counts. Treat what remains as independent variances plus a low-rank background.

For disjoint row groups g, a, b, predict the background in g by C[g,b] pinv(C[a,b]) C[a,g]. If a and b span the shared factor space, this recovers the within-group diagonal without using within-group entries. Split three ways with each of three seeds. Retain singular values above 10⁻⁸ mag². All nine splits retain 44 modes. The largest absolute off-diagonal residual on withheld pairs is 2.47 × 10⁻⁹ mag² versus 1.01 × 10⁻⁶ when keeping 43 modes in the first split series. See folds.csv.

The inferred independent diagonal minus MUERR² plus L gives the effective replacement in events.csv, in mag². fold_range gives the range across seeds. For the 206 unchanged rows its absolute value stays below 7.21 × 10⁻⁹ mag². All 1,509 nonzero LENSDMUERR values agree in quadrature to within 5.1 × 10⁻⁸ mag². Among 282 other rows with nonzero shifts and zero LENSDMUERR, 278 have inferred replacements above 10⁻⁷ mag². These effective variances could include other diagonal changes. The metadata column alone does not reproduce the reconstruction.

## Cosmology and prediction

profiles.csv uses unanchored flat ΛCDM with matter and a cosmological constant. Integrate to zHD by 32-point Gauss–Legendre quadrature and multiply by 1 + zHEL. Profile out a free additive magnitude by projection in Cholesky-whitened coordinates. Tabulate Ωm from 0.240 to 0.380 in steps of 0.001. Fit a quartic to the five points centered on the lowest grid point and quote local curvature errors. No Hubble constant is inferred.

The released fit and three restoration tests use the public distance file. Add L only for the 206 rows, all SNLS rows or all zero shifts, respectively. The pre-delensing tests use the higher precision metadata distances before and after delensing and undo the diagonal update for all 2,884 rows. The metadata-only alternative substitutes LENSDMUERR² for the inferred replacement in this reversal.

For chains.csv take the maximum of post minus prior in each Nautilus chain. Add log[(1ᵀ C⁻¹ 1)/(2π)] to the corresponding profiled minimum per the [released likelihood](https://github.com/RyanCamo/Unite/blob/432f1dfd0338c714440b4dd3ee2d799de1e35988/3_DATA_AND_LIKELIHOOD/SN-Unite_likelihood.py). Both absolute discrepancies are below 0.004. This aggregate check does not uniquely determine individual variances.

For a separate predictive comparison, linearize the matter-density dependence around 0.31, with 0.29 and 0.33 as checks. Marginalize over that slope and the intercept with flat priors. For precision W, design X and residual r, set P = W − WX (XᵀWX)⁻¹ XᵀW. The conditional covariance for the selected rows t is V = (P[t,t])⁻¹ and their residual is V (Pr)[t]. predict.py independently verifies these expressions by fitting only the other 2,678 entries and propagating parameter uncertainty. This conditions on published processing and is an exploratory comparison within the release.

Whiten by V and diagonalize the whitened L. For each eigenvalue e and squared whitened residual y in prediction.csv, the change in −2 log predictive density is log(1+e) + y/(1+e) − y. At 0.31, the quadratic form drops from 210.83 to 198.82 and the log determinant rises by 10.60. The net change of −1.41 offers little discrimination. Comparing raw χ² alone would overstate the gain.

## Sources and illustration

[Camilleri et al.](https://arxiv.org/abs/2609.05053v2) §§4.7, 4.9 and 7.1 describe the lensing model and fixed-covariance improvement. See also the [BBC configuration](https://github.com/RyanCamo/Unite/blob/432f1dfd0338c714440b4dd3ee2d799de1e35988/base_files/bbc/BBC_Unite_BEAMS.input#L25) and [Shah et al.](https://arxiv.org/abs/2406.05047) for the DES analysis. The parent and three earlier follow-ups were reviewed. A targeted search of arXiv, Zenodo, Skydex and the release issue tracker did not identify this zero-shift matrix check. Priority remains open.

The optional finder chart uses NASA/ESA/CSA JWST NIRCam [JADES DR2 GOODS-S deep](https://archive.stsci.edu/hlsp/jades) science mosaics at MAST. mosaic.py extracts a common 1,024-pixel square via HTTP byte ranges. jades.csv gives URLs and SHA-256 digests of the extracted big-endian float32 pixels. F444W, F200W and F115W map to red, green and blue, with median subtraction, one-pixel Gaussian smoothing and an asinh stretch. positions.csv supplies the Unite sky coordinates. North is up, east left. The image postdates both events and enters no calculation.
