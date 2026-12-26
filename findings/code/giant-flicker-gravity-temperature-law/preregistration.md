# Frozen plans, in the order they were written

The text below is unchanged. Names such as frozen2.json refer to the blocks of frozen_constants.json; short script names refer to working scripts.
What happened to each rule is in test_outcomes.csv.

## Data lock (written before any science column of any set was looked at beyond one format check file)
UTC: 2026-12-24T22:17:08Z
Question: can the absolute magnitude (hence distance) of a luminous red giant be written as a short formula of
catalogue numbers in Gaia DR4 that do not depend on distance: photometric scatter (from phot_*_mean_flux_over_error and
phot_*_n_obs), colour, metallicity?
Target: M_W = W + 5 log10(plx - bias) - 10, W = G - 1.9 (BP-RP) (reddening-free magnitude); quality = scatter in magnitudes / distance %.
Source: GaiaSourceWithRv parquet files, DR4.
Sets
- A  Milky Way giants with parallax S/N > 12. Split by source_id: hash (source_id//32 mod 10) in 0..6 = TRAIN, 7..9 = MW-HOLD (opened once after freeze).
- B  nearby non-giant stars: only used to map the instrument noise against magnitude.
- L, S  Large and Small Magellanic Cloud members (known distances 49.59 and 62.44 kpc). LOCKED until freeze.
- GC globular clusters with independent distances (Baumgardt & Vasiliev 2021). Not downloaded until freeze.
- H  other faint halo giants: LOCKED until freeze.
Rules: formula, constants, noise map and cuts are frozen in 01_freeze.md before L, S, GC, MW-HOLD are opened.
Rivals (all refitted on TRAIN, and also in published form where one exists): power law in amplitude; amplitude + colour plane;
colour-metallicity polynomial without amplitude; 2nd-degree polynomial in all inputs; gradient-boosted trees (ceiling);
Gaia's own distance (distance_gspphot); published amplitude-luminosity scalings (Huber+2011, Yu+2020) and
period-luminosity-amplitude method (Hey+2023: 15%).

## Freeze (written before MW-HOLD, LMC, SMC, globular clusters or halo stars were opened)
LAW, found by PySR on 5,000 TRAIN stars drawn flat in log flicker (run c/ls/seed 3, complexity 10; the 1/s sibling came from three runs),
constants refitted on all TRAIN stars (frozen.json):
    M_W = M0 - c (B - k / sqrt(s))      M_W = absolute G - 1.9 (BP-RP);  equivalently M_G = M0 + c (1.9 - B + k/sqrt(s))
  c = BP-RP minus 1.25 E(B-V);  s = flicker in mmag = sqrt(S^2 - f(G)^2), S = 1085.736 sqrt(phot_g_n_obs)/phot_g_mean_flux_over_error,
  f(G) = median S of non-variable dwarfs at the same G (frozen.json).
Domain: 1.7 < c < 5, 4 < s < 150 mmag, S^2 - f^2 > f^2 for the test sets (0.5 f^2 for Milky Way), RUWE < 1.4, ipd_frac_multi_peak < 3.
Finding made on TRAIN before the freeze: Gaia's own c0, [M/H], Teff, logg from ap_xp contain the parallax, so they are not used as inputs.
Metal-poor stars ([M/H] < -1.2) are expected 0.1-0.3 mag brighter than the law.
Test sets
 MW-HOLD: same cuts as TRAIN.
 LMC: r < 8 deg, E(B-V) = 0.076, modulus 18.477 (Pietrzynski+2019). SMC: r < 4 deg, E(B-V) = 0.036, modulus 18.977 (Graczyk+2020).
   (reddenings: Skowron+2021 mean E(V-I) / 1.318). Carbon stars flagged by the DR4 LPV catalogue are removed; also reported with them.
 GC: Baumgardt & Vasiliev (2021) distances, clusters with E(B-V) < 0.3 (SFD x 0.86), stars 0.5' to 12' from the centre, proper motion within 0.6 mas/yr.
Pass rules
 1 MW-HOLD: clipped rms below every rival with 4 or fewer constants, and within 5% of the 6-constant polynomial.
 2 Median distance-modulus offset below 0.15 mag in the LMC and 0.20 in the SMC.
 3 rms error about the true modulus below every rival with 4 or fewer constants in both Clouds.
 4 rms error below Gaia's own distance_gspphot in both Clouds.
 5 Globular clusters with [Fe/H] > -1.0: median offset below 0.20 mag. All others reported against [Fe/H].
 6 Secondary: the law's distances should show the LMC tilt (north-east side nearer).
Exploratory: DR4 period-Wesenheit relation as rival; map of distant halo giants.

## Round 2 freeze
History (to be disclosed): round 1 (absolute magnitude from flicker and colour, 01_freeze.md) passed MW-HOLD but FAILED the LMC (-0.59 mag) and SMC (-0.77 mag).
Diagnosis on Milky Way stars: residual follows age (height above the plane). Matching to APOKASC-3 (Kepler seismology + APOGEE) showed why: flicker follows gravity and temperature.
Round 2 question: flicker s (mmag, defined as in 01_freeze.md) of a red giant from its surface gravity and temperature.
PySR (log space, seed 1, complexity 7) on 1,566 Kepler giants with numax 0.4-12 uHz returned log s = 0.658 - 0.471 (log numax + 10 log(T/4400)).
Refit with free exponents: s ~ g^(-0.497 +- 0.013) T^(-4.10 +- 0.20). Round values 1/2 and 4 give the same error, so the frozen LAW has ONE constant:
    log10 s = 0.3818 - 0.5 (logg - 1.5) - 4 log10(Teff/4400)        i.e.  s * sqrt(g) * Teff^4 = constant
Rivals and constants: frozen2.json (all fitted on the same Kepler stars). numax = 3076 g/gsun sqrt(5772/T) converts between g and numax.
Test sets (Gaia flicker of LMC/SMC stars was opened in round 1, but never next to any spectroscopic gravity or temperature; K2 and APOGEE tables not opened):
 K2: APO-K2 (Schonhut-Stasik+2024), seismic numax < 12 uHz, APOGEE Teff.
 APOGEE DR17 calibrated Teff, logg: MWF = Milky Way field outside the Kepler field; LMC; SMC; POOR = [Fe/H] < -1 Milky Way stars.
Cuts: RUWE < 1.4, ipd_frac_multi_peak < 3, 8 < G < 17, S/N > 50, no STAR_BAD (AFlag bit 23), velocity scatter < 1 km/s, no DR4 carbon star, 3500 < Teff < 5000,
 numax < 12 uHz and > 0.2 uHz; detection cut that does NOT use the measured flicker: flicker expected from the numax-only power law > 0.7 f(G). Undetected flicker set to 0.3 f(G).
Pass rules
 1 K2: |median log ratio| < 0.04 dex and clipped rms (0.4 dex) below every rival with 4 or fewer constants.
 2 MWF: |median| < 0.05 dex, clipped rms below every rival with 4 or fewer constants.
 3 LMC and SMC: |median| < 0.08 dex each; clipped rms below every rival with 4 or fewer constants in both.
 4 POOR: |median| < 0.10 dex.
 5 Free refit of the two exponents on MWF agrees with 1/2 (within 0.05) and 4 (within 0.6).
(rivals that need a mass are tested in K2 only)

## Round 3 freeze
Round 2 (02_freeze_round2.md): passed K2 (rule 1) and the Milky Way field (rule 2), POOR (rule 4, 0.099 dex);
FAILED LMC +0.220 and SMC +0.229 dex (rule 3) and the free exponent of gravity (rule 5: 0.68 instead of 0.50+-0.05).
Reason found: the training stars all had numax > 1 uHz (a mass was required); below about 1 uHz the flicker rises above the law, in Kepler seismology too.
Round 3 LAW, trained only on 2,369 Kepler giants with seismic numax 0.2-12 uHz (no mass needed), two constants:
    s = K / ( sqrt(g) T^4 ) * [ 1 + (g1/g)^2 ],  log K' = 0.379 at logg 1.5 and 4400 K, log g1 = 1.5 - 1.087 = 0.413
The take-off factor was chosen among eight written by hand, after PySR (sr3.py) showed a steep rise at low gravity in two runs. Free exponents: see frozen3.json (0.36, 4.13, 1.36).
Fresh test: SDSS DR20 ASPCAP stars marked release = sdss5 whose position is not within 0.8" of any APOGEE DR17 star of round 2. Not looked at before this freeze.
DR20 scale is tied to seismology on Kepler stars only: logg_seis - 1.5 = c0 + c1 (logg - 1.5) + c2 [Fe/H] (cal dr20), Teff + 104 K.
Same cuts as round 2 (S/N > 50, velocity scatter < 1 km/s or missing, not flag_bad), detection cut from the gravity-only power law: expected flicker > 0.7 f(G); numax 0.2-12 uHz.
Pass rules
 1 |median log ratio| < 0.05 dex in the Milky Way, < 0.08 dex in the LMC and in the SMC.
 2 clipped rms below every rival with 4 or fewer constants in all three galaxies.
 3 In the LMC and SMC every numax bin (0.3, 0.45, 0.7, 1, 1.5, 2.2, 3.5) with more than 50 stars has |median| < 0.10 dex.
Honest limit: the Clouds were seen in round 2 (other stars, same regime), so this is a test on new stars, not on an unseen regime.

## Round 3b, written before the geometric gravities were computed
Status: round 3 rule 1 and 2 pass in the Milky Way (30,952 new DR20 stars, median -0.023 dex). No unused DR20 stars exist in the Clouds, so rules 1-3 could not be tested there on new stars.
Re-test on the round 2 stars: DR17 gravities LMC -0.090, SMC -0.010 dex; DR20 gravities LMC -0.281, SMC -0.109. The two spectroscopic scales disagree, so spectroscopic gravity decides the answer.
Independent gravity: known distance (18.477, 18.977) + 2MASS Ks + Teff (DR17): log g = 4.438 + log M + 4 log(T/5772) + 0.4 (Mbol - 4.74),
Mbol = Ks - 0.3*1.2*... A_K (0.026 LMC, 0.012 SMC) - modulus + BC_K, BC_K = -6.75 log(T/9500) (Buzzoni+2010). M = 1.3 Msun (LMC), 1.1 Msun (SMC); +-0.1 dex shown.
Only stars fainter than the RGB tip (M_Ks > -6.6), because brighter ones can be of any mass. The recipe is first checked on Kepler stars (Gaia parallax, seismic mass) against seismology.
Constants of the law unchanged. Reported: median per numax bin, for the one-constant law above 1 uHz and the two-constant law to 0.4 uHz. Post hoc, to be labelled so.

## Checksums and times of the original files

```
43046f18923c9c7a7f8bb11c2c8e82c4987193cec50d7ea208377798665bd756  00_data_lock.md
35eef15e89d32b0d7dcaaeb31c6646e3ae074d8d1b51804c913be130ccedf23c  01_freeze.md
8aab1d7d38bcd763893002fcf4f8e16cb9d15b3cb42bd9a22e8299cc7c24685d  frozen.json
Thu Dec 24 22:31:07 UTC 2026
80aaed981a8ac5b200df093184cebe818d5be9fd4071bb85417d6a0e6d09c610  02_freeze_round2.md
41b8f452a26b8bcbefe5652563157957c0e224f727eff44d16e23cfd41904ba1  frozen2.json
Thu Dec 24 22:45:07 UTC 2026
e101ffa7c2a65d3334bb85dbef235bb9edc2a0407b7442f43112b65da043397b  03_freeze_round3.md
846dabf5a36dcad33f1ad6b882710beb71f9dec2ef410279e6df45d403130d4a  frozen3.json
Thu Dec 24 22:52:39 UTC 2026
8e73c57ff051a6d20ce1ada5649783684af831ad5c4c4caae7264d3c6329d204  03b_geometric_clouds.md
Thu Dec 24 22:53:51 UTC 2026
```
