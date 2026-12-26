import os
from pathlib import Path

root = Path(__file__).resolve().parent
os.chdir(root)
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from PIL import Image
from io import BytesIO
from blink import assets, display, normalize, stamps
from scipy.optimize import newton

plt.rcParams.update(
    {
        "font.size": 13,
        "text.color": "#e6edf8",
        "axes.labelcolor": "#acbfd9",
        "xtick.color": "#acbfd9",
        "ytick.color": "#acbfd9",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#425679",
        "axes.facecolor": "#080f20",
        "figure.facecolor": "#080f20",
    }
)
b = "#85dae9"
g = "#ffcd77"
dim = "#acbfd9"
f = plt.figure(figsize=(12, 7.6))
f.text(
    0.047,
    0.922,
    "2026 DS78    /    A backward orbit beyond Neptune",
    size=23,
    weight="bold",
)
f.text(
    0.047,
    0.863,
    "The object is now at 32 au. Its proposed path takes it inside Neptune’s orbit at perihelion.",
    size=14,
    color=dim,
)
a = f.add_axes([0.05, 0.105, 0.42, 0.68])
p = pd.read_csv("catalog.csv").iloc[0]
t = np.linspace(0, 2 * np.pi, 1000)
w, o, i = np.deg2rad([p.peri, p.node, p.i])
c, s = np.cos, np.sin


def orbit(t):
    r = p.a * (1 - p.e**2) / (1 + p.e * c(t))
    u = t + w
    return r * (c(o) * c(u) - s(o) * s(u) * c(i)), r * (
        s(o) * c(u) + c(o) * s(u) * c(i)
    )


for r in [10, 19.2, 30.1]:
    a.plot(r * c(t), r * s(t), color="#334865", lw=1.3)
a.plot(*orbit(t), color=b, lw=2, alpha=0.65)


def coords(times):
    mean = np.deg2rad(p.M0 + p.n * (np.asarray(times) - 61200))
    E = newton(lambda x: x - p.e * np.sin(x) - mean, mean)
    return orbit(np.arctan2(np.sqrt(1 - p.e * p.e) * s(E), c(E) - p.e))


x, y = coords(np.linspace(58244, 61138, 100))
a.plot(x, y, color=g, lw=6, solid_capstyle="round")
a.annotate(
    "",
    xy=coords(62850.0),
    xytext=(x[-2], y[-2]),
    arrowprops=dict(arrowstyle="-|>", color=g, lw=2, mutation_scale=18),
)
a.plot(0, 0, "o", color=g, ms=8)
a.text(2, -4, "Sun", size=11)
a.text(11, -29, "Neptune", color=dim, size=11)
a.text(-40, 31, "2018–26", color=g, weight="bold")
a.text(-40, -39, "Viewed from ecliptic north", size=11, color=dim)
a.set(aspect="equal", xlim=(-43, 43), ylim=(-43, 43))
a.axis("off")
a.text(
    0.04,
    1.01,
    "Inclination  142.43°",
    transform=a.transAxes,
    weight="bold",
    size=17,
    color=b,
)
r = pd.read_csv("omissions.csv")
a = f.add_axes([0.55, 0.43, 0.40, 0.315])
a.set_title("How far did each prediction miss?", loc="left", pad=15, weight="bold")
a.bar(range(len(r)), r.radial, color=[g] * 3 + [b] * 15, width=0.66, zorder=2)
a.set_ylim(0, 0.44)
a.set_yticks([0, 0.1, 0.2, 0.3, 0.4], ["0", "0.1″", "0.2″", "0.3″", "0.4″"])
a.grid(axis="y", alpha=0.2)
a.set_xticks([1, 8.5, 16], ["2018–20", "2025", "2026"])
a.tick_params(length=0, pad=9)
f.text(
    0.55, 0.315, "Each bar leaves one DECam night out of the fit.", color=dim, size=12
)
for j, i in enumerate([0, 1, 2, 5]):
    a = f.add_axes([0.55 + j * 0.104, 0.088, 0.092, 0.155])
    a.imshow(
        display(
            normalize(stamps.loc[r.file.iloc[i]].values.astype(float).reshape(51, 51))
        )
    )
    a.axis("off")
    a.set_title(
        pd.to_datetime(r.file.iloc[i][4:10], format="%y%m%d").strftime("%b %Y"),
        size=11.5,
        pad=4,
        color=g if i < 3 else b,
    )
f.text(
    0.55,
    0.038,
    "DECam   /   13.4″ fields centered on the predictions",
    size=11.5,
    color=dim,
)
buf = BytesIO()
f.savefig(buf, format="png", dpi=115)
Image.open(buf).convert("RGB").save(assets / "records.webp", quality=86, method=6)
