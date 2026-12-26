"""Regenerate the plate from local PSF response grids, or append --pixels to measure them."""

import sys
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib as mpl

mpl.use("Agg")
from matplotlib import pyplot as plt
from scipy.ndimage import zoom
from PIL import Image


def grids():
    import vst

    north, east = np.mgrid[-25:26, -25:26] * 0.2
    vst.shifts = np.vstack([vst.shifts[:4096], np.c_[east.ravel(), north.ravel()]])
    data = {}
    for row in pd.read_csv("vst.csv").sort_values("mjd").itertuples():
        if row.filter[0] in "gri":
            res, q = vst.one(row)
            data[str(row.key)] = q["response"][4096:]
    table = pd.DataFrame(data)
    assert table.notna().all().all()
    table.to_csv("maps.csv", index=False, float_format="%.5f")


if "--pixels" in sys.argv:
    grids()
dest = (
    Path(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1] != "--pixels" else Path(".")
)
dest.mkdir(exist_ok=True, parents=True)
table = pd.read_csv("maps.csv")
maps = table.values.T.reshape(-1, 51, 51)
stack = maps.clip(-4, 4).mean(0)
print(
    "mean at center",
    stack[25, 25],
    "peak",
    stack.max(),
    np.unravel_index(stack.argmax(), stack.shape),
)
cmap = mpl.colors.LinearSegmentedColormap.from_list(
    "light",
    ["#05091b", "#122345", "#295485", "#438cb1", "#90ddd4", "#ffde8d", "#fffce6"],
)


def save_map(data, name, lo, hi):
    fine = zoom(data[::-1, ::-1], 512 / 51, order=3)
    rgb = cmap(np.clip((fine - lo) / (hi - lo), 0, 1), bytes=True)
    Image.fromarray(rgb[:, :, :3]).save(dest / (name + ".webp"), quality=94, method=6)


save_map(stack, "cutout", -0.8, 2.45)
bg = "#081425"
white = "#eef6ff"
muted = "#a7bbd1"
gold = "#ffd682"
aqua = "#72dbca"
mpl.rcParams.update(
    {
        "text.color": white,
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "figure.facecolor": bg,
        "axes.facecolor": bg,
        "xtick.color": muted,
        "ytick.color": muted,
        "axes.spines.top": False,
        "axes.spines.left": False,
        "axes.spines.right": False,
        "axes.spines.bottom": False,
    }
)
f = plt.figure(figsize=(12, 8), dpi=120)


def label(x, y, t, size=12, col=white, bold=False, align="left"):
    f.text(
        x, y, t, fontsize=size, color=col, weight="bold" if bold else "normal", ha=align
    )


label(0.046, 0.931, "Testing one path across six nights", 24, white, True)
label(
    0.046,
    0.879,
    "2026 GC24    /    VST ATLAS     •     10″ PSF response maps     •     north up, east left     •     ticks mark the prediction",
    12,
    muted,
)
for i, (m, t) in enumerate(zip(maps, table)):
    ax = f.add_axes([0.045 + i * 0.154, 0.633, 0.139, 0.209])
    ax.imshow(
        m[:, ::-1], origin="lower", cmap=cmap, vmin=-2, vmax=4, interpolation="bicubic"
    )
    for side in [-1, 1]:
        ax.plot(25 + side * np.array([6, 10]), [25] * 2, c=white, lw=1.4)
        ax.plot([25] * 2, 25 + side * np.array([6, 10]), c=white, lw=1.4)
    ax.set_axis_off()
    label(
        0.114 + i * 0.154,
        0.599,
        pd.Timestamp(t).strftime("%d %b %Y") + "  " + list("irggrg")[i],
        11,
        muted,
        False,
        "center",
    )
    label(0.114 + i * 0.154, 0.556, f"{m[25,25]:+.2f}", 14, aqua, True, "center")
