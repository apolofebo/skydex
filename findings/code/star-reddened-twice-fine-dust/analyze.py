"""Fadings of the star Gaia DR4 4126127222472805120, from the tables in this folder.

Usage: python3 analyze.py <folder with the tables>     (writes results.json there; takes a few seconds)
"Loss" is the missing part of the normal light. "Green" means 0.55 micron: every filter was converted to
it with one colour law (columns loss_550nm in all_surveys.csv). Colour ratios compare losses in magnitudes.
"""
import json
import os
import sys

import numpy as np
import pandas as pd
from scipy.optimize import curve_fit

FOLDER = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
R = {}


def table(name):
    return pd.read_csv(os.path.join(FOLDER, name))


def date(mjd):
    return str((pd.Timestamp('1858-11-17') + pd.Timedelta(days=int(np.floor(mjd)))).date())


def day(text):
    return (pd.Timestamp(text) - pd.Timestamp('1858-11-17')).days


def pc(x, err=None):
    return round(100 * float(x), 2) if err is None else [round(100 * float(x), 2), round(100 * float(err), 2)]


def scatter(x):
    return 1.4826 * np.median(np.abs(x - np.median(x)))


def mean(x, err, floor=0.0):
    w = 1 / (np.asarray(err) ** 2 + floor ** 2)
    return np.sum(w * x) / w.sum(), 1 / np.sqrt(w.sum())


def ratio(x, y, sx, sy, zx, zy):
    """Slope of y = k x through zero, errors on both axes. zx, zy: uncertainty of the two normal levels."""
    k = 1.0
    for _ in range(50):
        w = 1 / (sy ** 2 + (k * sx) ** 2)
        k = np.sum(w * x * y) / np.sum(w * x * x)
    chi2 = np.sum(w * (y - k * x) ** 2) / (len(x) - 1)
    stat = np.sqrt(max(chi2, 1) / np.sum(w * x * x))
    level = np.hypot(zy, k * zx) * np.sum(w * x) / np.sum(w * x * x)
    return k, np.hypot(stat, level)


expected = table('expected_ratios.csv').dropna(subset=['power'])


def power(k, err, column, loss):
    """Power p of a loss ~ wavelength^-p that gives the ratio k, by interpolation in expected_ratios.csv."""
    def find(value):
        p = [np.interp(value, t.sort_values('power')[column], np.sort(t.power)) for _, t in expected.groupby('loss_550nm')]
        return np.interp(loss, sorted(expected.loss_550nm.unique()), p)
    return [round(float(v), 2) for v in (find(k), (find(k + err) - find(k - err)) / 2)]


# ---------------------------------------------------------------- 1. Losses on single nights
gaia = table('gaia_dr4_epoch_photometry.csv')
gaia['mjd'] = gaia.jd_tcb - 2400000.5
before = gaia[gaia.mjd < day('2016-10-01')]
R['loss_9_feb_2017_percent'] = {}
level = {}
for name in ('bp', 'g', 'rp'):
    f, ref = gaia[name + '_flux'], before[name + '_flux'].dropna()
    one = scatter(ref / ref.median())                  # scatter of single normal visits
    level[name] = 1.25 * one / np.sqrt(len(ref))       # uncertainty of the normal level
    gaia[name], gaia[name + '_e'] = f / ref.median(), gaia[name + '_flux_err'] / ref.median()
    v = gaia[np.floor(gaia.mjd) == day('2017-02-09')].dropna(subset=[name])
    b, e = mean(v[name], v[name + '_e'])
    R['loss_9_feb_2017_percent']['Gaia ' + name.upper()] = pc(1 - b, np.hypot(max(e, one / np.sqrt(len(v))), level[name]))

