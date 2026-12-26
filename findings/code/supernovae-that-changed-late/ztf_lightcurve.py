"""Zero level and means of the ZTF measurements of SN 2024pkt (standard library only).

Usage: python3 ztf_lightcurve.py        reads ztf_images.csv, writes ztf_means.csv
ZTF sees the galaxy in two fields (598 and 1594) with two different reference images, so the same
light gives slightly different numbers. The level of each field and colour before the explosion
(before MJD 60480) is taken off first. Images with an error above 10 microjansky or a seeing above
4 pixels are left out. The error of a mean is the scatter of its nights; the zero levels add theirs.
"""
import csv, math, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
PEAK = 60511.4                          # brightest ZTF r alert, 20 July 2024
SPANS = [(120, 150), (150, 185), (185, 215), (260, 290), (290, 315), (315, 350), (350, 400), (400, 450),
         (450, 480), (480, 515), (515, 560), (630, 660), (660, 690)]


def load(path=os.path.join(HERE, "ztf_images.csv")):
    rows = []
    for r in csv.DictReader(open(path)):
        r = dict(mjd=float(r["mjd"]), f=r["filter"], field=r["field"], s=float(r["flux_uJy"]),
                 e=float(r["error_uJy"]), q=float(r["seeing_pix"]))
        if r["e"] <= 10 and r["q"] <= 4:
            rows.append(r)
    return rows


def mean(v):
    """Weighted mean with a floor of 5 microjansky per image, and its error from the scatter."""
    w = [1 / (r["e"] ** 2 + 25) for r in v]
    m = sum(a * r["s"] for a, r in zip(w, v)) / sum(w)
    chi = sum(a * (r["s"] - m) ** 2 for a, r in zip(w, v)) / max(len(v) - 1, 1)
    return m, math.sqrt(max(1, chi) / sum(w))


def zero_levels(rows):
    out = {}
    for f in "rg":
        for field in ("598", "1594"):
            v = [r for r in rows if r["f"] == f and r["field"] == field and r["mjd"] < 60480]
            if len(v) < 5:
                continue
            med = st.median(r["s"] for r in v)
            v = [r for r in v if abs(r["s"] - med) < 30]
            out[f, field] = mean(v) + (len(v),)
    return out


def corrected(rows, zero):
    out = []
    for r in rows:
        if (r["f"], r["field"]) in zero:
            out.append(dict(r, s=r["s"] - zero[r["f"], r["field"]][0], day=r["mjd"] - PEAK))
    return out


def binned(c, f, a, b, field=None):
    v = [r for r in c if r["f"] == f and a <= r["day"] < b and field in (None, r["field"])]
    if len(v) < 2:
        return None
    m, e = mean(v)
    return sum(r["day"] for r in v) / len(v), m, e, len(v)


def mag(uJy):
    return 23.9 - 2.5 * math.log10(uJy)


if __name__ == "__main__":
    rows = load()
    zero = zero_levels(rows)
    for k, z in zero.items():
        print("zero level %s field %s: %.1f +- %.1f from %d images" % (*k, *z))
    c = corrected(rows, zero)
    with open(os.path.join(HERE, "ztf_means.csv"), "w") as h:
        h.write("filter,field,day_from,day_to,mean_day,flux_uJy,error_uJy,images,mag\n")
        for f in "rg":
            for field in (None, "598", "1594"):
                for a, b in SPANS:
                    m = binned(c, f, a, b, field)
                    if m:
                        h.write("%s,%s,%d,%d,%.0f,%.1f,%.1f,%d,%s\n" % (f, field or "both", a, b, *m, "%.2f" % mag(m[1]) if m[1] > 2 * m[2] else ""))
    print(open(os.path.join(HERE, "ztf_means.csv")).read())
