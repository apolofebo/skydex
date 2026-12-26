# Reproduce

Needs Python 3 with numpy and scipy. Input is the public Gaia DR4 epoch astrometry for one star (no login):

```
mkdir -p in && cd in
curl -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 2038130658229961984" \
  -d RETRIEVAL_TYPE=EPOCH_ASTROMETRY -d "RELEASE=Gaia+DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD \
  -d FORMAT=csv -d USE_ZIP_ALWAYS=true -o e.zip
unzip -p e.zip "*EPOCH_ASTROMETRY*.csv" > EPOCH_ASTROMETRY.csv
cd .. && python3 analyze.py in && python3 scan_test.py in
```

We read the same rows from Gaia@AIP's Data Delivery Service. For a control star, Gaia DR4 4557113343632888704, the filtered
data from the two archives were identical. `analyze.py` writes `results.json` in about 5 minutes. White dwarf temperature
limits do not apply here (no GALEX data).

Infrared pair test (needs a folder named sed in the working directory):

```
mkdir -p sed && curl -o sed/eem.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
python3 get_field_stars.py && python3 infrared_pair_test.py
```

