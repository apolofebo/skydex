"""Recomputes every number quoted in the entry from the tables in this folder. Standard library only."""
import csv
import math
import os

D = os.path.dirname(os.path.abspath(__file__))
bad = []


def tab(n):
    with open(os.path.join(D, n), newline='') as f:
        return list(csv.DictReader(f))


def check(what, value, quoted, digits):
    ok = round(value, digits) == round(quoted, digits)
    print('%-72s %.6g   quoted %s   %s' % (what, value, quoted, 'ok' if ok else 'DIFFERENT'))
    if not ok:
        bad.append(what)


def true(what, ok, note=''):
    print('%-72s %s   %s' % (what, note, 'ok' if ok else 'DIFFERENT'))
    if not ok:
        bad.append(what)


# --- VLA, 3 GHz ---
V = tab('vla_epochs.csv')
T = {r['quantity']: float(r['value']) for r in tab('vla_tests.csv')}
for r, (f, e) in zip(V, ((.73, .13), (-.16, .15), (.50, .13), (.48, .14))):
    check('VLA %s, mJy' % r['date'], float(r['flux_mJy']), f, 2)
    check('  its error', float(r['error_mJy']), e, 2)
w = [1 / float(r['error_mJy'])**2 for r in V]
SCALE = .15                                           # brightness scale of the quick-look images: 10 to 15 percent
f = [float(r['flux_mJy']) for r in V]
mean, err = sum(a * b for a, b in zip(f, w)) / sum(w), sum(w)**-.5
check('VLA, four dates together, mJy', mean, .42, 2)
check('  its error', err, .07, 2)
check('  significance', mean / err, 6, 0)
x = sum((a - mean)**2 * b for a, b in zip(f, w))
p = math.erfc(math.sqrt(x / 2)) + math.sqrt(2 * x / math.pi) * math.exp(-x / 2)            # 3 degrees of freedom
ws = [1 / (float(r['error_mJy'])**2 + (SCALE * max(a, mean))**2) for r, a in zip(V, f)]
ms = sum(a * b for a, b in zip(f, ws)) / sum(ws)
xs = sum((a - ms)**2 * b for a, b in zip(f, ws))
ps = math.erfc(math.sqrt(xs / 2)) + math.sqrt(2 * xs / math.pi) * math.exp(-xs / 2)
true('constant brightness: chance below 1 in 1,000, scale error included', max(p, ps) < 1e-3, 'p %.1e, with 15 percent scale error %.1e' % (p, ps))
check('VLA, limit of 2020 (3 sigma), mJy', 3 * float(V[1]['error_mJy']), .44, 2)
true('empty tracks', T['empty_tracks'] == 397155 and T['empty_tracks_as_high_as_dwarf'] == 0, '%d, none as high' % T['empty_tracks'])
check('  highest of them, mJy', T['empty_tracks_highest_mJy'], .33, 2)
check('motion east, arcsec per year', T['free_track_motion_east_arcsec_per_yr'], .25, 2)
check('  from', T['free_motion_east_low'], .20, 2)
check('  to', T['free_motion_east_high'], .30, 2)
check('motion north, arcsec per year', T['free_track_motion_north_arcsec_per_yr'], .34, 2)
check('  from', T['free_motion_north_low'], .28, 2)
check('  to', T['free_motion_north_high'], .39, 2)
check('still source against moving pair, both telescopes, delta chi2', T['joint_fit_dwarf_track'] - T['joint_fit_best_source_standing_still'], 22, 0)

check('  the same with the VLA alone', T['fit_dwarf_track_no_free_place'] - T['fit_best_source_standing_still'], 13, 0)

# --- LOFAR, 144 MHz ---
L = tab('lofar_epochs.csv')
U = {r['quantity']: float(r['value']) for r in tab('lofar_tests.csv')}
S = tab('lofar_stack.csv')
num = den = 0.0
for r in S:                                         # brightness of a point source at the dwarf, from the image in this folder
    a, b = float(r['east_arcsec']), float(r['north_arcsec'])
    if abs(a) <= 7.5 and abs(b) <= 7.5:
        k = math.exp(-4 * math.log(2) * (a * a + b * b) / 36)
        num, den = num + k * float(r['V_mJy_per_beam']), den + k * k
check('LOFAR circular polarisation, stack, mJy', num / den, -.37, 2)
check('  the same in lofar_tests.csv', U['V_stack_beam_mJy'], -.37, 2)
check('  its error', U['V_stack_beam_error'], .06, 2)
check('  significance (its size)', abs(U['V_stack_beam_mJy']) / U['V_stack_beam_error'], 6, 0)
true('empty pixels: strongest elsewhere', U['pixels_elsewhere'] == 70604 and max(-U['lowest_elsewhere_sigma'], U['highest_elsewhere_sigma']) < 4.15,
     '%d pixels, %.1f and %.1f sigma' % (U['pixels_elsewhere'], U['lowest_elsewhere_sigma'], U['highest_elsewhere_sigma']))
