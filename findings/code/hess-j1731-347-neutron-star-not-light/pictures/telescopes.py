"""One star, four instruments: how much soft light each sees compared with one common model.

usage: python telescopes.py DATA_DIR OUT_DIR   (numbers.json, block "telescopes")
"""
import json, sys
import numpy as np
from style import mpl, fig_to_image, save_webp, BG, INK, DIM, BLUE, ORANGE, AQUA

LOOK = {'XMM-Newton pn': (ORANGE, 'o', -0.012), 'XMM-Newton MOS': (BLUE, 's', -0.004), 'Chandra': (AQUA, 'D', 0.004), 'Suzaku': (DIM, '^', 0.012)}


def panel(a, table, size=1.0, dx=1.0, names=None):
    """draw the comparison on axes a"""
    a.axvspan(0.78, 1.2, color=INK, alpha=0.07, lw=0); a.axhline(1, color=DIM, lw=1.3, ls=(0, (6, 4)), zorder=1)
    for key, (col, mk, d) in reversed(LOOK.items()):
        p = np.array(table[key]); x = np.sqrt(p[:, 0] * p[:, 1]) * (1 + dx * d); big = key == 'XMM-Newton pn'
        if big: a.plot(x, p[:, 2], color=col, lw=1.6 * size, alpha=0.7, zorder=3)
        a.errorbar(x, p[:, 2], p[:, 3], fmt=mk, ms=(8 if big or mk == '^' else 6) * size, color=col, mec=BG, mew=1.2, elinewidth=1.3 * size, label=(names or {}).get(key, key), zorder=5 if big else 4)
    a.set(xscale='log', xlim=(0.78, 1.9), ylim=(0.7, 1.8), xlabel='photon energy (keV)'); a.set_xticks([0.8, 1.0, 1.2, 1.5, 1.8], ['0.8', '1.0', '1.2', '1.5', '1.8']); a.set_yticks([0.8, 1.0, 1.2, 1.4, 1.6]); a.minorticks_off(); a.grid(True, axis='y'); a.tick_params(length=0)


if __name__ == '__main__':
    data, out = sys.argv[1], sys.argv[2]; plt = mpl()
    fig = plt.figure(figsize=(9, 6.0), dpi=100); a = fig.add_axes([0.075, 0.125, 0.895, 0.655]); panel(a, json.load(open(f'{data}/numbers.json'))['telescopes'], 1.35)
    fig.text(0.04, 0.94, 'Only one camera sees this much soft light', fontsize=19, fontweight=600, color=INK, va='center')
    fig.text(0.04, 0.885, 'Light seen from the neutron star, divided by one common model. Bars: counting errors', fontsize=12.5, color=DIM, va='center')
    a.text(0.79, 0.725, 'pn light here is left out', fontsize=12, color=DIM); a.text(1.88, 1.075, 'model', fontsize=12, color=DIM, ha='right', va='bottom')
    h, l = a.get_legend_handles_labels(); a.legend(h[::-1], l[::-1], loc='upper right', fontsize=13, labelcolor=INK, borderaxespad=0.2)
    save_webp(fig_to_image(fig), f'{out}/telescopes.webp')
