"""Offline audit and figure from the compact derived tables."""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent


def read(name):
    return pd.read_csv(root / "results" / (name + ".csv"))


a = read("weights").set_index("group")
v = a.loc["velocity"]
assert v.n == 423344 and a.n.sum() == 1337 * 1336 // 2
slope = v.xy / v.xx
assert abs(slope - 1) < 1e-6 and v.rms_049 / v.rms_unit > 1e6
m = read("examples")
assert np.allclose(m.released - m.background, m.isolated, atol=1e-12, rtol=0)
assert np.max(abs(m.isolated - m.velocity - m.duplicate)) < 3e-9
T = read("software")
assert np.allclose(T.observed, 0.004 * T.global_scale**2)
assert np.allclose(T.documented, 0.004 * (T.file_scale * T.global_scale) ** 2)
diag = read("diagonal")
beta = np.linalg.lstsq(diag[["twoMRS", "iLOS"]], diag.inferred, rcond=None)[0]
assert abs(beta - 1).max() < 1.0e-5
splits = read("splits")
assert ((splits.offdiagonal_slope - 1).abs() < 0.00001).all()
assert read("shuffles").shuffled_slope.abs().max() < 0.006
cc = read("crosschecks")
assert (cc.match_049 == 0).all()
print("Velocity slope", slope, "diagonal 2MRS, iLOS", beta)
print("Cross-release matches, within 1e-7 mag^2")
print(
    cc[["release", "offdiagonal_nonzero", "match_unit", "match_049"]].to_string(
        index=False
    )
)
alias = read("alias")
rd = read("reader")
assert (
    max(abs(alias.residual)) < 1.5e-11
    and (rd[rd["mode"] == "original"].executable == 0).all()
)
assert np.allclose(rd[rd["mode"] == "renamed"].executable, alias.direct[0])
print("Underscore test", alias.direct[0], "vs isolated", alias.residual[0])
fits = read("fits")
for model, k in [("flat LCDM", "Om"), ("flat wCDM", "w")]:
    fitted = fits[(fits["model"] == model) & (fits.cut == 0)].set_index("choice")
    print(
        model,
        k,
        fitted.loc["release", k],
        "to",
        fitted.loc["documented", k],
        "delta",
        fitted.loc["documented", k] - fitted.loc["release", k],
    )
print("Repeat statistic for release, documented scaling, common host term and both")
print(
    fits[(fits["model"] == "flat LCDM") & (fits.cut == 0)][
        ["choice", "full_repeat_chi2"]
    ].to_string(index=False)
)

if __name__ == "__main__":
    plt.rcParams.update(
        {
            "font.size": 11,
            "font.family": "DejaVu Sans",
            "axes.spines.right": False,
            "axes.spines.top": False,
            "axes.labelcolor": "#20354c",
            "text.color": "#20354c",
            "xtick.color": "#20354c",
            "ytick.color": "#20354c",
        }
    )
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.6, 4.4))
    fig.subplots_adjust(bottom=0.19, left=0.085, right=0.98, wspace=0.30, top=0.82)
    col = "#126a71"
    opt = "#b55021"
    alternate = "#5a6e8e"
    ax.set_title("Synthetic file in SNANA", loc="left", fontweight="bold", pad=13)
    x = np.linspace(0, 2, 91)
    ax.plot(x, x * x, color=opt, ls="--", lw=2, label="Documented scale²")
    test = T[(T.global_scale == 1) & (T.source == "jul")]
    ax.plot(
        test.file_scale,
        test.observed / 0.004,
        "o-",
        color=col,
        lw=1.7,
        ms=7,
        label="July and December code",
    )
    ax.set_xticks([0, 0.7, 1, 1.5, 2])
    ax.set_xlabel("Configured file scale")
    ax.set_ylabel("Output / input covariance")
    ax.set_ylim(-0.08, 4.2)
    ax.legend(loc="upper left", frameon=False, fontsize=9.6)
    ax.vlines(0.7, 0.49, 1, color=alternate, ls=":")
    ax.scatter([0.7], [0.49], color=opt, zorder=4)
    ax.annotate("0.49", (0.7, 0.49), (0.80, 0.11), color=opt, fontsize=10)
    bx.set_title("Unite velocity covariance", loc="left", fontweight="bold", pad=13)
    ex = m[(m.duplicate == 0) & (m.velocity != 0)]
    x = np.array([-22.0, 22.0])
    bx.plot(x, x * 0.49, "--", color=opt, label="Scale 0.7 squared")
    bx.scatter(
        ex.velocity * 1000,
        ex.isolated * 1000,
        s=18,
        color=col,
        alpha=0.68,
        label="Recovered from Unite",
        zorder=4,
    )
    bx.set_xlim(-20, 20)
    bx.set_ylim(-20, 20)
    bx.set_xlabel("External file  (10⁻³ mag²)")
    bx.set_ylabel("Recovered term  (10⁻³ mag²)")
    bx.set_xticks([-20, -10, 0, 10, 20])
    bx.set_yticks([-20, -10, 0, 10, 20])
    bx.legend(loc="upper left", frameon=False, fontsize=9.5)
    bx.text(
        0.97,
        0.035,
        "423,344 entries\nSlope 1.000000",
        transform=bx.transAxes,
        ha="right",
        va="bottom",
        color=col,
    )
    out = root.parents[1] / "assets" / root.name / "weights.png"
    if not out.parent.exists():
        out = root / "weights.png"
    fig.savefig(out, dpi=140, bbox_inches="tight", facecolor="white")
