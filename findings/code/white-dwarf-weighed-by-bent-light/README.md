# A heavy white dwarf weighed by the light it bends

| File | What it is |
|---|---|
| `check.py` | Every mass quoted for PM J08503-5848, from `visits.csv`. Needs numpy, runs in seconds. Its output is in `check_output.txt`. |
| `visits.csv` | The 73 Gaia visits used: Gaia's own position of the star along the scan, and the position with the white dwarf's light removed. |
| `weigh.py` | Makes these numbers from Gaia's raw files, which it downloads. Also weighs a second white dwarf. About 4 minutes. |
| `faint_lens_masses.csv` | All 31 pairs with a faint star in front, with the reason where a pair was not used. |
| `glare.py` | The same idea for bright stars, and the glare test. `python3 glare.py --pairs glare_pairs.csv --kind control` repeats the test. |
| `glare_controls.csv` | The 27 test stars that sit next to bright stars too distant to bend light measurably. |
| `bright_star_masses.csv` | 14 bright nearby stars, before and after the glare is removed. None is precise enough to count as weighed. |

Choices that matter
- The recipe for faint stars in front was fixed before the final masses were computed. PM J08503-5848 was added to the list afterwards, from the 2020 forecast by Klüter et al. No setting was changed for it.
- Gaia's detector AF1 is left out, because its images are blurrier than the published line shapes.
- A visit's error includes 20 per cent of the light correction.
- In bright stars, 90 per cent of the computed pull is subtracted. That share was measured without using any mass.
