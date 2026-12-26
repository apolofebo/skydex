---
id: tgv-secondary-eclipse-phase
name: Timing secondary eclipses in 52 TESS quadruple candidates
batch_count: 52
short_description: "Adding the listed phase puts ten secondary eclipses over a day off."
claim: "In electronic Table 2 of Kostov et al. (AJ 171, 29), 36 of 71 testable binaries match the secondary epoch only when counting the listed phase backward from primary eclipse, allowing for rounding."
claim_type: catalog audit
kind: Eclipsing binary timing
moving: false
discoverer: "Aaron Ng (@aaronn)"
discovered_date: "2026-12-24"
viewer: data-plot
summary_rows:
  - label: Binaries checked
    value: "71 of 104"
  - label: Backward only
    value: "36"
  - label: Either direction
    value: "35"
  - label: Forward only
    value: "0"
viewer_data:
  plot:
    mode: scatter
    x_label: "Listed secondary phase (cycles)"
    y_label: "Forward phase from epochs (cycles)"
    series:
      - label: "71 binaries in electronic Table 2"
        points: [[0.25, 0.7501516417363837], [0.33, 0.6706302701157639], [0.37, 0.6341843409998623], [0.38, 0.6206022361686151], [0.43, 0.5708267005664336], [0.43, 0.571726757678296], [0.44, 0.5559610705596107], [0.45, 0.5511503137219241], [0.46, 0.536754725447305], [0.47, 0.5342194691788188], [0.48, 0.5217326850094877], [0.48, 0.5276610169491526], [0.49, 0.5030274135876043], [0.49, 0.5054750490302898], [0.49, 0.5056944491945689], [0.49, 0.5071247835930217], [0.49, 0.507517648960822], [0.49, 0.5076142131979695], [0.49, 0.508304572907679], [0.49, 0.5103059231937513], [0.49, 0.5103741947936018], [0.49, 0.5145863925599609], [0.5, 0.4834506124576492], [0.5, 0.4848742171743976], [0.5, 0.49278389669578426], [0.5, 0.49568622457101014], [0.5, 0.49611310854144397], [0.5, 0.4968178202068417], [0.5, 0.49727539471845744], [0.5, 0.49777881013907843], [0.5, 0.49783484603014955], [0.5, 0.49889669007021065], [0.5, 0.49907753677387184], [0.5, 0.4994953318193288], [0.5, 0.4994962682731254], [0.5, 0.4995847925768134], [0.5, 0.4998609741917545], [0.5, 0.49994210952877155], [0.5, 0.5], [0.5, 0.5], [0.5, 0.5000811609258838], [0.5, 0.5001337971635001], [0.5, 0.5001644845055596], [0.5, 0.5001699620418106], [0.5, 0.5002357124577401], [0.5, 0.5003477051460362], [0.5, 0.5004051732520826], [0.5, 0.5005433376455368], [0.5, 0.5006028454304317], [0.5, 0.5007714796166964], [0.5, 0.5009011414458314], [0.5, 0.5022712914773924], [0.5, 0.5026799481142465], [0.5, 0.5041250763903036], [0.5, 0.5097795715616268], [0.5, 0.5125760882048926], [0.51, 0.4852267998335414], [0.51, 0.48613648613648613], [0.51, 0.49015295411376586], [0.51, 0.4950582100412321], [0.52, 0.47747471651854123], [0.52, 0.4792632663575477], [0.52, 0.48130922179578917], [0.53, 0.4734161175874303], [0.54, 0.4567005321722303], [0.54, 0.4599646057316331], [0.6, 0.39686021800233084], [0.62, 0.37567975231215023], [0.65, 0.35394772824940424], [0.76, 0.23855295351275776], [0.82, 0.18356749904518896]]
reproduce:
  command: "python3 findings/code/tgv-secondary-eclipse-phase/audit.py"
  files:
    - path: findings/code/tgv-secondary-eclipse-phase/audit.py
      label: "Recalculate the table and plot with Python 3"
    - path: findings/code/tgv-secondary-eclipse-phase/catalog.csv
      label: "Timing offsets in hours and rounding checks for all 104 binaries"
  data_inputs: "https://content.cld.iop.org/journals/1538-3881/171/1/29/revision1/ajae1b8at2_mrt.txt"
credit:
  observed_by: "NASA TESS mission and the ground-based observers credited by Kostov et al."
  measured_by: "Kostov et al. measured the periods, eclipse epochs and phases."
  found_by: "Aaron Ng, Astral Research, with AI assistance from OpenAI Codex for the catalog comparison, code and drafting."
data:
  survey: "TESS"
  release: "Kostov et al. (2026), 52 Eclipsing Quadruple Star Candidates Discovered in TESS Full Frame Images, AJ 171, 29, electronic Table 2, doi:10.3847/1538-3881/ae1b8a"
  usage_rules: "CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). The plot and CSV pair the published phases with calculated phases and timing offsets."
known_check:
  date: "2026-12-25"
  sources:
    - "Kostov et al. (2026), AJ 171, 29, Table 2, Figure 18 and Table A2"
    - "Kostov et al. (2024), MNRAS 527, 3995, Table 1 and Figure 6"
    - "Kostov et al. (2022), ApJS 259, 66, section 5.3 and Table 1"
    - "Crossref, Semantic Scholar citing papers, Skydex findings, follow-ups and open PRs"
  result: "Figure 18 already shows the forward phase for TIC 286779918 A. This audit quantifies the effect across Table 2. The full 2024 supplement was inaccessible and citation coverage was incomplete. Priority remains open."
reported_to: "not yet"
---

## Plain-language summary

For TIC 286779918 A, counting forward 0.54 of an orbit from the primary eclipse puts the prediction 27.46 hours from the nearest secondary eclipse predicted from the listed epoch and period. The eclipse itself lasts just 8.7 hours.

## Introduction

The stars in each eclipsing pair take turns blocking each other's light. To plan a visit for the second dip, how much of an orbit should an observer count forward from the first?

## Methods

The first seven systems in the paper prompted this check. We then tested both binaries in each of the 52 candidate systems in [electronic Table 2](https://content.cld.iop.org/journals/1538-3881/171/1/29/revision1/ajae1b8at2_mrt.txt). We added or subtracted the listed phase times the orbital period from the primary epoch and compared each prediction to the secondary epoch modulo whole periods. We allowed half a unit in the last printed digit for each epoch and period (0.00005 day each) and phase (0.005 cycle).

## Results

Of 104 binaries, 33 lack a required entry. Of the 71 we could test, 36 fit only subtraction and 35 fit either direction. Adding instead put 10 of those 36 more than 24 hours from the secondary epoch, even after allowing for rounding.

For TIC 286779918 A, the forward phase is the fractional part of (3299.0956 − 3306.8160) / 14.2961, or 0.45996. [Kostov et al. (2026), Figure 18](https://doi.org/10.3847/1538-3881/ae1b8a) already shows the dip near 0.46, while the table lists 0.54.

## Discussion

The downward slope shows that the two phases generally add to one. The choice of direction may be deliberate. For TIC 128802666 B, [Kostov et al. (2024), Table 1 and Figure 6](https://doi.org/10.1093/mnras/stad2947) agree at a forward phase near 0.78.

For the 52-system release, start from the published secondary epoch where available. Check recent eclipse timings before booking a telescope. The calculation allows for rounding alone and cannot predict changes in the orbit.
