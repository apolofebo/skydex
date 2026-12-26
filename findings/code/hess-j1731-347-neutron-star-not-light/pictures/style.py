"""Shared look of the pictures: fonts, colours, small helpers."""
import glob, io
import numpy as np
from PIL import Image, ImageFont

BG, INK, DIM, RULE = '#14120a', '#f3f2ee', '#a5a294', '#3a372b'          # surface, text, secondary text, hairlines
BLUE, ORANGE, AQUA, GREY = '#338ced', '#e76624', '#00a888', '#8c897d'   # series colours for a dark surface


def font(size, weight='Regular'):
    """Inter if it is installed, otherwise matplotlib's own sans serif"""
    f = glob.glob(f'/usr/share/fonts/**/Inter-{weight}.otf', recursive=True)
    if not f:
        import matplotlib; f = [matplotlib.get_data_path() + f'/fonts/ttf/DejaVuSans{"-Bold" if weight != "Regular" else ""}.ttf']
    return ImageFont.truetype(f[0], size)


def heat(v):
    """dark to light glow scale; v in 0..1, returns 8-bit RGB"""
    p = np.array([0, .12, .28, .45, .62, .80, 1.0])
    c = np.array([(6, 5, 12), (26, 16, 58), (82, 24, 110), (170, 38, 92), (236, 92, 44), (253, 178, 74), (255, 250, 226)], float)
    return np.stack([np.interp(v, p, c[:, k]) for k in range(3)], -1).round().astype(np.uint8)


def save_webp(im, path, limit=150_000):
    """largest quality that stays under the size limit"""
    for q in (92, 88, 82, 76, 70, 60, 50):
        b = io.BytesIO(); im.convert('RGB').save(b, 'WEBP', quality=q, method=6)
        if b.tell() <= limit: break
    open(path, 'wb').write(b.getvalue()); print(path.split('/')[-1], im.size, f'q{q} {b.tell() / 1000:.0f} kB')


def mpl():
    """matplotlib with the same look"""
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib import font_manager as fm
    for f in glob.glob('/usr/share/fonts/**/Inter-*.otf', recursive=True): fm.fontManager.addfont(f)
    plt.rcParams.update({'font.family': 'Inter' if any(f.name == 'Inter' for f in fm.fontManager.ttflist) else 'DejaVu Sans', 'font.size': 13, 'text.color': INK, 'axes.labelcolor': DIM, 'xtick.color': DIM, 'ytick.color': DIM,
                         'axes.edgecolor': RULE, 'axes.facecolor': BG, 'figure.facecolor': BG, 'savefig.facecolor': BG, 'axes.spines.top': False, 'axes.spines.right': False,
                         'axes.grid': False, 'grid.color': '#2b281e', 'grid.linewidth': 1, 'axes.axisbelow': True, 'legend.frameon': False, 'svg.fonttype': 'none'})
    return plt


def fig_to_image(fig):
    fig.canvas.draw(); return Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3])
