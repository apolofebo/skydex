# DECISION, fixed 25 Dec 2026 11:10 UTC, before any pattern / row / calibration-line measurement of this folder
Known before: pn/MOS of the star per band for all patterns together (camera/, camerapop/), per year at 0.8-1.1 keV, Al-line offset -9.5 eV (full frame).
NOT known: anything by pattern, by row, or from the calibration source.
R = (pn seen / pn predicted from the MOS-only model with the matching singles or doubles response), level set to 1 at 1.5-4 keV. Bands 0.7-0.95, 0.95-1.1, 1.1-1.2, 1.2-1.35 keV.

| cause | singles / doubles / triples | row (RAWY), off-axis | mode | year | scales with | circle | 1.2-1.35 keV | other sources | calibration source |
|---|---|---|---|---|---|---|---|---|---|
| a tail (photons 1.5-3 keV recorded low) | either; if charge is lost at pixel edges: singles high (partner lost) | grows with row number of transfers or constant; none with off-axis | same | constant or slowly growing | the counts at 1.5-3 keV, any absorbed source; same fraction of hard counts | none | small: < 2 % | same added fraction everywhere, nothing visible in unabsorbed | shelf under Al K (1.49 keV) at 0.7-1.2 keV higher than the matrix says |
| b energy scale | both; doubles more (two pixels, two losses) if set by charge transfer | grows with distance from readout, may differ by CCD | differs FF / SW | drifts | the local slope: R = 1 + shift x dlnN/dE. Sign: excess at low E needs pn energies too LOW; then 1.2-1.35 also up (slope ~ 3-5 /keV) and fall behind above the peak | none | must be up by about half of 0.95-1.1 | Al and Si detector lines displaced by the same eV; J1647 yes, dust-free no | Al K and Mn K off by the same eV |
| c effective area | same if the area is common; differ if pattern fraction is wrong | off-axis only through vignetting (weak at 1 keV) | same | same | nothing: same factor in every source, dust-free ones too | none | smooth in energy | dust-free source must show it as well: already excluded at > 5 % by the 215 control sources | - |
| d background / remnant | same as sky photons; noise: singles only, < 0.4 keV | - | - | same | area of circle | R grows with circle area: 50" >> 20" | small | none | - |
| e real light | same R in both patterns | none | same | same | - | same | - | none; RGS must see it | none |
| f dust glow / circle | same in both | off-axis | same | same | - | R differs between circles, pn point-spread wider than MOS | - | all dust-absorbed sources by N_H | none |

Calls: "found" only if ONE set of numbers (tail fraction t, shift s in eV) takes the star's R to 1 within 2 sigma in all bands AND leaves J1647, J1708 and the dust-free source at 1 within 2 sigma or 5 %, AND agrees with the calibration-source tail/offset within errors. "Contributes" if the calibration source shows it with > 3 sigma but it explains less than the excess. Otherwise "not found".
Singles against doubles: differ if |difference| > 2.5 sigma in 0.7-1.1 keV. Everything measured is reported.
