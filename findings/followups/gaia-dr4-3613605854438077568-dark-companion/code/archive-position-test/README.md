Archive position test. Put these files in one folder with a subfolder `arch/` (pos.py, get2.py, joint.py, score.py and list3.txt go in `arch/`).
1. `python arch/get2.py ID RA DEC G ztf` downloads Gaia DR3 field stars, PS1 DR2 detections and ZTF light curves.
2. `python arch/joint.py ID EPOCHFILE BIAS M1 G > arch/ID.out` runs the test. EPOCHFILE is the star's Gaia DR4 epoch astrometry; the last columns of list3.txt give BIAS, M1 and the file name.
3. `python arch/score.py` applies the verdict rules. results.csv holds the numbers on the page. It leaves out the 8-year rule, which results.csv marks as enough_years.
