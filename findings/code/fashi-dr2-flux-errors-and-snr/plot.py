"""Draw the two review panels directly from audit.py summaries."""
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

D = Path(__file__).resolve().parent
assets = D.parents[1] / 'assets' / D.name
assets.mkdir(exist_ok=True)
df = pd.read_csv(D / 'profiles.csv')
res = pd.read_csv(D / 'releases.csv').iloc[1]
cut = pd.read_csv(D / 'cuts.csv').set_index('cut').loc[10]
ink, muted, rule, bg = '#123146', '#466073', '#bdcfd1', '#fafbf7'
new, old = '#bb4919', '#00766f'
plt.rcParams.update({'font.size': 13, 'text.color': ink, 'xtick.color': muted,
                     'ytick.color': muted, 'axes.labelcolor': ink})

for kind in ['flux', 'snr']:
    flux = kind == 'flux'
    fig = plt.figure(figsize=(7.2, 7.2), facecolor=bg)
    ax = fig.add_axes([.135, .20, .815, .61], facecolor=bg)
    fig.text(.065, .936, 'FASHI    /    H I  LINE CATALOGS', fontsize=11, weight='bold', color=muted)
    fig.text(.065, .868, 'How small is the flux error?' if flux else 'The smoothing width levels off',
             weight='bold', fontsize=21)
    ax.set_axisbelow(True)
    ax.grid(axis='y', color=rule, lw=.75)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.tick_params(which='both', length=0, pad=7)
    ax.set_xlim(0, 670)
    ax.set_xlabel('Line width at '+('20' if flux else '50')+'% of peak  (km/s)', labelpad=9)
    w = np.arange(2, 670)
    if flux:
        ax.set_yscale('log')
        ax.set_ylim(.77, 130)
        ax.set_yticks([1, 2, 4, 6.4, 10, 20, 40, 80], ['1','2','4','6.4','10','20','40','80'])
        ax.axhline(6.4, color=ink, ls='--', lw=1.3)
        ax.text(654, 5.3, 'One channel', color=ink, ha='right', va='top')
        ax.text(53, 1.46, f'{res.pct_below:.1f}% of DR2\nbelow one channel',
                color=new, weight='bold', va='center')
        ax.text(285, 76, 'DR1', color=old, weight='bold')
        ax.text(430, 11.2, 'DR2', color=new, weight='bold')
        ax.set_ylabel('Integrated flux error / rms  (km/s)', labelpad=9)
        foot = 'Color bands show the 10th to 90th percentiles.'
    else:
        ax.set_ylim(-3, 106)
        ax.axvline(400, color=muted, ls=':', lw=1.3)
        ax.plot(w, w/6.4, ls='--', color=ink, lw=1.5)
        ax.text(646, 86, 'Eq. 2', ha='right')
        ax.text(225, 52, 'DR1', color=old, weight='bold')
        ax.text(323, 14, 'DR2', color=new, weight='bold')
        ax.text(426, 36, '31.25 channels', color=new, weight='bold')
        ax.set_ylabel('Smoothing width from S/N  (channels)', labelpad=9)
        foot = f'Using Eq. 2 adds {int(cut.added):,} rows above S/N = 10.'
    for v, c in [(1, old), (2, new)]:
        p = df[(df.field == kind) & (df.release == v) & (df['count'] >= 20) & (df.width < 670)]
        if flux:
            ax.fill_between(p.width, p.q10, p.q90, color=c, alpha=.17, lw=0)
        ax.plot(p.width, p['median'], 'o-', color=c, mfc=c, mec=bg, mew=.65, lw=1.7, ms=6)
    fig.text(.065, .051, 'Medians in 20 km/s bins with at least 20 sources.\n'+foot,
             fontsize=11.5, color=muted, linespacing=1.3)
    fig.savefig(assets / (kind+'.png'), dpi=144, metadata={'Software': 'Matplotlib'})
    plt.close(fig)
