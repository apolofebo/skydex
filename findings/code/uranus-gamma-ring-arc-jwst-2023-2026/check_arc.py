"""Do the short waves (21 to 60 crests) of the gamma ring gather in one arc, and do the two families drift apart?
Plain Python, about 15 seconds. Input: gamma_waves.csv, wave heights and phases at six dates.
Phases: brightness = Re[height * exp(i * (m * x + phase))], x = longitude turning with the ring
(1147.33 degrees a day), equal to the inertial longitude on 2 February 2025 (JD 2460708.568074 TDB)."""
import cmath, csv, math, os, random
random.seed(1)
W = {}
for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gamma_waves.csv"))):
    if 21 <= int(r["m"]) <= 60:
        W.setdefault((r["date"], int(r["family_k"])), {})[int(r["m"])] = cmath.rect(float(r["height_percent"]), math.radians(float(r["phase_deg"])))
DATES = sorted({d for d, _ in W}); A, B = math.radians(135), math.radians(255); REF = "2025-02-02"
KERN = [1 / 3 + 0j] + [(cmath.exp(1j * d * B) - cmath.exp(1j * d * A)) / (1j * d) / (2 * math.pi) for d in range(1, 40)]
def share(waves):
    """share of the wave power inside 135 to 255 degrees (1/3 if spread evenly)"""
    inside = total = 0.0
    for w in waves:
        v = list(w.values()); total += sum(abs(z) ** 2 for z in v)
        inside += KERN[0].real * sum(abs(z) ** 2 for z in v)
        for d in range(1, len(v)):
            inside += 2 * (KERN[d] * sum(v[i + d] * v[i].conjugate() for i in range(len(v) - d))).real
    return inside / total
def envelope(w):
    p = []
    for x in range(0, 360, 2):
        p.append(abs(sum(z * cmath.exp(1j * m * math.radians(x)) for m, z in w.items())) ** 2)
    g = [math.exp(-0.5 * (2 * i / 10.0) ** 2) for i in range(-15, 16)]; s = sum(g)
    e = [math.sqrt(sum(g[i + 15] * p[(j + i) % 180] for i in range(-15, 16)) / s) for j in range(180)]
    a = sum(e) / 180; n = math.sqrt(sum((q - a) ** 2 for q in e)); return [(q - a) / n for q in e]
def shift(a, b):
    c = {d: sum(a[i] * b[(i + d) % 180] for i in range(180)) for d in range(-30, 31)}; d = max(c, key=c.get); return 2 * d, c[d]
def shuffled(w): return {m: abs(z) * cmath.exp(2j * math.pi * random.random()) for m, z in w.items()}
ref = {k: envelope(W[REF, k]) for k in (-1, 1)}
print("date        share in the arc, both families  chance   shift of slower / faster family (match)")
for d in DATES:
    s = share([W[d, -1], W[d, 1]]); hits = sum(share([shuffled(W[d, -1]), shuffled(W[d, 1])]) >= s for _ in range(1000))
    x = [shift(ref[k], envelope(W[d, k])) for k in (-1, 1)]
    print("%s  %.2f (even spread 0.33)               %s   %+d (%.2f) / %+d (%.2f) degrees" % (d, s, "<0.001" if hits == 0 else "%.3f" % (hits / 1000), *x[0], *x[1]))
