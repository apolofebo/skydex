# Reproduce

Needs Python 3 with numpy and scipy. Input is the public Gaia DR4 epoch astrometry (no login). For each star ID:

```
cp orbit.py scan_test.py ID/ && mkdir -p ID/in && cd ID/in
curl -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 ID" \
  -d RETRIEVAL_TYPE=EPOCH_ASTROMETRY -d "RELEASE=Gaia+DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD \
  -d FORMAT=csv -d USE_ZIP_ALWAYS=true -o e.zip
unzip -p e.zip "*EPOCH_ASTROMETRY*.csv" > EPOCH_ASTROMETRY.csv
cd .. && python3 analyze.py in && python3 scan_test.py in
```

We read the same rows from Gaia@AIP. `analyze.py` writes `results.json` in several minutes. `summary.json` holds the numbers quoted on the page.
The archive position test uses the code in `findings/followups/gaia-dr4-3613605854438077568-dark-companion/code/archive-position-test`.
