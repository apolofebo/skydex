"""Recomputes the numbers quoted in the entry from the tables of this folder. Standard library only, one to two minutes.
Period = best single sine (constant + sine) through 4-day means (3 days for plates) of one instrument between two dates;
for OGLE-LMC-LPV-66916, whose pulse has two maxima, a sine and its double frequency (column waves of windows.csv).
Error = half the range that holds 68 % of the periods found when blocks of 20 days are drawn again at random.
Usage: python3 verify.py"""
import csv, math, os, random, sys; sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, D)
R = lambda f: list(csv.DictReader(open(D + f)))
bad = []
def check(what, got, want, tol, f='%.4g'):
    ok = abs(got - want) <= tol; print(('ok    ' if ok else 'WRONG ') + what + ': ' + f % got + ('' if ok else '   quoted %s' % want))
    if not ok: bad.append(what)
year = lambda t: 2000 + (t + 2450000 - 2451545) / 365.25
jd = lambda y: (y - 2000) * 365.25 + 1545

def means(rows, width):
    b = {}
    for r in rows: b.setdefault(math.floor(float(r['jd_minus_2450000']) / width), []).append((float(r['jd_minus_2450000']), float(r['value'])))
    return [(sum(x[0] for x in v) / len(v), sum(x[1] for x in v) / len(v)) for _, v in sorted(b.items())]

def scan(p, lo, hi, resample=200):
    """period, error, scatter around the sine, scatter of the data"""
    t0 = sum(x[0] for x in p) / len(p); span = p[-1][0] - p[0][0]; y0 = sum(x[1] for x in p) / len(p); t = [x[0] - t0 for x in p]; y = [x[1] - y0 for x in p]; n = len(p)
    step = .01 / span; F = [1 / hi + i * step for i in range(int((1 / lo - 1 / hi) / step) + 1)]
    C = {}
    def terms(f):
        if f not in C: c = [math.cos(2 * math.pi * f * u) for u in t]; s = [math.sin(2 * math.pi * f * u) for u in t]; C[f] = [(a, b, a * a, b * b, a * b, a * v, b * v) for a, b, v in zip(c, s, y)]
        return C[f]
    def rest(f, w):
        N = sum(w); Sc = Ss = Cc = SS = CS = Yc = Ys = 0.
        for q, k in zip(terms(f), w):
            if k: Sc += k * q[0]; Ss += k * q[1]; Cc += k * q[2]; SS += k * q[3]; CS += k * q[4]; Yc += k * q[5]; Ys += k * q[6]
        Y = sum(k * v for k, v in zip(w, y)); a = Cc - Sc * Sc / N; b = SS - Ss * Ss / N; c = CS - Sc * Ss / N; u = Yc - Sc * Y / N; v = Ys - Ss * Y / N; d = a * b - c * c
        return sum(k * z * z for k, z in zip(w, y)) - Y * Y / N - ((u * u * b - 2 * u * v * c + v * v * a) / d if d > 1e-9 else 0)
    def lowest(G, w):
        q = [rest(f, w) for f in G]; i = min(range(len(G)), key=q.__getitem__); f = G[i]
        if 0 < i < len(G) - 1: f += (G[i + 1] - G[i]) / 2 * (q[i - 1] - q[i + 1]) / (q[i - 1] - 2 * q[i] + q[i + 1])
        return f, q[i]
    best, q = lowest(F, [1] * n); near = [f for f in F if abs(f / best - 1) < .15][::4]; block = [math.floor(x[0] / 20) for x in p]; B = sorted(set(block)); rng = random.Random(1225); out = []
    for _ in range(resample):
        k = {}
        for b in (rng.choice(B) for _ in B): k[b] = k.get(b, 0) + 1
        w = [k.get(b, 0) for b in block]; out.append(1 / lowest(near, w)[0])
    out.sort(); return 1 / best, (out[int(.84 * resample)] - out[int(.16 * resample)]) / 2, math.sqrt(q / n), math.sqrt(sum(v * v for v in y) / n)

