# Testing a luminous lens against Arawnisia’s image and colours

## What is new here

Arawnisia is a known event, GaiaDR4-ULENS-0263, source 1863548552693642496. The lens mass is disputed. The point of this follow-up is to require a proposed luminous lens to explain the apparent motion, parallax **and changing shape** of the same unresolved source, then check its implied colour and two independent ground or space data sets. All quantities below are conditional on the model.

The example at 50% unmagnified source light implies θE = 1.67 mas, πE = 0.179, πS = 0.100 mas and πL = 0.399 mas. Substituting into M = θE / (8.144 πE) gives about 1.15 solar masses. This calculation describes one viable geometry. A mass measurement would require stronger evidence for the model. The photometry and colour test do not fit stellar interiors, extinction, metallicity or an absolute mass–luminosity relation. A separate moving star can still account for the observed centroid and image changes. An unseen lens could be present in that case.

## Reproduction

From any directory run the specified check.py with Python 3, NumPy, pandas and SciPy. It scores all 64 stored lens solutions, refits the joint minima at three example fractions, scores the 16 moving alternatives, and redoes the colour, astrometric, infrared and prediction calculations. Run figures.py with Matplotlib and Pillow to rebuild the plates.

For all fits in a disposable copy, use the following commands in this folder. They overwrite output tables. The independent compact verification needs none of these preparatory steps.

```sh
export OPENBLAS_NUM_THREADS=1
python3 search.py --full
python3 published.py
python3 jackknife.py
python3 check.py --write
python3 figures.py
```

Tested with NumPy 2.3.5, SciPy 1.17.0, pandas 2.2.3, Astropy 7.2.4, Matplotlib 3.10.8 and Pillow 13.0.0. Scores can vary slightly with optimizer and library version. Local minima are possible.

To rebuild the observational tables, use a scratch checkout of Skydex including this follow-up, the parent analysis, and siblings arawnisia-narrowing-image, arawnisia-moving-blend and arawnisia-two-epochs. Keep the attached files in place because the scripts read the input tables on import. In a separate empty data directory run the last sibling’s fetch.py and stamps.py as described in its README. This supplies SDSS frames, the Gaia DR4 cone and the extracted stamps. From this folder, before the fit commands, run

```sh
python3 rebuild.py /path/to/skydex /path/to/data
```

Rebuild uses Astropy and Requests, the public Gaia DR3 query in rebuild.py and the published extractions in those siblings. Their scripts and manifests give the upstream archive URLs, hashes, epoch selections and detector cuts. The public responses may change. In particular, VizieR metadata and catalogue row order can change. Verification here used the archived responses. No private survey products were used.

## Comparison with published predictions

