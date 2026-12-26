#!/bin/bash
# Everything from the catalogues to the pictures. Lines ending in & can run side by side; without that, drop the &.
# usage: ARC_DATA=/path/to/catalogues ARC_WORK=/path/to/scratch bash run_all.sh   (needs: pip install -r requirements.txt)
set -e
export ARC_DATA=${ARC_DATA:-data} ARC_WORK=${ARC_WORK:-work}
mkdir -p "$ARC_DATA" "$ARC_WORK"
bash download.sh "$ARC_DATA"
python prepare.py
python cloud_spectra.py            # reads small pieces of 42 spectra from the DESI server
python arc_tests.py gas
python arc_tests.py galaxies        # also stores the trimmed catalogues that later steps read
python arc_tests.py earlier_test
python arc_tests.py coverage
python arc_tests.py around_clouds
python arc_tests.py gas_places
for k in 0 1 2 3 4 5 6 7; do python arc_tests.py galaxy_places $k & done; wait
python arc_tests.py join_places
python arc_tests.py other_desi & python arc_tests.py sdss_quasars & python arc_tests.py clusters & wait
python arc_tests.py join_others
for z in "0.502 0.622" "0.622 0.742" "0.742 0.862" "0.862 0.982" "0.982 1.100"; do
  python other_groups.py groups $z &
  for seed in 1 2; do python other_groups.py chance $z $seed 100 & done
  wait
done
python other_groups.py join
python older_giants.py quasar_groups & python older_giants.py hercules & python older_giants.py great_wall & wait
# control and check asked for by our own critic
for seed in 1 2 3; do for k in 0 1 2 3 4; do python arc_tests.py follow $k $seed & done; wait; done
python arc_tests.py join_follow
python arc_tests.py newer_list
# the Giant Ring in DESI's galaxies
python giant_ring.py design
for k in 0 1 2 3 4 5; do python giant_ring.py places $k & done; wait
python giant_ring.py join_places
python giant_ring.py galaxies
python giant_ring.py own_light
# SDSS galaxies in the arc and the rings
five=("Giant Arc" "Big Ring" "Giant Ring" "Giant Ring, seen by eye" "Giant Ring without the arc")
python sdss_galaxies.py design
for seed in 3 4 5 6; do for v in "${five[@]}"; do python sdss_galaxies.py places "$v" 100 $seed & done; wait; done
python sdss_galaxies.py join
python sdss_galaxies.py look
# weighing with the cosmic microwave background, and imaging galaxies
for k in 0 1 2 3 4 5 7; do python weigh.py templates $k & done; wait
python weigh.py known_matter
for seed in 1 2 3; do
  for v in "${five[@]}" "Huge-LQG" "U1.28" "U1.11"; do python weigh.py places "$v" lensing 200 $seed & done; wait
  for v in "${five[@]}"; do python weigh.py places "$v" galaxies 200 $seed & done; wait
  for t in "giants 150" "giants_soft 150" "known_matter 100" "groups 100"; do python weigh.py together $t $seed & done; wait
done
for seed in 4 5 6; do python weigh.py together groups 100 $seed & done; wait
python weigh.py join
python weigh.py look
for k in 1 2 3 4 5; do python weigh.py stack $k & done; wait
# is the matter that gravity shows really in the giants? added after the look
python lensing_checks.py maps
for t in forecast channels; do for v in "Giant Arc" "Big Ring" "Giant Ring" "Giant Ring without the arc" "Huge-LQG" "U1.28" "U1.11"; do python lensing_checks.py $t "$v" 200 & done; wait; done
python lensing_checks.py sizes 0.5 0.9 1.0 & python lensing_checks.py sizes 0.65 0.8 1.1 & python lensing_checks.py sizes 1.2 1.35 0.7 & wait
python lensing_checks.py join
python quoted_numbers.py
mkdir -p pictures && python sky_frames.py pictures && python animated_figure.py pictures/figure.svg
cd second_analysis
for s in lookup prepare galaxies galaxies_scatter flags gas original_search ring; do python $s.py; done
cd weighing
python prep.py && python gal.py && python tmpl.py
for seed in 1 2 3; do python place.py random $seed 160 & done; wait
python choose.py && python true.py && python joint.py build && python joint.py true 8 && python ctrl.py