def scan2(p, lo, hi, resample=200):
    """the same with a sine and its double frequency; sums are kept per block of 20 days"""
    t0 = sum(x[0] for x in p) / len(p); span = p[-1][0] - p[0][0]; y0 = sum(x[1] for x in p) / len(p); n = len(p); step = .01 / span; F = [1 / hi + i * step for i in range(int((1 / lo - 1 / hi) / step) + 1)]
    block = [math.floor(x[0] / 20) for x in p]; B = sorted(set(block)); K = {}
    def sums(f):
        if f not in K:
            q = K[f] = {b: [0.] * 36 for b in B}
            for (t, y), b in zip(p, block):
                a = 2 * math.pi * f * (t - t0); z = (1., math.cos(a), math.sin(a), math.cos(2 * a), math.sin(2 * a), y - y0); s = q[b]
                for i in range(6):
                    for j in range(6): s[6 * i + j] += z[i] * z[j]
        return K[f]
    def rest(f, k):
        q = sums(f); M = [[sum(m * q[b][6 * i + j] for b, m in k.items()) for j in range(6)] for i in range(6)]
        for i in range(5):
            if M[i][i] < 1e-9: continue
            for l in range(i + 1, 6):
                g = M[l][i] / M[i][i]
                for j in range(i, 6): M[l][j] -= g * M[i][j]
        return M[5][5]
    def lowest(G, k):
        q = [rest(f, k) for f in G]; i = min(range(len(G)), key=q.__getitem__); f = G[i]
        if 0 < i < len(G) - 1: f += (G[i + 1] - G[i]) / 2 * (q[i - 1] - q[i + 1]) / (q[i - 1] - 2 * q[i] + q[i + 1])
        return f, q[i]
    best, q = lowest(F, {b: 1 for b in B}); near = [f for f in F if abs(f / best - 1) < .15][::4]; rng = random.Random(1225); out = []
    for _ in range(resample):
        k = {}
        for b in (rng.choice(B) for _ in B): k[b] = k.get(b, 0) + 1
        out.append(1 / lowest(near, k)[0])
    out.sort(); return 1 / best, (out[int(.84 * resample)] - out[int(.16 * resample)]) / 2, math.sqrt(q / n), math.sqrt(sum((x[1] - y0) ** 2 for x in p) / n)

if __name__ == '__main__':
    P = {}; rows = []
    for w in R('windows.csv'):
        a, b = jd(float(w['from'])), jd(float(w['to'])); width = 3 if w['instrument'] == 'Harvard' else 4
        p = [x for x in means([r for r in R(w['file']) if r['instrument'] == w['instrument'] and r['band'] == w['band']], width) if a <= x[0] < b]
        per, err, res, tot = (scan2 if w['waves'] == '2' else scan)(p, float(w['shortest']), float(w['longest'])); P[w['key']] = (per, err, year(sum(x[0] for x in p) / len(p)))
        print('%-8s %-24s %-8s %.1f to %.1f  %3d points  period %.1f +- %.1f d   scatter %.2f, before the sine %.2f' % (w['key'], w['star'], w['instrument'] + ' ' + w['band'][:1], year(p[0][0]), year(p[-1][0]), len(p), per, err, res, tot))
        rows.append([w['key'], w['star'], w['instrument'], w['band'], '%.1f' % year(p[0][0]), '%.1f' % year(p[-1][0]), '%.2f' % P[w['key']][2], len(p), '%.1f' % per, '%.1f' % err])
    with open(D + 'periods.csv', 'w', newline='') as f: W = csv.writer(f, lineterminator='\n'); W.writerow('key,star,instrument,band,first_year,last_year,mean_year,points,period_days,error_days'.split(',')); W.writerows(rows)
    import quoted; quoted.run(P, R, check)
    print('\n' + ('ALL QUOTED NUMBERS REPRODUCED' if not bad else 'NOT REPRODUCED: ' + '; '.join(bad)))
