# Repeated Rubin positions in the public MPC Isolated Tracklet File

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## What this audit establishes

In two fixed exports, 1,668 pairs of X05 reports give identical printed times and positions. The paired rows also agree in filter. Keep both provenance records. If the goal is one astrometric datum per station, time and position, count these exact matches once. Dropping an entire label or filtering by column 14 can discard other positions. Nothing here establishes an error by Rubin or by the Minor Planet Center (MPC), or tells us which photometry to use.

The exports are two views of the same archive. They establish persistence over two days. They provide no independent telescope confirmation. No proprietary image, alert or table was used.

## Reproduce offline

From the repository root, with Python 3.10 or later and assertions enabled, run

```sh
python3 findings/code/rubin-itf-paired-photometry/audit.py
```

The standard-library script recomputes the matches within the extract, checks the two derived tables and repeats the join and range calculations using SQLite. The tables are small enough to inspect in a text editor.

- `JH.csv` contains all 1,676 JH rows at X05, including the eight without a match, all under JH001AU.
- `RL.csv` contains 5,981 rows for the 261 RL labels that share at least one time and position with a JH label. It retains **all** their other X05 observations in the later file.
- Each input row lists the one-based source line in the 24 December file, exact label, column 14 (empty for blank), printed UTC date and fractional day, right ascension in h m s, declination in signed degrees, arcminutes and arcseconds, reported magnitude and filter. Columns use case-sensitive text. Station X05 is implicit.
- `crosswalk.csv` gives one row per label pair. RL counts apply to the whole RL label. In four cases more than one JH label points to the same RL label. Use each RL label just once when totaling its other observations. Every paired RL label also has other positions.
- `ranges.csv` gives the two ranges in hundredths of a magnitude on matched visits only. Its last column subtracts JH from RL.
- `references.csv` lists all 61 X05 labels in Brandon Schlichter's [197 candidate links](https://skydex.org/sky-hunt-itf-links-2026-12). Of these, 46 occur on the RL side of the match table. None occurs on the JH side. We checked labels in his public list, without drawing conclusions about the input to any orbit fit.

To draw the figures, install Matplotlib, NumPy and Pillow, then run

```sh
python3 findings/code/rubin-itf-paired-photometry/figures.py
```

The animation uses the four matched r-band positions for JH001F5 / RL025Z5. The concentric markers indicate exact matches. Lines connect visits for readability. Only the markers represent measurements. The example was selected for the largest difference in sampled range. Neither panel shows an image of the sky.

## Verify the full files

The offline extract omits unrelated X05 reports. To check completeness or the shifted controls, use the full [public MPC file](https://minorplanetcenter.net/iau/ITF/itf.txt.gz) from the indicated timestamps. The URL changes in place. An update may remove linked observations or change IDs. The old complete files are not included in this repository.

| Input, UTC last modified | Total rows | X05 | Distinct X05 time and position combinations |
| --- | ---: | ---: | ---: |
| 22 December 2026 01:27:00 | 8,946,542 | 70,682 | 69,014 |
| 24 December 2026 07:27:01 | 8,932,631 | 70,621 | 68,953 |

Input SHA256 checksums are in `audit.py`. The third input is the [Schlichter finding](https://github.com/macrogrants/skydex/blob/main/findings/sky-hunt-itf-links-2026-12.md) as retrieved on 25 December. The main branch can change too.

```sh
python3 findings/code/rubin-itf-paired-photometry/audit.py \
  --snapshot itf-24.txt.gz --earlier itf-22.txt.gz \
  --catalog findings/sky-hunt-itf-links-2026-12.md
```

The earlier file and catalog are optional in verification mode. With all three inputs, add `--write` to regenerate all five CSVs. For an updated export, `--live itf.txt.gz` prints a separate census without requiring the original checksums or rewriting the tables.

## Checks and interpretation

The pattern emerged in an exploratory search for nearby moving pairs. We then started again from every station X05 row, keeping single detections and applying no velocity, brightness or quality cuts. The primary key was the raw substring in one-based MPC80 columns 16–56. Every repeated key occurred twice. For all 1,668 pairs every character matched except for the label (6–12), the note or program field (14) and, in 1,566 pairs, the magnitude (66–70). The paired rows themselves are byte-identical across the two snapshots, ignoring line endings.

A second pass parsed the time and sexagesimal coordinates as decimal numbers. Translating all JH positions by plus or minus 0.001 seconds of right ascension time gave zero exact matches in either direction. The exercise checks equality at the reported precision. It provides no estimate of the incidence of real double sources. No photometric matching criterion was used.

For each JH–RL label pair and filter with at least three common visits, take the maximum minus minimum reported magnitude on the exact same visits for each label. Of 255 groups, 174, 97, 47 and 21 differ in range by at least 0.05, 0.10, 0.15 and 0.20 mag respectively. The thresholds are descriptive. Multiple filters and dates from one moving source can contribute. Sparse ranges mix rotational variability, changing illumination, viewing geometry and measurement scatter. No physical rotation amplitude, uncertainty or preferred calibration follows from these counts.

## Scope and credit

The observations are from NSF–DOE Vera C. Rubin Observatory, as reported in the MPC public ITF. This audit uses the exported records. It cannot tell whether parallel reductions, re-reports, a revision or another submission convention accounts for the different photometry. Column 14 distinguishes the paired rows but does not by itself assign the role of original or revision.

The Skydex search on 25 December checked the matched IDs against 2,578 top-level Markdown files and consulted the [KiDS coordinate audit](https://skydex.org/mpc-itf-kids-309-ra-hour-overflow) and [other ITF checks](https://skydex.org/mpc309-itf-bug-and-rescued-tnos). The label overlap above was the only hit in that search. Attempts to obtain live MPC documentation and observation histories, GitHub pull requests, OpenAlex, arXiv and Zenodo returned HTTP 503. Priority and the submission history remain unresolved. The next test is a comparison against the original ADES observation IDs, reduction metadata, observer or program, photometric uncertainties and exposure identifiers. A missing response gives no evidence about the status of a measurement.
