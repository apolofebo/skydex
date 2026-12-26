"""H-alpha strengths of SDSS J1630+2724 for the figure: the same measurement as in verify.py, with numpy"""
import numpy as np
GROUPS = [((6110, 6260), [(5980, 6090), (6275, 6390)]), ((6440, 6580), [(6300, 6420), (6620, 6780)]), ((6830, 6970), [(6620, 6800), (7000, 7150)])]
def j1630(S, E, period=14.854448):
    o = {}
    for x, (w, f, e) in S.items():
        tot = var = 0
        for line, sides in GROUPS:
            x0 = sum(line)/2; c = np.any([(w > a) & (w < b) for a, b in sides], 0); q = np.polyfit((w[c]-x0)/300, f[c], 1, w=1/e[c]); m = lambda z: np.polyval(q, (z-x0)/300); g = max(1, np.sqrt(np.mean(((f[c]-m(w[c]))/e[c])**2))); k = (w > line[0]) & (w < line[1]); d = np.gradient(w)[k]
            tot += (d*(1-f[k]/m(w[k]))).sum(); var += ((d*e[k]/m(x0))**2).sum()*g**2+(.006*(line[1]-line[0]))**2
        o[x] = ((float(E[x]['middle_bjd_tdb_minus_2400000.5'])-59000)*24/period % 1, tot, var**.5)
    return o
