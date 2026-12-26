"""How large a wave can the companion make, how hot is it, and could a normal donor do it? (needs numpy, scipy; seconds)
0) Last test, without a disc model: how much red light can the companion give before it alone outshines the star at 3.4 microns (W1)?
1) Light of a star that fills its Roche lobe around the orbit: own surface model, gravity darkening 0.08, limb darkening 0.6.
2) Two sources of light, companion (colours of normal dwarfs) plus a disc (black body), against BP-RP, G-W1 and G-W2 corrected for
   dust, E(B-V) 0.075. Dwarf table: Pecaut and Mamajek (2013, ApJS 208, 9; version on E. Mamajek's page), rounded."""
import numpy as np
from scipy.optimize import brentq
#              T     R   BP-RP G-RP  M_G   M_Ks  Ks-W1    (M5, M4, M3, M2, M1, M0, K9, K7, K6, K5, K4, K3)
D = np.array([[3060, .196, 3.35, 1.33, 12.45, 8.20, .210], [3210, .274, 2.94, 1.24, 11.21, 7.36, .180], [3430, .361, 2.50, 1.13, 10.05, 6.55, .150],
              [3560, .446, 2.23, 1.06, 9.29, 5.98, .140], [3660, .501, 2.09, 1.00, 8.82, 5.64, .130], [3850, .588, 1.84, .92, 8.16, 5.15, .120],
              [3930, .608, 1.79, .90, 8.03, 5.01, .117], [4100, .630, 1.70, .86, 7.57, 4.81, .110], [4300, .669, 1.53, .79, 7.02, 4.56, .101],
              [4440, .701, 1.43, .74, 6.83, 4.397, .092], [4600, .713, 1.34, .70, 6.53, 4.247, .087], [4830, .755, 1.21, .66, 6.20, 4.10, .079]])
w12 = lambda t: np.interp(t, [3060, 4440, 4830], [.17, -.073, -.071])     # W1-W2: the table is empty between 3,060 and 4,440 K, straight line there
col = lambda i, t: np.interp(t, D[:, 0], D[:, i]); P = 2.630247 * 3600
def wave(q, inc, Teff, n=60):
    """half amplitude (per cent) at half the orbit; q = companion / white dwarf, companion at the origin, white dwarf at x = 1"""
    pot = lambda x, y, z: -q / np.sqrt(x * x + y * y + z * z) - 1 / np.sqrt((x - 1) ** 2 + y * y + z * z) - .5 * (1 + q) * ((x - 1 / (1 + q)) ** 2 + y * y)
    xl = brentq(lambda x: pot(x + 1e-6, 0, 0) - pot(x - 1e-6, 0, 0), .02, .95); edge = pot(xl, 0, 0)
    TH, PH = np.meshgrid((np.arange(n) + .5) * np.pi / n, (np.arange(2 * n) + .5) * np.pi / n, indexing='ij'); d = np.array([np.cos(TH), np.sin(TH) * np.cos(PH), np.sin(TH) * np.sin(PH)])
    lo, hi = np.full(TH.shape, 1e-3), np.full(TH.shape, xl)
    for _ in range(45): m = (lo + hi) / 2; b = pot(*(m * d)) < edge; lo, hi = np.where(b, m, lo), np.where(b, hi, m)
    r = (lo + hi) / 2; X = r * d; E = 1e-5 * np.eye(3); g = np.array([(pot(*(X + e[:, None, None])) - pot(*(X - e[:, None, None]))) / 2e-5 for e in E]); gm = np.sqrt((g ** 2).sum(0)); N = g / gm
    dA = r * r * np.sin(TH) / np.clip((N * d).sum(0), .05, None); x = 14388 / (.79 * Teff); I = gm ** (.08 * x / (1 - np.exp(-x))); a = np.arange(60) * np.pi / 30; f = []; si, ci = np.sin(np.radians(inc)), np.cos(np.radians(inc))
    for p in a: mu = np.clip(N[0] * si * np.cos(p) + N[1] * si * np.sin(p) + N[2] * ci, 0, None); f.append((dA * I * mu * (.4 + .6 * mu)).sum())
    f = np.array(f) / np.mean(f); return 200 * abs((f * np.exp(-2j * a)).mean())