by = {r['date']: abs(float(r['V_beam_mJy'])) / float(r['V_beam_error']) for r in L}
check('29 December 2022, sigma', by['2022-12-29'], 5.0, 1)
check('14 July 2023, sigma', by['2023-07-14'], 3.8, 1)
true('those two have the same sign, the other two are below 1 sigma',
     all(float(r['V_beam_mJy']) < 0 for r in L if r['date'] in ('2022-12-29', '2023-07-14')) and all(by[q] < 1 for q in ('2022-12-28', '2023-08-20')))
true('no image above 4 sigma in a single pixel', max(abs(float(r['V_pixel_mJy'])) / float(r['V_pixel_error']) for r in L) < 4)
TOTAL, ETOTAL = .9034, .0859                        # catalogue: peak brightness of ILTJ045854.31+643455.8, mJy
check('total light in the LoTSS DR3 catalogue, mJy', TOTAL, .90, 2)
check('  its error', ETOTAL, .09, 2)
check('polarised part, percent (total light from the catalogue)', 100 * abs(U['V_stack_beam_mJy']) / TOTAL, 41, 0)
check('polarised part, percent (total light in the same four images)', 100 * abs(U['V_stack_beam_mJy']) / U['I_stack_beam_mJy'], 55, 0)
lk = max(float(r['leakage_median_absV_over_I']) for r in L)
check('leakage, median of the worst image, percent (about 1)', 100 * lk, 1, 0)
check('  bright sources used', U['leakage_sources'], 10, 0)
check('  what it would give here, mJy', lk * TOTAL, .01, 2)
de, dn = T['lofar_minus_dwarf_east_arcsec'], T['lofar_minus_dwarf_north_arcsec']
check('LOFAR place minus expected place, arcsec', math.hypot(de, dn), .56, 2)
true('  within 2 sigma', (de / T['lofar_error_east_arcsec'])**2 + (dn / T['lofar_error_north_arcsec'])**2 < 4,
     'errors %.2f and %.2f arcsec' % (T['lofar_error_east_arcsec'], T['lofar_error_north_arcsec']))
check('LOFAR place minus place of the pair in 2010, arcsec', T['lofar_distance_from_place_in_2010_arcsec'], 4.3, 1)

# --- chance ---
n = len(tab('lotss_sources_1deg.csv'))
density = n / (2 * math.pi * (1 - math.cos(math.radians(1))) * (180 / math.pi)**2)
chance = density * math.pi / 3600**2
true('chance of a LOFAR source within 1 arcsec: about 1 in 6,000', 5500 < 1 / chance < 6500, '%d sources within 1 degree, 1 in %d' % (n, 1 / chance))

true('  among 2,605 ultracool dwarfs: less than one match by chance, not much less', .3 < 2605 * chance < .6, '%.2f expected at most' % (2605 * chance))

# --- the pair ---
d_pc = 1000 / 108.3                                 # parallax 108.3 mas, Leggett et al. 2019
check('distance, parsecs', d_pc, 9.2, 1)
check('distance, light-years', d_pc * 3.2616, 30, 0)
d = d_pc * 3.0857e18
c, k, RJ = 2.99792458e10, 1.380649e-16, 7.1492e9
om = math.pi * (RJ / d)**2
tb = lambda mJy, hz: mJy * 1e-26 * (c / hz)**2 / (2 * k * om)
true('brightness temperature of a Jupiter-sized source, 144 MHz: about 7e12 K', 6.5e12 < tb(TOTAL, 144.6e6) < 7.5e12, '%.1e K' % tb(TOTAL, 144.6e6))
true('  a source three times wider stays below 1e12 K', tb(TOTAL, 144.6e6) / 9 < 1e12, '%.1e K' % (tb(TOTAL, 144.6e6) / 9))
check('field for a cyclotron maser at 3 GHz, kilogauss', 3000 / 2.8 / 1000, 1.1, 1)
R = tab('radio_t_dwarfs.csv')
true('nine T dwarf systems in print before, two of them T8', len(R) == 10 and sum(r['type'] == 'T8' for r in R) == 2 and R[-1]['name'].startswith('WISE J0458'))
true('LOFAR: two before', sum('LOFAR' in r['telescope_and_band'] for r in R[:-1]) == 2)

print('\nALL QUOTED NUMBERS REPRODUCED' if not bad else '\nNOT REPRODUCED: ' + '; '.join(bad))
raise SystemExit(bool(bad))
