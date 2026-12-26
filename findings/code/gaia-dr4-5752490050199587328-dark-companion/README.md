# Reproduce

Needs Python 3 with numpy and scipy. Input is the public Gaia DR4 epoch astrometry for one star (no login):

```
mkdir -p in && cd in
curl -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 5752490050199587328" \
  -d RETRIEVAL_TYPE=EPOCH_ASTROMETRY -d "RELEASE=Gaia+DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD \
  -d FORMAT=csv -d USE_ZIP_ALWAYS=true -o e.zip
unzip -p e.zip "*EPOCH_ASTROMETRY*.csv" > EPOCH_ASTROMETRY.csv
cd .. && python3 analyze.py in && python3 scan_test.py in
```

We read the same rows from Gaia@AIP's Data Delivery Service. For a control star, Gaia DR4 4557113343632888704, the filtered
data from the two archives were identical. `analyze.py` writes `results.json` in about 5 minutes. White dwarf temperature
limits use GALEX catalogue depths and a blackbody at 2315 A with the Nauenberg radius, so treat them as rough.

`injections.py`, `archive_pos.py` and `archive_joint.py` show how the simulations and archive positions were made. They import
helpers from our search code and need local paths changed, so they document the method and do not run as they stand.
