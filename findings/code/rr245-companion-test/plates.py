"""Render the HST comparison and orbit/injection checks from the numerical products."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle
from PIL import Image
import numpy as np, pandas as pd
from detection import ROOT, get
from control import compare, REF
import argparse
from pathlib import Path

BG = "#090f1d"
MUTED = "#9caec6"
FG = "#f2f6ff"
GOLD = "#ffbf74"
CYAN = "#65dfd8"
PINK = "#e68fa2"
GRID = "#25334b"
DARK = "#0b1626"
CM = LinearSegmentedColormap.from_list(
    "stellar",
    [
        "#050916",
        "#0d1933",
        "#243d64",
        "#533674",
        "#ad4672",
        "#ed7155",
        "#ffbe6d",
        "#fff8c7",
        "#ffffff",
    ],
)


def canvas():
    return plt.figure(figsize=(9, 9), dpi=120, facecolor=BG)


def label(f, x, y, s, size=14, c=FG, b=False, ha="left"):
    f.text(
        x,
        y,
        s,
        fontsize=size,
        color=c,
        weight="bold" if b else "normal",
        ha=ha,
        va="center",
    )


def snap(f):
    f.canvas.draw()
    im = Image.fromarray(np.asarray(f.canvas.buffer_rgba())[:, :, :3].copy())
    plt.close(f)
    return im


def view(varda, z, sub):
    bands = (z[[0, 1, 6, 7]], z[[2, 3, 4, 5]]) if varda else (z[:3], z[3:])
    if sub:
        a = np.minimum(*[np.median(v - v[:, ::-1, ::-1], axis=0) for v in bands])
    else:
        a = np.median(z, axis=0)
    return np.arcsinh(np.maximum(0, a) / 0.013)


def first(k, sub, images, control):
    """Keep a real binary next to each visit, using identical angular and color scales."""
    f = plt.figure(figsize=(8, 6), dpi=120, facecolor=BG)
    for j, z in enumerate((images[6 * k : 6 * k + 6], control)):
        a = f.add_axes([j * 0.5 + 0.001, 0, 0.498, 1])
        a.axis("off")
        a.imshow(
            view(j, z, sub),
            origin="lower",
            extent=[-1.105, 1.105, -1.105, 1.105],
            interpolation="bilinear",
            cmap=CM,
            vmin=0,
            vmax=3.25 if sub else 5.0,
        )
        a.set_xlim(0.4, -0.4)
        a.set_ylim(-0.6, 0.6)
        if j:
            a.add_patch(Circle(REF, 0.086, ec=GOLD, lw=1.6, fill=False))
        label(
            f,
            0.275 + 0.45 * j,
            0.91,
            ["RR245", "Varda + Ilmarë"][j],
            15,
            GOLD if j else FG,
            True,
            "center",
        )
    title = ["27 Oct 2020", "10 Nov 2020"][k]
    label(f, 0.275, 0.092, title, 12, MUTED, True, "center")
    label(f, 0.725, 0.092, "1 Sep 2010", 12, MUTED, True, "center")
    if sub:
        label(f, 0.5, 0.805, "Residuals", 13, CYAN, True, "center")
    return snap(f)


def second():
    f = canvas()
    label(f, 0.06, 0.94, "2015 RR245    /    ORBIT TEST", 12, CYAN, True)
    label(f, 0.06, 0.854, "Could a moon hide twice?", 28, FG, True)
    label(
        f,
        0.06,
        0.788,
        "Smallest possible separation at the better of the two visits",
        14,
        FG,
    )
    axes = f.add_axes([0.155, 0.515, 0.78, 0.212], facecolor=BG)
    q = pd.read_csv(ROOT / "examples.csv")
    axes.axhspan(0.12, 0.31, color="#0e313e")
    axes.axhline(0.12, color=MUTED, ls="--", lw=1.05)
    for j, c in enumerate([CYAN, GOLD, PINK]):
        k = ["e0.00", "e0.15", "e0.45"][j]
        axes.plot(q.period, q[k], c=c, lw=2.1)
        label(
            f,
            [0.15, 0.42, 0.70][j],
            0.397,
            ["—  Circular", "—  e = 0.15", "—  e = 0.45"][j],
            12.5,
            c,
            True,
        )
    axes.set(xlim=(20, 120), ylim=(-0.01, 0.30))
    axes.set_yticks([0, 0.12, 0.24], ["0″", "0.12″", "0.24″"])
    axes.set_xticks([20, 40, 60, 80, 100, 120])
    axes.text(22, 0.158, "Tested scales", color=FG, fontsize=11)
    label(
        f,
        0.54,
        0.445,
        "Orbital period in days   ·   Example mass 10²⁰ kg",
        11.8,
        MUTED,
        False,
        "center",
    )
    label(f, 0.06, 0.316, "2,048 of 2,048 test moons recovered", 15, FG, True)
    p = f.add_axes([0.155, 0.126, 0.78, 0.145], facecolor=BG)
    t = pd.read_csv(ROOT / "orbits.csv")
    p.scatter(t.period, t.score * 100, s=5, alpha=0.38, c=CYAN, edgecolors="none")
    p.axhline(8, color=GOLD, lw=1.3, ls="--")
    p.text(84.5, 6.2, "Threshold", fontsize=11, color=GOLD, ha="right", va="top")
    p.set_xlim(55, 85)
    p.set_ylim(0, 26)
    p.set_xticks(np.arange(55, 86, 5))
    p.set_yticks([0, 8, 20], ["0%", "8%", "20%"])
    label(
        f,
        0.54,
        0.058,
        "Period in days   ·   Joint peak for a companion 1.75 mag fainter",
        11,
        MUTED,
        False,
        "center",
    )
    for a in (axes, p):
        a.set_axisbelow(True)
        a.spines[:].set_visible(False)
        a.tick_params(axis="both", colors=MUTED, labelsize=11, width=0)
        a.grid(axis="y", color=GRID, lw=0.5)
    return snap(f)


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    _, imgs, _ = get()
    _, control = compare()
    frames = []
    for k in range(2):
        for sub in [False, True]:
            frames.append(first(k, sub, imgs, control))
    for name, seq in [("hubble", frames), ("geometry", [second()])]:
        p = out / (name + ".webp")
        for quality in [91, 88, 84, 80, 75, 70, 64, 58, 52]:
            seq[0].save(
                p,
                save_all=True,
                append_images=seq[1:],
                duration=[2100, 1500, 2100, 1500] if len(seq) == 4 else 2400,
                loop=0,
                method=6,
                quality=quality,
            )
            if p.stat().st_size < 148800:
                break
        print(name, quality, p.stat().st_size)
        assert p.stat().st_size < 148800


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=ROOT.parents[1] / "assets" / ROOT.name)
    main(ap.parse_args().out)
