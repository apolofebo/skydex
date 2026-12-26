#!/bin/bash
# Public catalogues used here, about 50 GB in all (the 25 mocks and the random points are the bulk). usage: bash download.sh DATA_FOLDER
set -e
cd "$1"
get() { mkdir -p "$1"; for u in "${@:2}"; do f="$1/$(basename "$u")"; [ -s "$f" ] || { curl -fsSL --retry 5 -C - -o "$f.part" "$u" && mv "$f.part" "$f"; }; done; }
S=https://s3.us-east-2.amazonaws.com/jhu-sdss-qsoabs/Absorber  # Zhu & Menard 2013: the clouds behind the Giant Arc, and the quasars searched
get zm $S/Trimmed_SDSS_DR7_107.fits $S/Trimmed_BOSS_DR12_107.fits $S/Searched_Quasars_SDSS_DR7_107.fits $S/Searched_Quasars_BOSS_DR12_107.fits
get anand https://wwwmpa.mpa-garching.mpg.de/SDSS/MgII/fits_files/SDSS_DR16_QSO_based_MgII_Absorber_Catalog.fits  # Anand et al. 2021
get sdss https://data.sdss.org/sas/dr16/eboss/qso/DR16Q/DR16Q_v4.fits https://das.sdss.org/va/qsocat/dr7qso.fit.gz
D=https://data.desi.lbl.gov/public/dr1
get desi $D/survey/catalogs/dr1/QSO/iron/QSO_cat_iron_cumulative_v0.fits $D/vac/dr1/mgii-absorber/v1.0/MgII-Absorbers-DR1.fits
L=$D/survey/catalogs/dr1/LSS/iron/LSScats/v1.5
get desi $L/LRG_NGC_clustering.dat.fits $L/ELG_LOPnotqso_NGC_clustering.dat.fits $L/QSO_NGC_clustering.dat.fits $L/BGS_BRIGHT_NGC_clustering.dat.fits
get desi $L/LRG_SGC_clustering.dat.fits $L/LRG_SGC_0_clustering.ran.fits  # only for the comparison with the earlier test
get desi $L/LRG_NGC_{0,1,2,3,4,5}_clustering.ran.fits $L/ELG_LOPnotqso_NGC_0_clustering.ran.fits $L/QSO_NGC_0_clustering.ran.fits $L/BGS_BRIGHT_NGC_0_clustering.ran.fits
M=$D/survey/catalogs/dr1/mocks/AbacusSummit/dark/v4.2
for i in $(seq 0 24); do get mocks/$i $M/altmtl$i/mock$i/LSScats/LRG_NGC_clustering.dat.fits; done
get mocks/0 $M/altmtl0/mock0/LSScats/LRG_NGC_0_clustering.ran.fits $M/altmtl0/mock0/LSScats/LRG_NGC_1_clustering.ran.fits
E=https://dr17.sdss.org/sas/dr17/eboss/lss/catalogs/DR16  # SDSS red galaxies
get eboss $E/eBOSS_LRG_clustering_data-NGC-vDR16.fits $E/eBOSS_LRG_clustering_random-NGC-vDR16.fits
I=https://data.desi.lbl.gov/public/papers/c3/lrg_xcorr_2023/v1  # red galaxies of the DESI Legacy imaging surveys, Zhou et al. 2023
get imaging $I/redshift_dist/main_lrg_pz_dndz_iron_v0.4_dz_0.01.txt
for b in 1 2 3 4; do for k in del msk; do f=lrg_s0${b}_$k.hpx2048.fits.gz; [ -s imaging/main_lrg_$f ] || curl -fsSL --retry 5 -o imaging/main_lrg_$f $I/maps/main_lrg/$f; done; done
mkdir -p quaia  # Gaia-unWISE quasars, Storey-Fisher et al. 2024
for f in quaia_G20.5.fits selection_function_NSIDE64_G20.5.fits; do [ -s quaia/$f ] || curl -fsSL --retry 5 -o quaia/$f https://zenodo.org/api/records/10403370/files/$f/content; done
# Planck's lensing maps: PR4 (Carron, Mirmelstein & Lewis 2022) and PR3 (2018)
get planck https://github.com/carronj/planck_PR4_lensing/releases/download/Data/PR42018like_maps.tar https://irsa.ipac.caltech.edu/data/Planck/release_3/all-sky-maps/maps/component-maps/lensing/COM_Lensing_4096_R3.00.tgz
mkdir -p planck/pr4 planck/pr3
[ -d planck/pr4/PR4_variations ] || tar -xf planck/PR42018like_maps.tar -C planck/pr4
[ -d planck/pr3/COM_Lensing_4096_R3.00 ] || tar -xzf planck/COM_Lensing_4096_R3.00.tgz -C planck/pr3
V='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-out.max=unlimited'
mkdir -p other
[ -s other/zou.tsv ] || curl -fsS -g -o other/zou.tsv "$V&-source=J/ApJS/253/56/clusters&-out=RAJ2000,DEJ2000,zphot,zspec,Richness,M500&zphot=0.68..0.93&DEJ2000=28..75&RAJ2000=110..270"
[ -s other/tempel17.tsv ] || curl -fsS -g -o other/tempel17.tsv "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/A%2BA/602/A100/table2&-out.max=unlimited&-out.all&Ngal=%3E9"
[ -s other/Summary_table.txt ] || curl -fsS -o other/Summary_table.txt https://user-web.icecube.wisc.edu/~grbweb_public/Summary_table.txt  # gamma-ray bursts
