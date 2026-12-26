# long-stellar-outbursts-hendrik

- `catalog.csv`: the 16 stars, lead first.
- `photometry.csv`: HST (AB) and VISTA (Vega) magnitudes; `limit = 1` marks non-detections. Two HST visits of NGC 4303 with lost guiding (19 April and 28 May 2023, F555W) are omitted.
- `data/ztf_*.csv`: ZTF difference flux of the M31 stars (zero point 25, `fluss_diff_zp25` = difference flux, `fehler` = error).
- `analyze.py`: range per star and band (standard library only).
- `pipeline/`: photometry and eclipse-fit scripts as used (provenance; comments partly in German, local paths replaced by placeholders).
