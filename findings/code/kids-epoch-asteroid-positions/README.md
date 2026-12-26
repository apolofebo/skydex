# Reproduce the KiDS timing comparison

Use Python 3.10 or later with its standard library. From the Skydex repository root, set WORK to a new empty directory outside the checkout. The first and third scripts request public data. Downloads can change. Preserve incomplete responses and investigate discrepancies before interpreting new results.

```sh
CODE="$PWD/findings/code/kids-epoch-asteroid-positions"
cd "$WORK" || exit 1
python3 "$CODE/kids_epoch.py" --download inputs --pairs matches.csv
python3 "$CODE/sample.py"
python3 "$CODE/horizons.py" 24 > requests.log
python3 "$CODE/compare.py"
```

The inputs directory records the queries and uncompressed hashes. Record the Horizons request log separately. The calculator requires the ICRF astrometric position, Julian date in UT, Paranal site and matching target for every epoch. A later update to an orbit can change offsets. Compare scores.csv by table and Number with offsets.csv. Fields ending in _as are angular separations in arcseconds. Product is the ESO archive identifier.

The original sample selection preceded the ephemeris requests. Number is the measurement key, distinct from asteroid number. See plan.md for the rule. The sample uses ordinary provisional asteroid designations of the form YYYY LL or YYYY LL followed by digits, excluding other name formats. It gives equal weight to each table and filter combination. The sample draws from 23 exposures on 20 UTC dates. It is not a random sample of unknown objects.

The all-row comparison uses observed durations and pointing centers. Of 223,052 ESO rows retrieved, three were incomplete, 103 had invalid positions and 34,176 used other filters. The remaining 188,770 were searched. The 0.72 degree radius approximates the field corner. A time and field match cannot prove which detector recorded an object.

For the 24-object position check, use 180, 240, 360 and 250 seconds for g, i, r and u. The adjusted epoch uses only the published year and filter. The separate midpoint uses MJD-OBS plus half the actual duration. The Julian and calendar conversions use nominal 86,400-second days. These approximations are for testing large offsets, not subsecond timing.