atlas = table('atlas_nightly.csv').query('flag == 0')
ztf = table('ztf_dr24.csv').query('catflags == 0 and magerr < 0.05')
nights = {}
for fid, name in ((1, 'g'), (2, 'r')):
    z = ztf[ztf.fid == fid]
    z = z[z.oid == z.oid.mode()[0]]
    normal = z[z.hmjd.between(day('2022-04-01'), day('2022-07-20')) | z.hmjd.between(day('2023-05-16'), day('2023-10-22'))].mag
    level[name] = 1.25 * scatter(normal) / np.sqrt(len(normal))
    nights[name] = (z.mag - normal.median()).groupby(np.floor(z.hmjd)).median()
    nights[name + '_scatter'] = scatter(normal)


def atlas_loss(text, colour):
    v = atlas[(atlas.date == text) & (atlas['filter'] == colour)].iloc[0]
    return pc(1 - v.brightness, v.brightness_err)


R['loss_5_feb_2025_orange_percent'] = atlas_loss('2025-02-05', 'orange')
R['loss_30_may_2025_cyan_percent'] = atlas_loss('2025-05-30', 'cyan')
g17 = nights['g'][day('2025-06-17')]
R['loss_17_jun_2025_ztf_g_percent'] = pc(1 - 10 ** (-0.4 * g17), 0.92 * np.hypot(nights['g_scatter'], level['g']) * 10 ** (-0.4 * g17))
low = atlas.sort_values('brightness').groupby('filter').head(2)
R['two_lowest_atlas_nights'] = [f"{r['filter']} {r.date}: {pc(1 - r.brightness)} %" for _, r in low.iterrows()]
R['atlas_nights_and_images'] = [len(table('atlas_nightly.csv')), int(table('atlas_nightly.csv').images.sum())]
R['control_star_scatter_percent'] = {c: pc(0.92 * v.control_star_scatter_mag.median()) for c, v in atlas.groupby('filter')}

# ---------------------------------------------------------------- 2. When was the star normal?
sky = table('all_surveys.csv').query('flag == 0').sort_values('mjd')
good = sky[sky.loss_550nm_err < 0.02].copy()
good['night'] = np.floor(good.mjd)
R['green_loss_5_feb_2025_percent'] = pc(*mean(*good[good.date == '2025-02-05'][['loss_550nm', 'loss_550nm_err']].values.T))
R['normal_times'] = {}
for a, b in (('2015-08-01', '2016-09-30'), ('2022-01-22', '2022-07-20'), ('2022-10-01', '2023-10-22')):
    v = good[good.mjd.between(day(a), day(b) + 1)].copy()
    blocks = v.groupby(np.floor(v.mjd / 10)).apply(lambda t: mean(t.loss_550nm, t.loss_550nm_err, 0.005)[0], include_groups=False)
    m, e = mean(v.loss_550nm, v.loss_550nm_err, 0.005)
    R['normal_times'][f'{v.date.iloc[0]} to {v.date.iloc[-1]}'] = dict(
        nights=int(v.night.nunique()), mean_green_loss_percent=pc(m, e), scatter_of_single_values_percent=pc(scatter(v.loss_550nm)),
        highest_ten_day_mean_percent=pc(blocks.max()), ten_day_blocks=len(blocks), blocks_above_1p5_percent=int((blocks > 0.015).sum()))

# ---------------------------------------------------------------- 3. Fadings of 8% or more on two nights
# A night counts if one filter from blue to visual shows 8% directly, or any filter converted to green does,
# always at more than 4 sigma. A fading ends when the star is back within `end` of normal on two observed nights running.
blue = sky['filter'].isin(['ATLAS cyan', 'ZTF g', 'V', 'Gaia BP', 'SkyMapper g', 'DECam g'])
direct = blue & (1 - sky.brightness >= 0.08) & (1 - sky.brightness > 4 * sky.brightness_err)
converted = (sky.loss_550nm >= 0.08) & (sky.loss_550nm > 4 * sky.loss_550nm_err)
deep = set(np.floor(sky.mjd[direct | converted]))
green = good.groupby('night').apply(lambda t: mean(t.loss_550nm, t.loss_550nm_err, 0.005)[0], include_groups=False)