if __name__ == '__main__':
    print('largest wave of a full lobe, per cent (seen edge-on / at 65 degrees):', ', '.join(f'q {q}: {wave(q, 90, 4200):.1f} / {wave(q, 65, 4200):.1f}' for q in (.1, .2, .3, .5)))
    print(f'so the 12.4 per cent seen need at least {12.4 / wave(.1, 90, 4200):.2f} of the light (q 0.1), {12.4 / wave(.2, 90, 4200):.2f} (q 0.2), {12.4 / wave(.3, 90, 4200):.2f} (q 0.3)')
    G, Ms, Rs = 6.6743e-8, 1.98841e33, 6.957e10; lobe = lambda q: .49 * q ** (2 / 3) / (.6 * q ** (2 / 3) + np.log(1 + q ** (1 / 3)))
    print('Roche lobe, solar radii, white dwarf 0.8:', ', '.join(f'{m} Msun {(G * (.8 + m) * Ms * P * P / 4 / np.pi ** 2) ** (1 / 3) / Rs * lobe(m / .8):.3f}' for m in (.1, .15, .2, .3, .4)))
    dust = .075; obs = (1.374 - 1.30 * dust, 16.889 - 19.43 + (2.4 - .18) * dust, 16.667 - 19.43 + (2.4 - .16) * dust); err = (.06, .10, .13)
    lam = dict(G=.62, BP=.51, RP=.78, W1=3.35, W2=4.6); bb = lambda l, t: l ** -5 / np.expm1(14388 / l / t); disc = lambda b, t: -2.5 * np.log10(bb(lam[b], t) / bb(.62, t) * bb(.62, 9600) / bb(lam[b], 9600))
    def misfit(Tc, s, Td):
        st = dict(RP=-col(3, Tc), BP=col(2, Tc) - col(3, Tc), W1=col(5, Tc) - col(6, Tc) - col(4, Tc)); st['W2'] = st['W1'] - w12(Tc)
        F = {b: ((1 - s) * 10 ** (-.4 * st[b]), s * 10 ** (-.4 * disc(b, Td))) for b in st}; m = {b: -2.5 * np.log10(sum(v)) for b, v in F.items()}
        return sum(((a - b) / e) ** 2 for a, b, e in zip((m['BP'] - m['RP'], m['W1'], m['W2']), obs, err)), F['RP'][0] / sum(F['RP'])
    print('best temperature for a given share of the disc in G:', ', '.join('%.2f: %d K (misfit %.1f)' % ((s,) + min((misfit(t, s, Td)[0], t) for t in range(3250, 4800, 25) for Td in (5000, 7000, 10000, 15000))[::-1]) for s in (0, .1, .2, .3)))
    for Td in (4500, 5000, 6000, 8000):
        c, s = min((misfit(3300, s, Td)[0], s) for s in np.arange(.3, .97, .01)); share = misfit(3300, s, Td)[1]
        print(f'normal donor of 3,300 K beside a disc of {Td} K: misfit {c:.1f} at a disc share of {s:.2f} in G; the donor then gives {share:.2f} of the red light and a wave of at most {share * wave(.15, 90, 3300):.1f} per cent')
    tmag = lambda G, c: G - .00522555 * c ** 3 + .0891337 * c ** 2 - .633923 * c + .0324473; star = tmag(19.43, 1.374) - 16.889 - (1.8 - .18) * dust     # TESS magnitude from Gaia colours; TESS minus W1, dust removed
    for t in (3300, 3600, 3900, 4100, 4300):
        room = min(1, 10 ** (-.4 * (tmag(col(4, t), col(2, t)) - col(5, t) + col(6, t) - star))); print(f'{t} K: at most {room:.2f} of the TESS light, or it alone would outshine W1; wave at most {room * wave(.1, 90, t):.1f} per cent (q 0.1), {room * wave(.2, 90, t):.1f} (q 0.2)')
    for name, p, e in (('Gaia DR4', .703 + .055, .156), ('Gaia DR3', 1.251 + .04, .233)):
        print(f'{name}: distance {1000 / p:.0f} pc ({1000 / (p + e):.0f} to {1000 / (p - e):.0f});', ', '.join(f'radius at {t} K if it gives {int(100 * s)} per cent of G: {col(1, t) * 10 ** (.2 * (col(4, t) - (19.43 - 2.4 * dust - 5 * np.log10(100 / p) - 2.5 * np.log10(s)))):.2f}' for t, s in ((3900, .8), (4200, .85), (4700, 1))))