The two Gaia-band ratios of blend flux to source flux from [Wicker et al., Table 4](https://doi.org/10.1051/0004-6361/202662676) are 0.70 and 1.10. The corresponding baseline source fractions 1/(1+ratio) are 0.5882 and 0.4762. Their photometric forecasting work also lists lens masses below one solar mass for each of the adopted prior sets in Table 7. published.csv records the central values, with m1 through m4 in the order of that table. The four mass forecasts are context only.

In published.py I re-fit our Gaia DR4 and ZTF data at each central fraction, allowing both impact parameter signs. The sign labels are internal to our convention. I do not identify them with the authors’ sign branches. Only the brightness ratios carry over. The photometric inputs overlap. This tests the implications for the image shape. In refits.csv the better luminous solution at each fraction gives a joint score of 1443.86 or 1443.68 and a projected separation of 48.92 or 48.38 mas at year 2026.98. The models predict 1.86 or 1.98 mag for the lens BP−RP. Their similar separations are conditional. The moving model at half source light predicts 50.86 mas. Resolution alone may fail to distinguish them.

## Geometry and scores

* gaia_g.csv, gaia_al.csv and ztf.csv reproduce the G, astrometric and ZTF tables in [the previous centroid study](https://github.com/macrogrants/skydex/pull/3790). Times are days since JD 2455197.5. Coordinates are east and north. The geocentric basis s is the projected displacement r(T) + v(T)(t − T) − r(t), with Earth barycentric position in au, T = 3518.2 days. The fitted direction vector e = (πE,E, πE,N) / πE uses the lens-minus-source convention. The source-minus-lens separation in units of θE is

  D = −[(t − t₀)e / tE + u₀(−eN, eE) + πE s].

  The minus sign makes the relative annual term negative for a nearer lens in this parallax-factor convention. The along-scan direction is j = (sin ψ, cos ψ). Let R = D·D, z = j·D, A = (R+2)/√[R(R+4)], F = 1 + f(A−1) and q = fA/F. Here f is the baseline G source fraction. Gaia at L2 and NEOWISE are treated as geocentric for the light curve. We use the measured Gaia parallax factor for the baseline positions.

* In the bright-lens model the unmagnified centre of light has parallax πS + (1−f)θEπE. The astrometric perturbation relative to it is θE z [q(1 + 1/(R+2)) − f], following [Kaczmarek et al., equations 7–10](https://arxiv.org/abs/2612.06217). Require θE positive and πS nonnegative. Source parallax hitting zero flags tension with this simple model. At f = 0.13, relaxing the bound gives a preferred −0.62 mas. It is unsound to interpret that unconstrained fit physically.
* The variance in positions of the two lensed images and lens light projected onto a scan is

  V = θE² z² [q(1−q)(1 + 1/(R+2))² + q(R+4)/(R(R+2)²)].

  The two image positions relative to the lens are θE D [1 ± √(1 + 4/R)] / 2. They carry fractions q(1 ± 1/A)/2. The first variance term describes separation of lens light from the image centroid. The second is the internal variance of the two images. We approximate the change in fitted profile width by 1.25 V / 58.932² detector samples, using mas for θE. This is an empirical small-separation approximation to an instrumental fit.
* An alternative deliberately sets the detectable astrometric deflection to zero while keeping photometric magnification. Its extra light belongs to an independently moving star. Replace θE D with a free source-minus-neighbour displacement b + μ(t−t₀)/365.25 in mas. The centroid perturbation is its projected value times q−f. The projected variance is the square of that projected displacement times q(1−q). This diagnostic has more freedom and no differential parallax. It cannot identify the lens. The fit retains the same five baseline astrometric terms and scan harmonics.
* Photometry uses the previous fractional G scatter floor, ZTF uncertainties with 0.016 mag added in quadrature, separate ZTF band baselines and fractions, and soft L1 loss. The G baseline is a fitted multiplier of its off-event median. ZTF fractions can exceed one up to 1.3 to allow for baseline errors. Positions use formal errors inflated by the square root of reduced χ² outside 2.2 initial timescales if above unity. Project out position, proper motion and harmonics of order three and five by weighted least squares. Search 16 fixed G fractions from 0.13 to 0.95 and both signs of the impact parameter. Use six initial light-curve geometries per sign, allowing 20–1500 days, and retain the lowest score reached. For the unrelated star initialize from both width-free and joint fits with each velocity sign.

The score sums the robust photometric loss, weighted astrometric squared residuals, and the width coefficient discrepancy weighted by the inverse covariance across 71 references. This is an exploratory measure of fit. Observations recur across channels, including Gaia widths and centroids from common scans. The score has no calibrated likelihood-ratio interpretation. The two illustrative models score 1443.66 and 1444.27. Their order is unstable. The grid is sparse, the favoured moving example is on its lower edge, and no prior odds or formal confidence intervals are inferred.

## Image response and checks

* scans.csv uses the earlier quality-selected 94 Gaia visits more than 200 days before the ZTF peak at day 3524.7613. Use the prior detector-corrected Moffat scale, subtract the contemporaneous median of baseline-centred references, and regress on (1, sin 2ψ, cos 2ψ) and the same three terms times [(t−3524.7613)/1461]². Use five robust reweightings with Cauchy weights at 2.5 robust scales. Project model widths with the final weights of the observed data. The three time coefficients summarize angle-averaged and directional changes over four years. In width_controls.csv each of the 47 calibration stars is excluded from its own epoch reference. The other 24 stars were excluded from calibration.
* calibration.csv uses the earlier eight reference stars injected with 11% secondary light. For closing pairs with 20, 30, 40, 50 and 60 mas separation four years before peak, median gains in fitted width per unit positional variance are 1.31, 1.29, 1.27, 1.22 and 1.17. Stationary pairs give much smaller trends. exact_injections.csv also perturbs five reference stars’ profiles from the previous centroid study. Some references overlap the calibration set. Add the flux-conserving Moffat components of each fitted model centred about the original photocentre and keep the reference residual. Refit each CCD profile, correcting for pixel phase. Use both detector signs. Over 100 model, star and sign combinations the recovered angle-average divided by the approximate prediction ranges from 0.922 to 1.073. These tests omit Gaia window truncation, wavelength-dependent response, altered photon noise, higher multiplicity and nonlinear centroid bias.
* solutions.csv labels fits excluding widths as blind. We knew the earlier image result and used this fit to assess consistency. Width columns B0, Bs and Bc use thousandths of a sample. stress.csv tests alternate position cuts, harmonic drift, no harmonics, ±0.05 mas parallax offsets, half weight in the residuals for ZTF or widths, response factors 1.0 and 1.5, and changes to the source parallax floor. Each restarts from the standard solutions. moving.csv gives the comparison solutions. predictions.csv uses the corresponding best fits and epochs.csv for linear extrapolations with the annual term included only for a luminous lens.
* deletions.csv holds 56 local refits dropping groups separated by gaps above three days across Gaia observations. Remove ZTF points in those intervals too, with 0.1-day padding. Refit the width projection, retaining the same comparison covariance and the selected model branches. Score differences vary from −3.91 to +3.07. The narrow ranges in predicted separations reflect deletion sensitivity only. Model choice and calibration dominate the uncertainty.

## Additional observations

* colours.csv extracts Gaia G, BP and RP magnitudes from Farouk Elghamry’s parent bundle. On the 111 complete epochs normalize fluxes at the pre-event median magnitude. Regress BP and RP fluxes separately on G excess with a free intercept and robust weights. Dividing slopes by intercepts gives source fraction ratios to G of 0.812 and 1.064. Thus the residual light has BP−RP = baseline colour − 2.5 log₁₀[(1−0.812f)/(1−1.064f)]. At f = 0.95 this would give negative residual RP flux. Leave such colours blank. colour_variants.csv tests daily medians, separate event wings, dropping a gross blue outlier, and removing scans within about 26 degrees of the nearby-star axis. For the latter match position angles within 0.05 d. dr3.csv documents the neighbours. The central estimate uses the full robust fit.
* field.csv uses 2,113 local entries from the 5,708-source Gaia DR4 cone in [the SDSS and UKIRT study](https://github.com/macrogrants/skydex/pull/3802), restricting RUWE below 1.4, G to 16–20.5, measured parallax to 0.08–0.68 mas and requiring colour. spectral.csv compares each predicted lens with stars within 0.4 mag and 0.10 mas. The ranges at the ends of the grid can meet those sample boundaries. Deletion checks remove one of 55 colour groups. Field stars span different extinction and evolutionary states. Faint BP incompleteness, source variability or neighbouring light can bias this descriptive comparison.
* sloan.csv uses 20 September 2003 SDSS run 4114 centroids relative to Gaia predictions. Use the previous single-source fit plus the two known neighbours for the target. Correct g minus i pixel positions in east and north with a robust local plane and BP−RP term, leaving each star out in turn. Require normalized fit RMS under 0.08 in both bands for controls. The target offset is (−18, −10) mas with scatter (16, 20) across 179 controls. The predicted offsets multiply lens-minus-source position by the ZTF i minus g source fraction difference. Filter responses, atmospheric refraction and apertures differ. This approximate check has limited discriminating power.
* wise.csv uses the earlier NEOWISE groups. infrared.csv compares brightening relative to the median over 300 days from peak against the maximum 2.5 log₁₀ A for a constant positive blend. Use controls within 20 days of the two relevant visits. Blending and variability matter at this resolution. The W1 excess of 0.042 mag in the f = 0.89 example is modest.

## Figures, references and scope

The animation uses a 30″ SDSS field registered north up and east left with i, r and g mapped to red, green and blue. The right panel shows separate Gaia CCD strips at fixed asinh stretch with missing rows dark. They do not constitute a two-dimensional image. event_scans.csv and field_pixels.csv hold the inputs. The plot displays fluxes below 2.05 times baseline and highlights medians within one day. A single extreme blue point falls outside the displayed range. Approximate dates use the Gaia time origin. The comparison figure uses the pre-width fits above and joint fits below.

The [Gaia microlensing team](https://doi.org/10.1051/0004-6361/202663049) and Kaczmarek et al. identified the candidate and discussed luminosity and blending. [Varun Mathur, §5.4](https://doi.org/10.5281/zenodo.25104126) reports a low-source-fraction mode and a luminous alternative. These are separate reductions, with different photometric and astrometric models. The parent’s static-blend work and the three earlier Skydex follow-ups supplied the starting data. Our step here is the joint image-moment consistency test, colour decomposition and comparison against independent observations.

On 25 December 2026 the checks included the parent, follow-ups through #3802 and the prior archive search. SIMBAD links Gaia 19dae, AT 2019lje and ZTF19aavnrqt. OpenAlex searches for the aliases located [Rodriguez et al.](https://arxiv.org/html/2112.07684v1) and [Wicker et al.](https://arxiv.org/html/2611.24561v1). I checked both full texts. The former explicitly identifies ZTF19aavnrqt with Gaia19dae and AT 2019lje, and presents multiple photometric solutions. Wicker et al. include Gaia19dae in their forecast study and give intermediate blend ratios and low lens masses. These ideas predate this follow-up. The original candidate paper also mentions follow-on work in preparation. Search coverage for alternate names in arXiv, Zenodo, Crossref and new Skydex activity was incomplete. No first-discovery claim.

Credits to the Gaia mission, ESA and DPAC, the Zwicky Transient Facility, NASA/IPAC IRSA, NEOWISE, SDSS and participating institutions, and CDS VizieR and SIMBAD. The scripts reuse the earlier Skydex reductions and routines for the same target.