def fadings(end, least=2):
    found, now, calm = [], [], 0
    for night in sorted(set(green.index) | deep):
        if night in green.index:
            calm = calm + 1 if green[night] < end else 0
        if calm >= 2 and now:
            found, now = found + [now], []
        if night in deep:
            now = now + [night]
    return [f for f in found + ([now] if now else []) if len(f) >= least]


R['fadings_of_8_percent'] = [dict(first=date(f[0]), last=date(f[-1]), nights_8_percent=len(f)) for f in fadings(0.03)]
R['number_of_fadings'] = len(fadings(0.03))
R['number_if_a_fading_ends_below'] = {f'{100 * e:.1f} %': len(fadings(e)) for e in (0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05)}
listed = table('fadings.csv')
R['fadings_in_list'] = [len(listed), int((listed.nights_8_percent_low >= 2).sum())]

# ---------------------------------------------------------------- 4. Share of the time spent low, in five-day steps
steps = sky[sky['filter'] != 'Gaia RP']
steps = steps.groupby(np.floor(steps.mjd / 5)).apply(lambda t: pd.Series(mean(t.loss_550nm, t.loss_550nm_err, 0.005), ['loss', 'err']), include_groups=False)
steps = steps[steps.err < 0.02]
R['time_low'] = dict(steps=len(steps), **{f'share_at_least_{p}_percent_low': pc((steps.loss >= p / 100).mean()) for p in (3, 5, 10)})
shifted = [((steps.loss + d) >= 0.05).mean() for d in (-0.005, 0.005)]
R['time_low']['share_5_percent_if_normal_level_is_off_by_half_a_percent'] = [pc(x) for x in shifted]

# ---------------------------------------------------------------- 5. Colour of the loss
v = gaia[gaia.mjd.between(day('2017-01-01'), day('2017-12-31'))].dropna(subset=['bp', 'rp'])
v = v[(1 - v.rp).between(0.01, 0.2)]     # leaves out one visit with a damaged RP value
mag = lambda x: -2.5 * np.log10(x)
s = {b: 1.086 * scatter(before[b + '_flux'].dropna() / before[b + '_flux'].median()) for b in ('bp', 'rp')}
k, e = ratio(mag(v.rp), mag(v.bp), s['rp'], s['bp'], level['rp'], level['bp'])
R['colour_2017_gaia_BP_to_RP'] = dict(ratio=[round(k, 2), round(e, 2)], pairs=len(v), power=power(k, e, 'bp_to_rp', 0.12))

late = atlas[atlas.mjd > day('2025-04-01')]
late = late[late.mjd < day('2025-12-31')]
c, o = (late[late['filter'] == n].sort_values('mjd') for n in ('cyan', 'orange'))
pairs = []
for _, night in c.iterrows():          # orange brightness at the time of the cyan night, between two orange nights
    a, b = o[o.mjd <= night.mjd].tail(1), o[o.mjd > night.mjd].head(1)
    if len(a) and len(b) and night.mjd - a.mjd.iloc[0] <= 3 and b.mjd.iloc[0] - night.mjd <= 3:
        t = pd.concat([a, b])
        pairs.append((mag(np.interp(night.mjd, t.mjd, t.brightness)), mag(night.brightness),
                      max(0.005, 1.086 * t.brightness_err.mean()), max(0.005, 1.086 * night.brightness_err)))
x, y, sx, sy = np.array(pairs).T
k1, e1 = ratio(x, y, sx, sy, 0.005, 0.005)   # normal levels of ATLAS taken as good to 0.005 mag
p1 = power(k1, e1, 'cyan_to_orange', 0.12)
R['colour_2025_cyan_to_orange'] = dict(ratio=[round(k1, 2), round(e1, 2)], pairs=len(x), power=p1)

