# Alpha Centauri's passes until 2050, and other stars that will bend light

| File | What it is |
|---|---|
| `alpha_cen_passes.csv` | Every known star within 5 arcseconds of Alpha Centauri A or B from 2014 to 2050: date, distance with 68 and 95 per cent range, shift, and the 2016 forecast. |
| `alpha_cen_passes.py` | Makes that list. About 75 seconds. Downloads the Gaia DR4 stars it needs. |
| `alpha_cen_path.json` | The fitted path of the pair with its error matrix, and the eight Gaia visits of S5. |
| `bright_stars_passes.csv` | The same search for 114 other very bright or fast stars. |
| `other_passes.csv` | 953 passes of other nearby stars that none of eight earlier lists contains (956 rows, because three passes have two rows, one for each published path). |
| `predict_passes.py` | Repeats one pass: `python3 predict_passes.py pair LENS SOURCE MASS`, or `luhman16`. |

Read before use
- `certainty` in `other_passes.csv` is high, medium or low. Low means the motion is poorly known, or a companion moves the star in front. The column `how_sure` says why.
- The mass of the star in front is a guess from its colour and brightness. The shift grows with it.
- Path errors of Alpha Centauri are doubled, because two published versions of the path differ by 12 milliarcseconds in 2028.
