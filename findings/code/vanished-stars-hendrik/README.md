# vanished-stars-hendrik

- `catalog.csv`: the seven stars, lead first.
- `photometry.csv`: every measurement. `limit = 1` means the star was not detected and `value` is the limit. `unit` gives the magnitude system.
- `analyze.py`: per-star, per-band summary (standard library only).
- `pipeline/`: measurement scripts as used (provenance; comments partly in German, local paths replaced by placeholders). `hst_*` measure the NGC 1637 star on HST, ground-based and JWST images, `vista_*` measure the Milky Way stars.
- HST magnitudes of 1994 and 2001 include an aperture correction of -0.39 mag.
