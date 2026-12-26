# hidden-companions-eclipses-hendrik

- `catalog.csv`: the four stars, lead first.
- `eclipse_lightcurves.csv`: TESS flux (relative to the sector median) within 0.35 d of each eclipse of TIC 73630660 and TIC 30738202; time in BTJD = BJD - 2457000.
- `eclipse_fit.py`: fits every eclipse; `eclipse_times.csv` is its output.
- `photometry.csv`: eclipse timing shifts (O-C, minutes) and depths; for TIC 178148775 one mean value per sector.
- `analyze.py`: range per star (standard library only).
