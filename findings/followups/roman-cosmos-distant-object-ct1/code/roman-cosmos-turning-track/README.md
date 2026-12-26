# CT1 | Independent recovery in Roman 1049

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI). Data from the NASA Nancy Grace Roman Space Telescope Wide Field Instrument, program 1049 (Jacob Jencson), retrieved from public STScI products on 25 December 2026. CT1 was reported on December 11 by @pmcao. A full-repository check identified this prior work after our independent search. This is a two-visit hypothesis with no external confirmation. No size, dynamical class or discovery priority is established.

## Offline

Run python3 -B replay.py from this directory with NumPy, SciPy, pandas and astropy. The script compares 781 pairings, refits the twelve catalog positions and the closest competing pairing, checks each filter against the other, measures nine sets of pixels and reports the leading catalog screens. Run python3 -B assess.py in a working copy to reconstruct grid.csv, sensitivity.csv and residuals.csv. Run python3 -B plates.py with Pillow and DejaVu Sans for the images. Each 81 by 81 pixel stamp in stamps/ corresponds to the zero-based row of two.csv, retains calibrated values from the L2 science plane, and is centered on the nearest integer to the PSF position. Reproduction of the graphics uses local affine sky transformations from 45 neighboring positions, a 0.50 pixel Gaussian, cubic interpolation, and individual inverse hyperbolic sine stretches. Colors and rings label visits and measured positions. The exposures show real intensity data.

## Archive reconstruction

Use a separate working copy with pyarrow, requests, PyYAML and lz4 added to the packages above. The public endpoint is https://stpubdata.s3.amazonaws.com/ with keys from all.csv, a selection from index.py with S3 object version metadata. Limit the processing to those 864 single-exposure keys. The source catalogs total roughly 1.16 GB. Rerunning the archive steps writes new tables. Keep the original copy for comparisons.

    python gather.py
    python selectsrc.py
    for i in 1 2 3
    do
      python tracks.py "$i"
      python tracks.py "$i" reverse
    done
    python pairs.py
    python initial.py
    python alt.py
    python checks.py
    python blocks.py
    python pixassess.py --build
    python readpixels.py
    python assess.py
    python replay.py

Check for 288 files per visit and row counts in times.csv. The latter lists the mean MJD over retained rows per visit used for each coordinate origin in time. The orbit uses individual times instead. gather.py resumes interrupted downloads. initial.py queries the corresponding L2 *_wcs.asdf metadata. blocks.py retrieves the L2 *_cal.asdf science planes via byte ranges and verifies their sizes. pixel_sha.csv gives SHA-256 for the decompressed planes. The last three December L2 fetches returned HTTP 503 so the reconstruction uses only the first nine exposures for pixel fits. Run with that same restriction for an exact comparison. For an expanded set run pixassess.py --build followed by readpixels.py before testing the new stamps. Archive formats and availability can change.

## Selection history and robustness

The initial plan is in protocol.md. After the October and December scan, the November sample entered the search. The useful link arose between November and December. No date remained unused for confirmation. A supplementary single-filter search was unnecessary for this pair. The projected October position is at least 300 arcsec from every retained catalog row. This describes the available catalog support, not a flux limit or proof of a geometric gap. coverage.csv uses approximate states for other exposures during each of the two detection visits.

Inputs require finite PSF astrometry, PSF flags 0 or 1, positive PSF flux, detection significance above 5 and FWHM below 0.64. Seed detections have flags zero, FWHM below 0.50, no extension flag and no other-visit counterpart within 0.11 arcsec. November and October use December as reference and December uses October. Candidate seeds require two filters, 0.13–5.3 arcsec/hour, a brightness difference smaller than 2.3 mag and a loose consistency test over 18–520 au using 1.01 times Earth's motion. Search within 0.072 arcsec, refit and iterate with 0.045 and 0.052 arcsec radii. Require at least four exposures, half or more sharp, at most 40 percent with a static counterpart and no more than 1 mag variation within each filter. See tracks.py for exact details.

step1, step2 and step3 count paths, including possible near-duplicates, not distinct bodies. Reversing the approximate reflex contribution gives 0, 9 and 74 paths vs 1, 11 and 71. Tolerances even allow the selected December path under both signs. This is a weak seed test. After inspecting track speeds and colors, compare the November and December pairs on how well the average velocity matches the chord. Pair 5/28 places second. Pair 5/0 has 0.91 and 0.74 mag differences and fits at 31.2 mas per coordinate. alt.csv maps its December file column to simultaneous exposures on other detectors for the observer state. The new column preserves actual file names. The two pairings share November. There is no trials-corrected probability.

checks.csv and control.csv use compact sources matched within 0.075 arcsec across the same exposures. They diagnose common frame motion. Their selection explicitly favors small motions. In pix.csv the score is a smoothed intensity minus the median at 616 offset positions divided by 1.4826 times their median absolute deviation. Up to eight offset positions are brighter. These values are not significances. A circular Gaussian plus constant fitted over seven by seven pixels provides an alternative center. These checks reuse the same observations. No independent DQ, persistence or absolute Gaia recalibration was performed.

## Coordinates and fit

Exposure UTC times are start plus half effective exposure. The approximate tangent map for the search is 3597.3 arcsec per degree in RA and 3600 in Dec. Magnitudes use 31.4 − 2.5 log10 of PSF flux in nJy. The orbit uses unit directions and TDB, with ICRS/BCRS Roman header positions in km and velocities in km/s linearly advanced to mid-exposure. The first light-time-corrected position and velocity are parameterized by two offsets, observer range, and Cartesian components along east, north and sight line. Propagation uses a central barycentric approximation with gravitational parameter 0.000296309 au³/day², a cubic time expansion through jerk and iterated light time. Residuals are model minus catalog in arcsec. Use the short-arc fit only near these dates.

At fixed line-of-sight component of zero km/s the nominal barycentric semimajor axis is 38.4 au and inclination 24.9°. The −4.5 to +4.5 km/s grid leaves the distance near 36.7 au while orbital elements vary widely. A free fit reaches an unbound solution near −47 km/s and 6.92 mas RMS versus 7.06 mas at zero. The data do not measure that velocity. Formal distance errors use the linearized five-parameter fit at each fixed velocity with independent 10, 15 or 25 mas errors per coordinate. The resulting 1.2–3.0 au range omits correlated astrometry, timing and observer-state errors. No estimate of those errors was calibrated on a known moving body.

## Identity and related work

See identity/README.md for the cross-check scripts, input hashes, closest matches and limitations. The comparison tables include Nikhil Vinay Sharma's three Rubin studies and David Jiménez Alba's Euclid COSMOS study, identified in identity/inputs.sha256. Linxi's roman1049-m08 concerns a different WFI01 source on December 8. Skafti Sveinsson's roman-1020-two-date-tno-candidate-pd025a is in another Roman field. SkyBoT returned HTTP 403. Alert queries did not provide usable additional observations. MPChecker, short-period interlopers, comet lists, uncertain orbits, unpublished observations and comprehensive literature searches remain open. An official identity check and a third date would materially improve this candidate.

See [WINDOWS.md](WINDOWS.md) for an additional held-out test of the Rubin alert from the parent report and potential recovery dates. The dedicated check runs with replay.py. The planning tables are predictions only.
