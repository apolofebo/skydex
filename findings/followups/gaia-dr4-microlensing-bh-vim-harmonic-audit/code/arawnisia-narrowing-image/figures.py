"""Produce two figures from the reduced data. No simulated sky image."""
from matplotlib.colors import LinearSegmentedColormap
import io
from PIL import Image
import matplotlib.pyplot as plt
from check import *
import matplotlib
matplotlib.use('Agg')
bg = '#090f1b'
pane = '#111b2e'
ink = '#eef4ff'
muted = '#a9bad0'
amber = '#ffb467'
blue = '#58ded3'
pink = '#ed87bf'
plt.rcParams.update({'font.size': 12, 'axes.edgecolor': '#334762', 'xtick.color': muted, 'ytick.color': muted,
                     'axes.labelcolor': ink, 'text.color': ink, 'axes.facecolor': pane, 'figure.facecolor': bg,
                     'axes.spines.top': False, 'axes.spines.right': False, 'axes.labelpad': 8})
dst = root.parents[1]/'assets'/root.name
dst.mkdir(exist_ok=True, parents=True)


def start(tag, title):
    f = plt.figure(figsize=(12, 9), dpi=130)
    f.text(.072, .935, tag, fontsize=12, color=blue, weight='bold')
    f.text(.072, .865, title, fontsize=24, weight='bold')
    return f


def grid(a):
    a.grid(color='#2b3951', linewidth=.7, alpha=.7)
    a.set_axisbelow(True)


def save(f, name):
    b = io.BytesIO()
    f.savefig(b, format='png')
    im = Image.open(b).convert('RGB')
    for q in [90, 85, 80, 73, 65]:
        im.save(dst/name, quality=q, method=6)
        if (dst/name).stat().st_size < 145000:
            break


g, a, cuts, slopes, inj, b, ci = diagnostics(False)
f = start('ARA W N I S I A'.replace('ARA ', 'A R A ') +
          '     /     GAIA DR4     •     729 CCD PROFILES', 'The image narrowed before peak light')
ax = f.add_axes([.103, .415, .834, .363])
grid(ax)
xx = np.linspace(0, 180, 500)
for h, c, label in zip(cuts[1:], [amber, blue], ['First 47 scans', 'Next 47 scans']):
    ax.scatter(h.theta % 180, h.net*1000, color=c,
               alpha=.8, s=36, edgecolor=bg, lw=.6)
    p = shape(h)
    ax.plot(xx, 1000*(p[1]+p[4]*np.cos(np.deg2rad(2*(xx-p[5])))),
            lw=2.5, c=c, label=label+'    %.3f px' % (p[4]))
ax.set_xlim(0, 180)
ax.set_xticks(np.arange(0, 181, 30))
ax.set_xlabel('Gaia scan direction  (degrees, modulo 180°)')
ax.set_ylabel('Excess width  (10⁻³ px)')
ax.legend(frameon=False, ncol=1, fontsize=11, loc='upper right')
f.text(.103, .275, 'Time-dependent change along the Gaia profile axis',
       size=15, weight='bold')
sm = f.add_axes([.103, .17, .834, .077])
sm.axvline(0, color=muted, lw=1)
sm.scatter(slopes*1000, np.linspace(-.38, .38,
           len(slopes)), s=19, c=muted, alpha=.85)
sm.errorbar(b[3]*1000, 0, xerr=[[1000*(b[3]-ci[0, 0])],
            [1000*(ci[-1, 0]-b[3])]], fmt='o', ms=8, lw=3, c=amber)
sm.text(18, 0, '47 nearby stars', va='center', color=muted)
sm.text(54, 0, 'Arawnisia', ha='right',
        va='center', color=amber, weight='bold')
sm.set_xlim(-20, 83)
sm.set_xticks([-20, 0, 20, 40, 60, 80])
sm.set_yticks([])
sm.set_ylim(-.5, .5)
f.text(.103, .072, 'Width coefficient four years before peak  (10⁻³ pixels)    •    95% observing-group bootstrap', size=11, color=muted)
save(f, 'width.webp')
z, p, w = photometry.check()
f = start('GAIA   /   ZTF   /   NEOWISE      •      GAIA DR4-ULENS-0263',
          'Three observatories, one brightening')
f.text(.1, .793, 'Gaia   /   94 scans before the event', size=14, weight='bold')
t = pd.read_csv(root/'target_ccds.csv')
cols = ['p'+str(j) for j in range(12)]
stamps = []
for e in a.epoch:
    r = t[t.epoch == e]
    stamps.append(
        np.median((r[cols].values-r.bg.values[:, None])/r.amp.values[:, None], axis=0))
ax = f.add_axes([.1, .604, .84, .158])
ax.imshow(np.asarray(stamps).T, aspect='auto', origin='lower', interpolation='nearest', vmin=0, vmax=.98,
          cmap=LinearSegmentedColormap.from_list('scan', [bg, '#283c75', '#885e9a', '#ef946b', '#fff4bd']))
ax.set_yticks([0, 5, 11], ['1', '6', '12'])
ax.set_ylabel('Sample')
ax.set_xticks([0, 23, 46, 70, 93], ['1', '24', '47', '71', '94'])
f.text(.1, .526, 'Each column is a median of 1D detector profiles, normalized by fitted amplitude. Ordered by time.', color=muted, size=10.7)
ax = f.add_axes([.1, .165, .84, .303])
grid(ax)
for j, (band, c, name) in enumerate([('zg', blue, 'ZTF g'), ('zr', pink, 'ZTF r')]):
    h = z[z.filtercode == band]
    ax.scatter(h.mjd-p[0], p[3+j]-h.mag, s=13,
               color=c, alpha=.73, label=name, lw=0)
tt = np.linspace(-320, 320, 1000)
ax.plot(tt, 2.5*np.log10(photometry.pspl(tt, 0, *p[1:3])), color=ink, lw=1.6)
h = w[w.star == 0]
ax.scatter(h.dt, h.bright, s=93, c=amber, marker='D',
           label='NEOWISE W1', edgecolor=bg, zorder=5)
ax.set_xlim(-310, 310)
ax.set_ylim(-.15, .8)
ax.set_ylabel('Brightening  (mag)')
ax.legend(frameon=False, loc='upper left', fontsize=10)
ax.set_xlabel('Days from the ZTF peak  (MJD 58721.76)')
f.text(.1, .052, 'The white line fits optical timing. Infrared data test the brightening independently of Gaia.', color=muted, size=11)
save(f, 'light.webp')