both = pd.DataFrame({n: nights[n] for n in 'gr'}).dropna()
both = both[(both.index > day('2025-04-01')) & (both.index < day('2025-12-31'))]
k2, e2 = ratio(both.r, both.g, nights['r_scatter'], nights['g_scatter'], max(level['r'], 0.003), max(level['g'], 0.003))
p2 = power(k2, e2, 'g_to_r', 0.12)
R['colour_2025_g_to_r'] = dict(ratio=[round(k2, 2), round(e2, 2)], pairs=len(both), power=p2)
R['power_2025_both'] = [round(float(q), 2) for q in mean(np.array([p1[0], p2[0]]), np.array([p1[1], p2[1]]))]

spec = table('loss_spectrum_2017.csv')
law = lambda wave, a, p: a * (wave / 550) ** -p
depth, err = spec.optical_depth_relative_to_550nm.values, spec.err.values
fit, cov = curve_fit(law, spec.wavelength_nm, depth, p0=(1, 3), sigma=err, absolute_sigma=True)
chi2 = np.sum(((depth - law(spec.wavelength_nm.values, *fit)) / err) ** 2)
visits = table('loss_spectrum_by_visit.csv')
single = []
for _, t in visits[visits.mjd < day('2018-01-01')].groupby('mjd'):
    tau, terr = -np.log(1 - t.loss_corrected_for_blur), t.loss_err / (1 - t.loss_corrected_for_blur)
    q, qc = curve_fit(law, t.wavelength_nm, tau, p0=(0.1, 3), sigma=terr, absolute_sigma=True)
    single.append((q[1], np.sqrt(qc[1, 1])))
single = np.array(single)
m, e = mean(single[:, 0], single[:, 1])
R['spectrum_2017'] = dict(power=[round(fit[1], 2), round(np.sqrt(cov[1, 1]), 2)], chi2=round(chi2, 1), degrees_of_freedom=len(depth) - 2,
                          power_from_single_visits=dict(mean=[round(m, 2), round(e, 2)], visits=len(single),
                                                        chi2=round(float(np.sum(((single[:, 0] - m) / single[:, 1]) ** 2)), 1)))
near = {w: spec.iloc[(spec.wavelength_nm - w).abs().argmin()] for w in (400, 550, 900)}
tau550 = np.sum(-np.log(1 - spec.loss_9_feb_2017_percent / 100) * depth / err ** 2) / np.sum(depth ** 2 / err ** 2)
R['spectrum_2017']['loss_9_feb_2017_percent_measured'] = {f'{r.wavelength_nm} nm': [r.loss_9_feb_2017_percent, r.loss_err_percent] for r in near.values()}
R['spectrum_2017']['loss_9_feb_2017_percent_from_fit'] = {f'{w} nm': pc(1 - np.exp(-tau550 * law(w, *fit))) for w in near}

# ---------------------------------------------------------------- 6. Infrared on 7 March 2017 (NEOWISE)
wise = table('neowise.csv').query('qual_frame > 0 and qi_fact >= 0.5 and saa_sep > 0').copy()
wise['visit'] = (wise.mjd - 56600) // 100
R['infrared_7_march_2017'] = {}
for name, column in (('3.4 micron', 'w1mpro'), ('4.6 micron', 'w2mpro')):
    v = wise.dropna(subset=[column]).groupby('visit').agg(mjd=('mjd', 'mean'), m=(column, 'median'), n=(column, 'size')).query('n >= 5')
    then = (v.mjd - day('2017-03-07')).abs().idxmin()
    rest = v.m.drop(then)
    R['infrared_7_march_2017'][name] = dict(dates=[date(d) for d in wise.mjd[wise.visit == then].agg(['min', 'max'])], exposures=int(v.n[then]), other_visits=len(rest),
                                            loss_percent=pc(1 - 10 ** (-0.4 * (v.m[then] - rest.median())), 0.92 * scatter(rest)))

# Two checks: neighbours seen by Gaia in the same scans, and the star itself in Pan-STARRS from 2009 to 2014
stars = table('control_stars.csv')
R['neighbours_9_feb_2017_percent'] = {b.upper(): dict(stars=int(stars[b + '_2017_02_09'].count()), median_loss=pc(1 - stars[b + '_2017_02_09'].median()),
                                                      scatter=pc(scatter(stars[b + '_2017_02_09'].dropna()))) for b in ('bp', 'g', 'rp')}
