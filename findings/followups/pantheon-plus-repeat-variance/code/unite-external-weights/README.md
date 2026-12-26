# External covariance files in the Unite supernova release

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Reproduction

From this folder, with Python 3.12 and the following packages, the first command checks derived tables and reproduces the figure offline. The second fetches source inputs, reruns reader tests and refits the 2,884 distances, overwriting results. Run the first command again for a fresh figure.

```bash
python3 -m pip install numpy==2.3.5 pandas==2.2.3 scipy==1.17.0 matplotlib==3.10.8
python3 replay.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B analyse.py
```

The manifest pins all 23 inputs by URL and SHA256, including source snapshots and two zipped community row maps. Budget 181 MB for data plus working memory for dense arrays. Check `snanatests.py` before running. It uses six functions and a parameter parsing block from two hash-checked public SNANA snapshots. It runs isolated Python tests, without the full SNANA or Pippin pipeline. Pandas 2.2 retains a keyword those upstream functions use. Inputs already in `input/` are verified and reused. The initial question in `initial.md` predates the reconstruction. The scale and identifier tests are exploratory. All indices are zero based and all covariances are in mag².

## What scale should act on a file?

[Unite's configuration](https://github.com/RyanCamo/Unite/blob/432f1dfd0338c714440b4dd3ee2d799de1e35988/PIPPIN_files/Unite_analysis.yml#L1460-L1496) specifies these external covariance matrices in the unbinned analysis.

| Symbol | Label | Scale | File under base_files |
|---|---|---:|---|
| D | DUP_SIGINT | 1.0 | duplicate_cid_cov/Unite_duplicate_cid.cov |
| E | VPEC_2MRS_DIAG | 0.7 | VPEC/mucovsys_vpec_unite_2MRS_STAT.cov |
| F | VPEC_DARCY_DIAG | 0.7 | VPEC/mucovsys_vpec_unite_2M++ILOS_STAT.cov |
| L | VPEC_DARCY_OFFDIAG | 0.7 | VPEC/mucovsys_vpec_unite_2M++ILOS_OFFDIAG.cov |

[SNANA in July](https://github.com/RickKessler/SNANA/blob/64a1cefb9bd7b32812f88b610daa68c883f6fc91/util/create_covariance.py#L494-L500) and [December](https://github.com/RickKessler/SNANA/blob/f5a8d5783b76bd9d4a4de81fbd32b6f1804990e1/util/create_covariance.py#L517-L523) explicitly describe a squared multiplier. Hence the literal prediction for a 0.7 amplitude is 0.49 times the covariance in the file. In the July source, lines 2711–2720 store the scale in muopt_scales. Lines 1452–1464 load the matrix without using that entry. Lines 1561–1585 add it with the separate COVOPT scale. The December revision follows the same path. Earlier snapshots e1b67c29 and 9cf6beb7 pass the scale to the reader but assign MU_COV unchanged.

[Pippin](https://github.com/dessn/Pippin/blob/ac597e6600ae0348f29828104645123135536dde/pippin/create_cov.py#L196-L237) forwards EXTRA_COVS. It supports EXTRA_OPTS, absent from this analysis file. SUBTRACT_VPEC is false. Neither the VPEC group nor the default ALL group has another multiplier. These source files cannot establish the precise software environment, command line, private overrides or any pre-scaling during matrix creation.

In `software.csv`, a toy external file containing 0.004 with scales 0, 0.7, 1 and 2 gives 0.004 in both snapshots. Independently setting the global COVOPT multiplier to 0.7 gives 0.00196 for every file scale. This positive control localizes the discrepancy to the file-specific parameter. Repeating the test with a unit-scale file is essential before comparing a patched pipeline to prior releases.

## Extracting the term from a sum of covariances

Invert the symmetric precision array in Unite_COSMO_covtot_inv_000.npz to obtain C. Verify ordering against metadata and map four matrices in the manner of the published reader. Of 2,884 distances, 1,547 have no nonzero entries in any mapped input. Shuffle these into disjoint sets A and B of 774 and 773. Call the remaining 1,337 rows T. Only cross-block entries enter the model for the common background.

If the common contribution is S = X Xᵀ and both X_A and X_B have full column rank, S_TT = C_TB (C_AB)⁺ C_AT. The identity follows by canceling the left and right factors of X in the pseudoinverse. Distinct sets exclude all independent statistical variances. The rank cutoff 10⁻⁸ retains 44 singular values, with values 4.10×10⁻⁸ and 1.60×10⁻¹⁰ at the boundary. Symmetrize the estimate and subtract it from C_TT. Differences at the 10⁻⁹ scale describe numerical reconstruction accuracy within one matrix. Extra correlations confined to T would escape the background model.

For velocity-only entries `weights.csv` gives slope xy/xx = 0.999999949 through the origin. Here x is D + L and y is the background-subtracted entry. Of 893,116 distinct off-diagonal entries, 423,344 contain only L, 83 only D, 93 both and 469,596 neither. The largest absolute deviation from D + L is 2.71×10⁻⁹ or less. The rank and partition controls are in `splits.csv`. Shuffling velocities 100 times gives absolute slopes below 0.006. These entries share rows and do not represent independent sky observations.

For 612 affected rows with zHD below 0.1 and LENSDMUERR zero, regress diag(C − S) − MUERR² + (0.055 zHD)² on E and F jointly through the origin. This restores the baseline lens dispersion removed in the release convention ([Camilleri et al. §4.9](https://arxiv.org/abs/2609.05053)). The coefficients are 1.000000 and 0.9999999. `diagonal.csv` permits changes to this model. The main off-diagonal result requires no lens model.

## A separate missed pair

Of 180 unique duplicate pairs, 177 have both full (CID, IDSURVEY) keys in this release. The [reader](https://github.com/RickKessler/SNANA/blob/64a1cefb9bd7b32812f88b610daa68c883f6fc91/util/create_covariance.py#L1368-L1383) retains two underscore-delimited parts of the data key. It matches 176. Rows 15 and 16, 2005df and 2005df_ANU from survey 50, share a [source entry](https://github.com/RyanCamo/Unite/blob/432f1dfd0338c714440b4dd3ee2d799de1e35988/base_files/duplicate_cid_cov/Unite_duplicate_cid.cov#L356-L359) of 0.00732887239. The second lookup becomes 2005df_ANU, losing the survey suffix.

Exclude both rows from A and B and repeat the reconstruction. The observed 0.004470832196 agrees with the predicted background 0.004470832207 to within 1.4×10⁻¹¹ across three splits. Both reader snapshots yield zero for the extra entry. Removing the internal underscore in both data and file identifiers restores 0.00732887239. See `alias.csv` and `reader.csv`. A production regression test should match typed (CID, IDSURVEY) tuples directly and report unmatched keys. Only this one pair is implicated.

## Is rescaling justified?

[Brout et al. §3.1.3](https://arxiv.org/abs/2202.04077) and [Popovic et al. §7.6](https://arxiv.org/abs/2511.07517) describe the quadratic combination of velocity models. [Camilleri et al. Table 4](https://arxiv.org/abs/2609.05053) lists both alternatives. They do not establish the normalization of the inputs archived by Unite. Two other reductions allow a partial check.

* For [DES-Dovekie](https://github.com/bap37/DES-SN5YR/tree/8946dca444d73f65e1fb59cfee9bd3f406eb30b0/4_DISTANCES_COVMAT), invert the VPEC and STATONLY precision arrays separately and subtract. Both have 1,642 rows matching the distance file. Join 1,418 unique CID and survey pairs, verifying zHD. Within 10⁻⁷, 30,031 of 30,162 shared nonzero L entries agree at unit scale and zero agree at 0.49.
* For [Pantheon+](https://github.com/PantheonPlusSH0ES/DataRelease/tree/82af1443540fa9e046c317545c9b93cbbad573f8), subtract STATONLY from 122221_VPEC. Require a unique match within five arcseconds and five days in the same survey, zHD agreement within 10⁻⁶, and exclude Pantheon+ calibrators. Across 1,107 rows, 320,492 of 337,015 nonzero terms match L in published order. Two unofficial [row mappings](https://github.com/PantheonPlusSH0ES/DataRelease/issues/17) raise this count to 330,657 and 335,900. Zero match 0.49 L.

The surveys share observations and modeling. Cross-release agreement leaves pre-weighting or inherited implementation behavior possible. The decisive test requires regenerating the map files from unweighted velocity realizations and comparing them to the archived inputs.

## Consequences for distances

Use 48-point Gauss–Legendre integration of 1/H(z) to zHD with the heliocentric luminosity prefactor. Fit flat ΛCDM and flat constant-w cosmology, neglecting radiation and profiling a free magnitude intercept analytically. Whiten with a Cholesky factor of the full selected covariance. Errors use the inverse local curvature with no external priors. In `fits.csv`, the counterfactual called documented replaces C by C − 0.51(E + F + L). Other entries stay fixed. Compare parameter shifts within each model. Differences in χ² across assumed covariances do not include the log determinant and cannot rank those covariances. These unanchored fits do not constrain H₀.

Take differences against the first observation in each repeated group within five arcseconds and five peak days with equal zHD and zHEL. Use the full projected covariance for all 144 contrasts. The column full_repeat_chi2 always refers to all contrasts, including on rows reporting redshift-cut cosmology fits. With the maps removed altogether χ² only rises to 38.88. Random host motion is a separate issue. For 100 of 176 matched duplicate pairs the duplicate covariance alone is smaller than the product of the two printed MUERR_VPEC values. Adding this product to within-event off-diagonals gives χ² = 98.96, but could double count shared noise. None of these sensitivity cases constitutes an endorsed replacement likelihood.

## Prior work and scope

On 2026-12-24 we reviewed the [parent finding](https://skydex.org/pantheon-plus-repeat-variance) and the earlier Unite follow-up, the release and pipeline repositories, and searches in arXiv, OpenAlex and Zenodo combining Unite with Dovekie, covariance, peculiar velocities, SNANA and scale, plus EXTRA_COVS. [SNANA issue 1583](https://github.com/RickKessler/SNANA/issues/1583) concerns MUOPT_SCALES and the distance-difference pathway. The separate external-file test above remains necessary. We also checked arXiv:2611.13829, 2611.37391 and 2612.06929. We found no earlier report of these numerical tests in that search. It cannot establish priority or what was already known within a collaboration.
