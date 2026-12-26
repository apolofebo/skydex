# SPOC 2-minute light curves and pixel files for sectors 31 and 109 (MAST), about 95 MB
b='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:'
for s in tess2020294194027-s0031-0000000374827241-0198-s tess2026277215959-s0109-0000000374827241-0311-s; do for k in lc tp; do curl -sfL -o ${s:18:5}_$k.fits "${b}TESS/product/${s}_$k.fits"; done; done