ps = table('panstarrs_dr2.csv')
R['pan_starrs'] = dict(first=date(ps.obsTime.min()), last=date(ps.obsTime.max()),
                       scatter_percent={'grizy'[f - 1]: pc(scatter(q.psfFlux / q.psfFlux.median())) for f, q in ps.groupby('filterID')},
                       lowest_value_percent_low={'grizy'[f - 1]: pc(1 - q.psfFlux.min() / q.psfFlux.median()) for f, q in ps.groupby('filterID')})

# ---------------------------------------------------------------- 7. Latest state
v = atlas[(atlas.mjd >= day('2026-10-01')) & (atlas['filter'] == 'orange')]
R['october_2026_orange'] = dict(nights={r.date: pc(1 - r.brightness, r.brightness_err) for r in v.itertuples()},
                                mean_percent=pc(*mean(1 - v.brightness, v.brightness_err)))

# ---------------------------------------------------------------- 8. Does the light curve repeat?
# Shift the five-day steps by a trial period and compare. A step contradicts the period if the two losses differ by more than 4 sigma.
t, loss, err = steps.index.values * 5 + 2.5, steps.loss.values, np.hypot(steps.err.values, 0.01)


def compare(period, loss2=loss, t2=t, err2=err):
    j = np.clip(np.searchsorted(t2, t + period), 1, len(t2) - 1)
    j = np.where(np.abs(t2[j] - t - period) < np.abs(t2[j - 1] - t - period), j, j - 1)
    ok = (np.abs(t2[j] - t - period) <= 2.5) & (np.maximum(loss, loss2[j]) > 0.05)
    sigma = (loss2[j] - loss)[ok] / np.hypot(err, err2[j])[ok]
    return ok.sum(), (np.abs(sigma) > 4).sum(), np.mean(sigma ** 2) if ok.any() else np.nan, t[ok][np.abs(sigma) > 4]


scan = [(p,) + compare(p)[:3] for p in np.arange(100, 3800, 2.5)]
enough = [s for s in scan if s[1] >= 10]      # at least ten low steps to compare
closest = [s for s in scan if 2990 <= s[0] <= 3080]
best = min(closest, key=lambda s: s[3])
bad = compare(best[0])[3]
shift_2025 = day('2025-02-05') - day('2017-02-09')
R['repeat_test'] = dict(periods_days=[100, 3800], periods_tested=len(scan), periods_with_ten_low_steps_to_compare=len(enough), longest_of_these_days=enough[-1][0],
                        of_these_without_contradiction=[s[0] for s in enough if s[2] == 0],
                        fewer_low_steps_and_no_contradiction={s[0]: int(s[1]) for s in scan if s[1] < 10 and s[2] == 0},
                        near_8p3_years=dict(best_period_days=best[0], years=round(best[0] / 365.25, 2), low_steps_compared=int(best[1]), contradictions=int(best[2]),
                                            chi2_per_step=round(best[3], 1), fewest_contradictions=int(min(s[2] for s in closest)),
                                            contradicting_dates=[f'{date(x)} against {date(x + best[0])}' for x in bad]),
                        days_from_9_feb_2017_to_5_feb_2025=shift_2025, contradictions_at_that_shift=int(compare(shift_2025)[1]),
                        days_from_9_feb_2017_to_30_may_2025=day('2025-05-30') - day('2017-02-09'),
                        contradictions_at_this_shift=int(compare(day('2025-05-30') - day('2017-02-09'))[1]))
v = atlas[(atlas.date >= '2016-06-20') & (atlas.date <= '2016-07-10')]
R['repeat_test']['june_july_2016_when_october_2024_should_repeat'] = {f'{r.date} {r[3]}': pc(1 - r.brightness, r.brightness_err) for r in v.itertuples()}

with open(os.path.join(FOLDER, 'results.json'), 'w') as out:
    json.dump(R, out, indent=1, default=float)
print(json.dumps(R, indent=1, default=float))
