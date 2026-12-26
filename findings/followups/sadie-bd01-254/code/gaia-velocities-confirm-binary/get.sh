# TESS QLP (sectors 42, 43, 70) and K2 campaign 8 light curves from MAST
for s in 0042 0043 0070; do curl -sg "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/qlp/s$s/0000/0003/9972/3316/hlsp_qlp_tess_ffi_s$s-0000000399723316_tess_v01_llc.fits" -o q$s.fits; done
curl -sg "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:K2/url/missions/k2/lightcurves/c8/220300000/04000/ktwo220304223-c08_llc.fits" -o k2.fits
