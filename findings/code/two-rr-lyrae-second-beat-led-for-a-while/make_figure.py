"""Draws the figure from j194314/seasons.csv and j083402/seasons.csv.   python3 make_figure.py out.webp   (matplotlib, pillow)"""
import csv, os, sys
import matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); BLUE, ORANGE, INK, GREY = '#2a78d6', '#eb6834', '#191919', '#5f6368'
plt.rcParams.update({'font.size': 17, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#9aa0a6', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': GREY, 'ytick.color': GREY})
rows = lambda d: list(csv.DictReader(open(os.path.join(H, d, 'seasons.csv'))))
fig = plt.figure(figsize=(8, 10.4))
fig.text(.02, .966, 'Two stars led for a while by a second beat', fontsize=21.5, fontweight='bold')
fig.text(.02, .934, 'Strength of each beat per season (full height, in mag)', fontsize=17, color=GREY)
L = fig.add_axes([0, .885, 1, .034]); L.axis('off'); L.set_xlim(0, 1); L.set_ylim(0, 1)
for x, c, m, n in ((.035, BLUE, 's', 'usual beat'), (.35, ORANGE, 'o', 'second beat')): L.plot([x], [.5], m, color=c, ms=13); L.text(x + .028, .5, n, fontsize=18, va='center')
STARS = (('j194314', 'telescope', 'PS1-3PI J194314.20+014633.2', '0.3125 and 0.3212 days', (('atlas', 'ATLAS'), ('ztf', 'ZTF')), ('usual', 'visitor'), (2018.2, 2018.95), 'second beat\nleads in 2018', .485),
         ('j083402', 'survey', 'CSS J083402.0+342405', '0.3442 and 0.3523 days', (('asassn', 'ASAS-SN'), ('ztf', 'ZTF')), ('main', 'side'), (2018.2, 2021.2), 'second beat\nleads', .045))
for d, key, name, beats, tels, cols, (x0, x1), note, y0 in STARS:
    a = fig.add_axes([.095, y0, .885, .30]); a.set_axisbelow(True); a.grid(axis='y', color='#e8eaed', lw=1); a.axvspan(x0, x1, color=ORANGE, alpha=.13, lw=0, zorder=0)
    fig.text(.02, y0 + .352, name, fontsize=18.5, fontweight='bold'); fig.text(.02, y0 + .322, beats, fontsize=16.5, color=GREY)
    for tel, label in tels:
        r = sorted((q for q in rows(d) if q[key] == tel), key=lambda q: float(q['mean_year'])); x = [float(q['mean_year']) for q in r]; hollow = tel == 'ztf'
        for k, c, m in zip(cols, (BLUE, ORANGE), 'so'):
            a.errorbar(x, [float(q[k]) for q in r], [float(q[k + '_err']) for q in r], fmt=m + ('--' if hollow else '-'), color=c, ms=9.5, lw=1.8, mfc='white' if hollow else c, mec=c if hollow else 'white', mew=2.2 if hollow else 1.2, elinewidth=1.8, zorder=4 if hollow else 3)
    a.set_xlim(2013.4, 2027); a.set_ylim(0, .56); a.set_yticks([0, .2, .4]); a.set_xticks(range(2014, 2027, 2))
    a.text((x0 + x1) / 2, .552, note, fontsize=15.5, ha='center', va='top', color='#a8431a')
    K = [plt.Line2D([], [], marker='s', ls='-', color=GREY, ms=9.5, mec='white', label=tels[0][1]), plt.Line2D([], [], marker='s', ls='--', color=GREY, ms=9, mfc='white', mew=2.2, label='ZTF')]
    fig.legend(handles=K, frameon=False, fontsize=16.5, ncol=2, loc='upper right', bbox_to_anchor=(.99, y0 + .349), handlelength=1.8, handletextpad=.4, columnspacing=1.2, borderaxespad=0)
out = sys.argv[1]; png = out[:-5] + '.png'; fig.savefig(png, dpi=125); Image.open(png).convert('RGB').save(out, 'WEBP', quality=88); print(os.path.getsize(out))
