"""The calibration lamp on XMM-Newton's pn camera: one sharp line, and what the public response file expects.

usage: python lamp.py DATA_DIR OUT_DIR
lamp.csv: observation 0102641701 (2000, lamp on, single-pixel events), 10 eV bins, with two fits
"""
import sys
import numpy as np
from style import mpl, fig_to_image, save_webp, BG, INK, DIM, ORANGE, BLUE, GREY

data, out = sys.argv[1], sys.argv[2]; plt = mpl(); E, n, p, q = np.loadtxt(f'{data}/lamp.csv', delimiter=',', skiprows=1).T
fig = plt.figure(figsize=(9, 5.6), dpi=100); a = fig.add_axes([0.115, 0.40, 0.855, 0.42]); b = fig.add_axes([0.115, 0.125, 0.855, 0.235], sharex=a)
fig.text(0.04, 0.945, "XMM-Newton's pn camera records some photons with too little energy", fontsize=17, fontweight=600, va='center')
fig.text(0.04, 0.888, "Its calibration lamp shines at one energy, 1.49 keV. The public response file lacks the tail on the left", fontsize=12, color=DIM, va='center')
a.errorbar(E, n, np.sqrt(n), fmt='o', ms=4.5, color=INK, elinewidth=1, label='lamp, as recorded', zorder=3); a.plot(E, p, color=BLUE, lw=2, label='public response file'); a.plot(E, q, color=ORANGE, lw=2, label='with a low-energy tail')
a.set(yscale='log', xlim=(1.12, 1.78), ylim=(90, 11000)); a.set_yticks([100, 1000, 10000], ['100', '1,000', '10,000']); a.minorticks_off(); a.legend(loc='upper left', fontsize=12.5, labelcolor=DIM, borderaxespad=0.1); a.tick_params(length=0, labelbottom=False); a.set_ylabel('photons'); a.grid(True, axis='y')
b.errorbar(E, n / p, np.sqrt(n) / p, fmt='o', ms=4.5, color=BLUE, elinewidth=1); b.plot(E, n / q, 'o', ms=4.5, mfc=BG, color=ORANGE); b.axhline(1, color=DIM, lw=1); b.set(ylim=(0.55, 1.65), xlabel='recorded energy (keV)', ylabel='seen / expected'); b.set_yticks([.6, 1, 1.4]); b.grid(True, axis='y'); b.tick_params(length=0)
save_webp(fig_to_image(fig), f'{out}/lamp.webp')
