"""The 2017/18 eclipse of Gaia DR4 476266041536036864: start, depth, duration, colour, tail and size.

    python3 analyze.py <folder with the tables>

Prints the results and writes them to results.json in the same folder.
"Loss" is the missing share of the normal light, in percent. Needs numpy, pandas and scipy.
"""
import json, sys
import numpy as np, pandas as pd
from scipy.interpolate import make_smoothing_spline
from scipy.stats import norm

DEEPEST = 58124.48                       # MJD of the darkest ATLAS night, 6 January 2018
QUIET = (58086, 58700)                   # nights before and after these dates define the normal level
AU, YEAR, GM_SUN = 1.495979e8, 365.25, 1.327124e11      # km, days, km^3/s^2


def day(mjd):
    return str(np.datetime64('1858-11-17') + np.timedelta64(int(np.floor(mjd)), 'D'))


def robust(x):
    """median and scatter (from the median absolute deviation)"""
    m = np.median(x)
    return m, 1.4826 * np.median(abs(x - m))


def read(folder):
    """good ATLAS nights, Gaia transits and ZTF images, each with its normal brightness set to 1"""
    a = pd.read_csv(f'{folder}/atlas_nightly.csv')
    a = a[a.flag == 0].copy()
    a['quiet'] = (a.mjd < QUIET[0]) | (a.mjd > QUIET[1])
    a['level'] = a.groupby(['telescope', 'filter']).brightness.transform(lambda x: x[a.quiet[x.index]].median())
    a['loss'], a['err'] = 100 * (1 - a.brightness / a.level), 100 * a.brightness_err / a.level

    g = pd.read_csv(f'{folder}/gaia_dr4_epoch_photometry.csv')
    g['mjd'] = g.jd_tcb - 2400000.5
    before = g[g.mjd < QUIET[0]]
    for band in ('bp', 'g', 'rp'):
        m, s = robust((before[band + '_flux']).dropna())
        g[band] = 100 * (1 - g[band + '_flux'] / m)
        g[band + '_err'] = 100 * s / m

    z = pd.read_csv(f'{folder}/ztf_dr24.csv')
    z = z[(z.catflags == 0) & (z.magerr < .05)].copy()
    level = z[z.hmjd > 58850].groupby('oid').mag.agg(['median', 'size'])
    z = z[z.oid.isin(level.index[level['size'] > 30])]
    z['mjd'], z['loss'] = z.hmjd, 100 * (1 - 10 ** (-.4 * (z.mag - z.oid.map(level['median']))))
    return a, g, z


def curve(t, loss, err, weight=1., scale=25):
    """Smooth loss curve: a penalised spline whose stiffness is chosen by cross-validation.
    The time axis is squeezed far from the deepest point, so the fast eclipse and its slow tail share one stiffness."""
    squeeze = lambda t: np.arcsinh((np.asarray(t, float) - DEEPEST) / scale)
    o = np.argsort(t)
    return (lambda f: lambda t: f(squeeze(t)))(make_smoothing_spline(squeeze(t[o]), loss[o], w=(weight / err ** 2)[o]))


def fading_points(a, g):
    """ATLAS nights and Gaia G transits used for the smooth curve, from August 2017 to early 2020"""
    a, g = a[a.mjd.between(57970, 58900)], g[g.mjd.between(57970, 58900)]
    t = np.r_[a.mjd, g.mjd]
    return t, np.r_[a.loss, g.g], np.hypot(np.r_[a.err, np.full(len(g), .4)], .5)


def crossings(f, level):
    """first and last date on which the curve lies above a loss, and the date of its maximum"""
    t = np.arange(58060, 58300, .05)
    y = f(t)
    top = y.argmax()
    lo = top - np.argmax(y[top::-1] < level)
    hi = top + np.argmax(y[top:] < level)
    return t[lo], t[hi], t[top], y[top]


def shape(f):
    h1, h2, top, depth = crossings(f, 0.5 * crossings(f, 8)[3])
    a, b, _, _ = crossings(f, 8)
    return dict(deepest_mjd=top, depth=depth, half_in_mjd=h1, half_out_mjd=h2, half_width_days=h2 - h1,
                in8_mjd=a, out8_mjd=b, days_above_8=b - a, days_down_from_8=top - a, days_back_to_8=b - top)


