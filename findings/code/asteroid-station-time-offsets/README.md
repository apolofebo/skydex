# Time offsets of asteroid-tracking stations

Offsets are **reported time minus true time**, in seconds. Negative means that the reported times are too early.

An offset is not proof of a wrong clock. A camera shutter, the software, a rounding or a conversion can have the same
effect. Before about 2020 the usual step of time stamps was 0.86 s, so many of the offsets were within normal practice.
The tables describe the data that the Minor Planet Center served on 25 December 2026. It has changed some archived times itself.

## Tables in `results/`

| File | Content |
|---|---|
| `station_offsets.csv` | The dated offsets. Only stations with at least one period of status `off` or `good`, by MPC code |
| `station_history.csv` | Half-year means of the same stations, to see how steady each one is |
| `all_periods.csv` | Every period of every station from both programs, without codes, to show the whole population |
| `whole_seconds_*.csv` | Stations that send whole seconds against stations that send fractions: offsets, the stations that have sent both, single images, and counts by year |
| `halves.csv` | Offsets from two separate halves of the asteroids, for the real residuals and for the sideways control |
| `satellites.csv` | Direct comparison, on the same asteroid within 6 hours, with four stations whose times were checked on navigation satellites |
| `notes.csv` | Five telescopes that wrote the time correction they applied into their reports: offsets after it, and before it where known |
| `fireballs.csv` | Offsets measured on three asteroids that hit Earth and were timed by meteor cameras |
| `heldout.csv`, `flyby_2025_JA.csv` | Time errors on flybys that were left out of the solution, before and after correction |
| `planted.csv` | False offsets added to the data, and what came back |
| `campaign.csv`, `jpl.csv` | Comparison with the timing campaigns of the International Asteroid Warning Network and with JPL's own orbits |
| `variants.csv`, `rounding.csv`, `radar.csv` | Other analysis choices, rounded time stamps, orbits checked with radar |

Columns of `station_offsets.csv`: `error_s` is one standard error with the zero point included. `half_1_s` and `half_2_s`
come from separate asteroids. `whole_seconds_share` is the share of nights whose times were sent without fractions of a
second (empty where the digits are not known). `change_after` and `change_before` bracket the date on which the period began.
`programme` is filled where one observing programme at a station differs from the rest (MPC programme code). Several groups
can share a station code, so `main_programme` gives the programme that sent most of the nights (empty: no code given).

`applies_to` says what the offset belongs to where that is not simply the station: one observing programme, a rental company,
one kind of report. It comes from `labels.csv`, which was written by hand after comparing the data streams of each code.
`second_program_s` comes from a second program, written separately, with its own orbits and time scales. `past_year_s` uses
only data from 25 December 2025 on.

Status: `off` needs at least 8 asteroids, an offset above 5 standard errors and above 0.25 s with 95% confidence in both
programs, agreement of both halves, and a better fit by a time offset than by a constant shift on the sky. `good` is within
0.2 s of zero in both programs with two standard errors added. `measured` has an error below 0.25 s but meets neither rule.
`speed-dependent` looks more like a constant shift on the sky than a time offset. `still_off` is `yes` if the past year alone
shows the offset in both programs, and `not shown` if it does not, mostly because there are too few recent data.

## Using the table

To correct an observation, subtract `offset_s` from its reported time and add `nightly_scatter_s` to the time error:
offsets vary from night to night. Treat a period with status `speed-dependent` as a position error, not a time error.
Check the date: many stations have changed their equipment or software.

## Run it

`python reproduce.py` prints every number of the entry from the tables, in a second.

The whole analysis from the raw data takes about 30 minutes on 4 cores after the downloads (3 GB):

```
pip install -r requirements.txt
export STATION_CLOCK_DATA=station_clock_data
python download.py          # MPC observations, JPL orbits, close approaches, radar, Earth orientation
python observations.py      # observer positions and time scales
python fit_flybys.py        # one orbit per flyby, with radar where it exists
python reduce_flybys.py     # eliminate the orbits
python solve_offsets.py     # all stations together, with dates of change
python second_fit.py        # the second program: its own orbits (second_motion.py)
python second_solve.py      # and its own solution for the same periods
python evidence.py          # which offsets repeat
```

The checks need two more solutions, then `checks.py` runs each test by name:

```
python reduce_flybys.py --sideways solution --out nights_sideways
python solve_offsets.py --nights nights_sideways --out solution_sideways --units-from solution
python evidence.py --nights nights_sideways --solution solution_sideways --first-program-only
python whole_seconds.py
python checks.py plant
python reduce_flybys.py --plant station_clock_data/checks/planted_list.csv --out nights_planted
python solve_offsets.py --nights nights_planted --out planted
for t in planted variants heldout campaign jpl satellites notes fireballs radar rounding shuffle; do python checks.py $t; done
python make_tables.py
python figure_clocks.py results/station_offsets.csv clocks.svg
python figure_flyby.py results/flyby_2025_JA.csv flyby.svg
python figure_stills.py .
```

## Method in short

1. Every close approach within 0.1 au since 1995 is fitted on its own, with JPL's planetary positions (DE440), 16
   asteroids, Earth's flattening and relativity (ASSIST), star-catalogue corrections (Eggl et al. 2020) and radar.
2. The orbit and a small position error per station night are eliminated exactly, so all flybys can be solved together:
   offset of a night = offset of the period + nightly scatter with long tails.
3. Earth's rotation alone fixes the time of a flyby only to about 0.2 s. So ordinary flybys only compare stations with
   each other, and radar-tracked flybys set the zero. It is good to about 0.04 s, judged by the second program. JPL's own
   orbits give offsets 0.10 s less negative, probably because they follow the many early stations.
4. Dates of change are found by dynamic programming. The penalty was set by shuffling the nights: it gives about one
   false change per 750 stations.
5. The ADES format keeps the digits of the reported time, so stations that send whole seconds can be told from those
   that send fractions (`whole_seconds.py`).
6. The second program shares only the raw data and the dates of the periods with the first one.
