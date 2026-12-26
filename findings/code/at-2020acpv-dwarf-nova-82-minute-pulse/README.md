# AT 2020acpv: data, method and limits

**Star.** RA 82.46766, Dec -37.04531 (NOIRLab Source Catalog DR2, object 157557_336: g 22.45, r 22.62, i 22.61, z 22.38, 21 detections from 2013 to 2018, scatter 0.12 to 0.14 mag). Legacy Surveys DR10 lists the same point source with g 22.44, r 22.60. MASTER's position lies 2.2 arcsec away.

**TESS data.** Full-frame images of sector 32 (camera 3, CCD 1), second half, BTJD 2187.0 to 2200.2, one image every 10 minutes (594 seconds of exposure). BTJD = BJD - 2457000; BTJD 2190.5 is 7 December 2020, 0 h. TESS magnitude = 20.44 - 2.5 log10(electrons per second).

**Light curve** (`extract.py`). The median image of the quiet star (BTJD 2187.3 to 2189.3) is subtracted. A sloping background and the pointing drift are measured on pixels away from the star and removed; the file's own pointing columns are all zero. The shape of the star on the detector is taken from the 81.6-minute pulse itself (`pulse_image.csv`), because it is free of light leaking in from neighbours. This shape is fitted to every image, with a constant and the two main leak patterns seen before the outburst.

Columns of `light_curve.csv`: time; light with two leak patterns (used in the text); with one pattern; simple sum of the pixels within 1.5 pixels, scaled.

**Periods and height** (`measure.py`, output in `measure_output.txt`).
- Main period, BTJD 2189.8 to 2194.5: 81.629 +- 0.010 minutes (block bootstrap). Change over these 4.7 days: -3.5 +- 5.2 seconds.
- Height near the peak, BTJD 2190.2 to 2191.4, about 21 pulses, trend times three waves: 0.771 mag from peak to trough. Error 0.06: noise 0.03, zero level (+- 2 electrons per second) 0.05. The three light curves give 0.77 to 0.79. A 10-minute exposure weakens the three waves by 2, 9 and 20%; undoing this gives 0.83. An eclipse of a few minutes would be blurred more.
- Second period, BTJD 2196.4 to 2199.5: 83.49 +- 0.06 minutes; other time windows give 83.4 to 83.5, hence +- 0.1. Two steady periods also fit better than one period that drifts and changes its size (chi square better by about 76; a separate test, not in the scripts here).

**End of the outburst** (`late_outburst.py`, `late_outburst.csv`). The rise began at BTJD 2189.6; sector 32 ends at 2200.2, sector 33 starts at 2201.7 on another detector. The G 14.8 star, 2 pixels away, leaks into the star's pixels as the pointing drifts, so all Gaia stars of the field are modelled with the TESS star shape, and the drift is measured on them. What is left is calibrated on the quiet star later in the sector, with a straight line and with a curve.
- BTJD 2201.7 to 2206 (18 to 22 December): 2.9 (line) and 2.2 (curve) electrons per second, magnitude 19.4. In BTJD 2204.5 to 2207, where hardly any correction is needed, the source sits within 0.4 pixel of the star (a separate test, not in the scripts here).
- BTJD 2206 to 2209: 1.4, fading. BTJD 2209 to 2213.9 (from 25 December): 0.0 +- 0.3. Half of the light is gone about 18 days after the start of the rise.
- Pulse in BTJD 2201.7 to 2206.5, every period from 78 to 88 minutes tried: best 81.65 minutes, chi square better by 36; at eight places without a star at most 14.
- Fade: 0.37 magnitudes per day in the first four days after the peak, 0.14 on average from then to 22 December.

**Height and type.** The trend of arXiv:2202.02956 (absolute magnitude when the second pulse appears = 7.5 + 1.31 log10 of the height of the early superhumps) gives 7.35 for 0.77 mag, 2.0 fainter than the median of WZ Sge stars, 5.38. It rests on smaller pulses, so this is an extrapolation. An average WZ Sge star, 6.4 magnitudes up at that moment, would then be 4.4 up; AT 2020acpv is about 4.2 up.

**Mass ratio.** 1 - 81.63/83.49 = 0.0223. Stage A: table 1 of arXiv:2201.02945 gives 0.058. Stage B: its equation 20 and the same table give 0.108. The orbital period is taken to be the main period; early superhumps run about 0.1% faster than the orbit, which changes the mass ratio by about 0.003.

**Distance.** WZ Sge (parallax 22.10 milliarcseconds, Gaia DR3) has magnitude 15.3 in quiet and 9.9 when its second pulse appears (arXiv:1507.07659, table 5). AT 2020acpv has about 22.45 and 18.2 to 18.3. Equal luminosity gives about 4,000 and 6,900 light-years. Dust is neglected and the angles of view differ, so this is an estimate only.

**Checks.**
- The pulse sits 0.17 +- 0.02 pixel (3.5 arcsec) from the star. Gaia stars nearby: G 19.9 at 24.5 arcsec, G 19.8 at 38 arcsec, G 14.8 at 41 arcsec.
- At ten empty places the same fit gives at most 0.30 +- 0.18 electrons per second, against 4.4 at the star (`controls.csv`).
- Before the outburst: 0.13 +- 0.14 electrons per second.

**Limits.**
- Light of the G 14.8 star leaks in with the pointing drift. It moves the zero level by about 2 electrons per second late in the sector: magnitude 18.1 at the time of the MASTER image could be 17.9 to 18.4, and the last days are uncertain by half a magnitude. The size of the late pulses is therefore not quoted.
- The late magnitudes (sector 33) are uncertain by about 0.4: places without a star wander between -1.2 and +0.7 electrons per second there, against 2.5 for the star.
- `other_sectors.csv` holds half-day averages of seven other sectors, without a model of the neighbours (for sector 33 use `late_outburst.csv`). They wander with the drift, up to magnitude 17.9, so only outbursts brighter than about 18 are excluded. An outburst already under way for a whole stretch of data would be missed.