def mean(d, lo, hi):
    """weighted mean loss of the nights between two dates; the error follows the real scatter if that is larger"""
    s = d[d.mjd.between(lo, hi)]
    w = 1 / s.err ** 2
    m = (w * s.loss).sum() / w.sum()
    chi = max(1, (w * (s.loss - m) ** 2).sum() / max(1, len(s) - 1))
    return dict(loss=m, err=np.hypot((chi / w.sum()) ** .5, .15), nights=len(s))          # 0.15: normal level


def main(folder):
    R = {}
    a, g, z = read(folder)

    # normal level and night-to-night scatter
    R['quiet_nights'] = {f'ATLAS {t} {f}': dict(nights=len(q), level=q.brightness.median(), scatter_pct=robust(q.loss)[1])
                         for (t, f), q in a[a.quiet].groupby(['telescope', 'filter'])}
    R['quiet_nights'].update({f'Gaia {b.upper()}': dict(scatter_pct=g[b + '_err'].iloc[0]) for b in ('bp', 'g', 'rp')})

    # start: first night that is low by more than 4 sigma; what the last precise night before allows
    late = a[a.mjd > 58000]
    first = late[late.loss > 4 * late.err].iloc[0]
    last = late[(late.mjd < first.mjd) & (late.err < .6)].iloc[-1]
    s = np.hypot(last.err, .3)                                                           # 0.3: normal level
    limit = last.loss + s * norm.isf(.05 * norm.sf(-last.loss / s))                      # 95%, loss cannot be negative
    dark = a.loc[a.loss.idxmax()]
    R['start'] = dict(first_night=day(first.mjd), loss=first.loss, err=first.err, last_normal_night=day(last.mjd),
                      its_loss=last.loss, its_err=last.err, loss_below_95pct=limit)
    R['nights'] = {day(q.mjd) + ' ' + q['filter']: [q.loss, q.err] for _, q in a[a.mjd.between(58070, 58240)].iterrows()}
    R['darkest_night'] = dict(date=day(dark.mjd), mjd=dark.mjd, loss=dark.loss, err=dark.err)

    # smooth curve; errors from 300 repeats with random weights for the points (bootstrap),
    # a normal level shifted by 0.3% (its uncertainty) and a different squeeze of the time axis
    t, y, e = fading_points(a, g)
    f, rng = curve(t, y, e), np.random.default_rng(1)
    fits = [curve(t, y + rng.normal(0, .3), e, rng.exponential(size=len(t)) + 1e-3, rng.uniform(15, 40)) for _ in range(300)]
    best, boot = shape(f), pd.DataFrame([shape(b) for b in fits])
    R['curve'] = {k: dict(value=v, err=boot[k].std()) for k, v in best.items()}
    for k in R['curve']:
        if k.endswith('mjd'):
            R['curve'][k]['date'] = day(R['curve'][k]['value'])
    R['curve']['ratio_back_to_down'] = best['days_back_to_8'] / best['days_down_from_8']
    R['curve']['days_above_8_from_nights'] = [
        'last night before with less than 8%: ' + day(a[(a.mjd < DEEPEST) & (a.loss < 8)].mjd.max()),
        'first night after with less than 8%: ' + day(a[(a.mjd > DEEPEST) & (a.loss < 8)].mjd.min())]

    # tail
    R['tail'] = {k: mean(a, lo, hi) for k, lo, hi in (
        ('2018-08-22 to 09-04', 58352, 58366), ('autumn 2018 (Sep to Nov)', 58362, 58453), ('January 2019', 58484, 58515),
        ('from 25 August 2019', 58720, 99999))}
    m = pd.read_csv(f'{folder}/all_measurements.csv')
    b = 100 * (1 - m[(m.source == 'ZTF images') & m.mjd.between(58300, 58331)].brightness)
    R['tail']['July 2018 (ZTF)'] = dict(loss=b.median(), err=np.hypot(1.2533 * robust(b)[1] / len(b) ** .5, .15), nights=len(b))

    # colours: Gaia
    R['gaia'] = {}
    for name, lo, hi in (('2018-02-08', 58156, 58159), ('2018-03-04', 58181, 58183), ('2018-04-03', 58210, 58213)):
        q = g[g.mjd.between(lo, hi)]
        R['gaia'][name] = {b: [q[b].mean(), q[b + '_err'].iloc[0] / max(1, q[b].count()) ** .5] for b in ('bp', 'g', 'rp') if q[b].count()}

    # colours: NEOWISE, medians of the visits from the single exposures, and the values measured against neighbours
    w = pd.read_csv(f'{folder}/neowise.csv')
    w = w[(w.qual_frame > 0) & (w.qi_fact >= .5) & (w.saa_sep > 0)]
    v = w.groupby(((w.mjd - 56600) // 100).astype(int)).agg(mjd=('mjd', 'mean'), n=('mjd', 'size'), W1=('w1mpro', 'median'), W2=('w2mpro', 'median'))
    v = v[v.n >= 5]
    other = v[(v.mjd < 58100) | (v.mjd > 58600)]
    m = m[m.source == 'NEOWISE']
    R['neowise'] = {}
    for name, mjd in (('2018-02-10', 58159.3), ('2018-09-07', 58368.3)):
        q = v.iloc[abs(v.mjd - mjd).argmin()]
        R['neowise'][name] = dict(mean_mjd=q.mjd, exposures=int(q.n), visible_loss=float(f(q.mjd)), visible_err=float(np.std([b(q.mjd) for b in fits])))
        for band in ('W1', 'W2'):
            level, scatter = robust(other[band])
            n = m[(m.band == band) & (abs(m.mjd - mjd) < 2)].iloc[0]
            R['neowise'][name][band] = dict(raw=100 * (1 - 10 ** (-.4 * (q[band] - level))), raw_err=92 * scatter,
                                            against_neighbours=100 * (1 - n.brightness), err=100 * n.brightness_err)

    # ASAS-SN as a check with another telescope (it blends in neighbours and shows only part of the loss)
    s = pd.read_csv(f'{folder}/asassn_v.csv')
    s['mjd'] = s.hjd - 2400000.5
    level, scatter = robust(s[s.mjd < 58086].flux_mjy)
    R['asassn_v'] = {name: dict(loss=100 * (1 - q.flux_mjy.mean() / level), err=100 * scatter / level / len(q) ** .5, nights=len(q))
                     for name, q in (('24 to 31 Dec 2017', s[s.mjd.between(58111, 58119)]), ('8 to 13 Feb 2018', s[s.mjd.between(58157, 58163)]))}

    # other fadings in the quiet years: lowest night, and any two neighbouring nights both more than 8% low
    q = a[(a.mjd < QUIET[0]) | (a.mjd > 58600)].sort_values('mjd')
    low = q.loc[q.loss.idxmax()]
    sig = q.loc[(q.loss / q.err).idxmax()]
    pairs = lambda d: int(((d.loss.values[1:] > 8) & (d.loss.values[:-1] > 8)).sum())
    zn = z[z.mjd > 58600].groupby(z.mjd.astype(int)).loss.median().reset_index()
    R['outside_the_eclipse'] = dict(atlas_nights=len(q), first=day(q.mjd.min()), last=day(q.mjd.max()),
                                    lowest_night=day(low.mjd), its_loss=low.loss, its_err=low.err,
                                    most_significant=[day(sig.mjd), sig.loss, sig.loss / sig.err],
                                    night_pairs_above_8pct_atlas=pairs(q), night_pairs_above_8pct_ztf=pairs(zn), ztf_nights=len(zn),
                                    lowest_gaia_transit=g[(g.mjd < QUIET[0]) | (g.mjd > 58600)].g.max())

    # length of the part that blocked at least 8%, on circular orbits around 1.8 solar masses
    R['length_au'] = {}
    for years in (9, 30, 100):
        r = (1.8 * years ** 2) ** (1 / 3)
        speed = (1.8 * GM_SUN / (r * AU)) ** .5
        R['length_au'][f'{years} years'] = dict(orbit_radius_au=r, speed_km_s=speed, length_au=speed * 86400 * best['days_above_8'] / AU)

    clean = lambda x: ({k: clean(v) for k, v in x.items()} if isinstance(x, dict) else [clean(v) for v in x] if isinstance(x, list)
                       else round(float(x), 3) if isinstance(x, (float, np.floating)) else x)
    R = clean(R)
    try:                                                      # keep the part written by repeat.py
        R['repeat'] = json.load(open(f'{folder}/results.json'))['repeat']
    except (OSError, KeyError, ValueError):
        pass
    json.dump(R, open(f'{folder}/results.json', 'w'), indent=1)
    print(json.dumps(R, indent=1))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
