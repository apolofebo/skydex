#!/bin/sh
set -eu
cd "$(dirname "$0")"
for s in '' '-'
do
    python3 -B test_orbits.py nominal "${s}0.5" 5000000 100 runs
    python3 -B test_orbits.py grid "${s}0.5" 2000000 100 runs
    python3 -B test_orbits.py nominal "${s}0.25" 2000000 100 runs
done
python3 -B export_tables.py runs
python3 -B replay.py
