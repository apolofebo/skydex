# ztf-galactic-plane-dimming-candidates-hendrik

- analyze.py  runs both per-object analyses and prints catalog.csv (numpy, pandas, matplotlib)
- catalog.csv  the two candidates (lead first)
- ztf686213300121228/, ztf640208100066819/  per object: ZTF DR24 light curve (IRSA light-curve service, all filters, catflags kept),
  Gaia DR4 epoch photometry (MJD = g_obs_time + 55197.0), ZTF alert detections from ALeRCE (isdiffpos = -1: fainter than reference),
  analyze_object.py; for the lead also the light curve of the r = 14.5 neighbour 4.8 arcsec away
- pipeline/  search and vetting code: quadrant.py (ZTF DR24 parquet quadrant search, exposure common-mode mask, sign-flipped null, injections)
  -> prevet.py -> vet2.py -> final.py -> coincidence.py / cm_check.py; inject_e2e.py (end-to-end injection and null on random stars);
  gaia_epoch.py (Gaia DR4 bulk epoch photometry lookup); summary_controls.json (search totals, null control, injection recovery).
  The pipeline scripts use the original working-directory data paths and are attached as provenance.