label(0.046, 0.477, "Two exposures per night", 16, white, True)
label(0.046, 0.437, "Raw g and r frames, in exposure order", 11, muted)
raw = pd.read_csv("splits.csv").values.reshape(-1, 5, 2)
for j, name in enumerate(
    ["13 Jan 2019", "29 Mar 2019", "03 May 2019", "29 May 2019", "17 Mar 2020"]
):
    y = 0.373 - 0.058 * j
    label(0.048, y, name, 11)
    for k in range(2):
        val = raw[0, j, k]
        col = aqua if val == raw[0, j].min() else muted
        x = 0.185 + k * 0.159
        label(x, y, "%.2f" % val, 11, col, True)
        f.add_artist(
            mpl.lines.Line2D(
                [x + 0.048, x + 0.048 + 0.022 * val],
                [y + 0.007] * 2,
                transform=f.transFigure,
                lw=5,
                c=col,
                solid_capstyle="round",
            )
        )
label(0.047, 0.069, "Only the weaker exposure counts in this test.", 11, aqua)
label(0.54, 0.477, "How often do shifted paths match?", 16, white, True)
z = np.clip(raw, -4, 4).min(2).mean(1)
z = z[np.isfinite(z)]
ax = f.add_axes([0.54, 0.185, 0.423, 0.223])
ax.hist(z[1:], bins=np.arange(-2.4, 1.91, 0.08), color="#397fa5", rwidth=0.9)
ax.axvline(z[0], c=gold, lw=2)
ax.set(xlim=(-2.42, 2), xticks=[-2, -1, 0, 1, 2], yticks=[])
ax.text(
    z[0] - 0.08,
    0.78 * ax.get_ylim()[1],
    f"Predicted\n{z[0]:.2f}",
    ha="right",
    color=gold,
    weight="bold",
)
label(0.54, 0.109, "Mean of five nightly minima  /  local scale units", 11, muted)
label(
    0.54,
    0.069,
    f"{sum(z[1:]>=z[0])} of {len(z)-1:,} usable translations reached this mean.",
    11,
    gold,
    True,
)
f.savefig(dest / "pairs.webp", pil_kwargs={"quality": 89, "method": 6})

# A fixed-scale sequence at the orbit prediction. These are matched-filter
# responses at trial positions. Individual frames are not centroid measurements.
from PIL import ImageDraw, ImageFont
from matplotlib.font_manager import FontProperties, findfont
def font(size):
    return ImageFont.truetype(findfont(FontProperties(family="DejaVu Sans",weight="bold")),size)
records=pd.read_csv("vst-results.csv").set_index("date")
frames=[]
for i,data in enumerate([stack,*maps]):
    # Common clipped range. All coordinates are offsets from the predicted motion.
    fine=zoom(data[::-1,::-1],512/51,order=3)
    img=Image.fromarray(cmap(np.clip((fine+1.7)/5,0,1),bytes=True)[:,:,:3])
    draw=ImageDraw.Draw(img,"RGBA")
    draw.rectangle((0,0,511,56),fill=(4,14,31,219))
    draw.rectangle((0,465,511,511),fill=(4,14,31,219))
    draw.text((16,16),"2026 GC24",fill=white,font=font(21))
    if i:
        key=table.columns[i-1]; row=records.loc[int(key)]
        tag=pd.to_datetime(key).strftime("%d %b %Y")+"   /   "+row.band
    else:tag="Six nights combined"
    draw.text((496,17),tag,anchor="ra",fill=aqua,font=font(19))
    draw.text((15,479),"VST ATLAS    /    Response map",font=font(16),fill=white)
    draw.text((496,479),"10″ across",font=font(16),anchor="ra",fill=white)
    for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)]:
        pts=[(256+dx*k,256+dy*k) for k in [41,62]]
        draw.line(pts,fill=(0,0,0,180),width=5)
        draw.line(pts,fill=white,width=2)
    frames.append(img)
for quality in [87,80,73,65]:
    path=dest/"cutout.webp"
    frames[0].save(path,format="WEBP",save_all=True,append_images=frames[1:],duration=[2850]+[1320]*6,loop=0,quality=quality,method=6)
    if path.stat().st_size<149000:break
assert path.stat().st_size<149000 and Image.open(path).n_frames==7
