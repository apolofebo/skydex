# variable-nebulae-young-stars-hendrik

- `catalog.csv`: the five nebulae, lead first, with all quoted values.
- `photometry.csv`: yearly median Ks brightness relative to the mean of each nebula. The original table was no longer available, so the values were read back from the stored light-curve figures; reading error about 0.01. They agree with the quoted values.
- `analyze.py`: range per nebula (standard library only).
- `pipeline/nebula_photometry.py`: measuring script as used (provenance; comments partly in German, local paths replaced by placeholders).
