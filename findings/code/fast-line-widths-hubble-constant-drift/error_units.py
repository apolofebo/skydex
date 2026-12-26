"""Which velocity unit do FASHI DR2 widths use? Checks fashi_dr2.csv (from https://zcp521.github.io/fashi), given as argument."""
import csv, sys
import numpy as np
R = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')) if float(r['freq_err']) > .02 and float(r['v_opt_err']) > 0]
f, fe, ve, w50, w20, sn = (np.array([float(r[k]) for r in R]) for k in ('freq', 'freq_err', 'v_opt_err', 'W_50', 'W_20', 'snr'))
C, F0 = 299792.458, 1420.405752; z = F0/f-1
form = 3*np.sqrt(np.clip((w20-w50)/2, 0, None)*6.4)/sn       # published error formula, built from the two widths in km/s
for a, b in ((0, .01), (.01, .03), (.03, .05), (.05, .07), (.07, .1)):
    m = (z >= a) & (z < b)
    print(f'z {a}-{b}: n={m.sum()}, velocity error / formula {np.median(ve[m]/form[m]):.4f}, '
          f'frequency error in radio km/s / velocity error {np.median((C*fe/F0/ve)[m]):.4f}, in optical km/s {np.median((C*fe*F0/f**2/ve)[m]):.4f}')
