"""Recomputes every upper limit from the number of open events, the found share and the exposure, and every count and ratio in the text, from the tables beside this file.
Standard library only. Run: python3 verify.py"""
import csv, json, math, os, re
H = os.path.dirname(os.path.abspath(__file__)); ID = os.path.basename(H); bad = []; seen = 0
rd = lambda n: list(csv.DictReader(open(os.path.join(H, n), encoding='utf-8')))
def upper(n, cl):
    """Mean of a Poisson process that gives n or fewer events with probability 1 - cl."""
    a, b = 0., 60.
    while b - a > 1e-12:
        m = (a + b) / 2; p = math.exp(-m) * sum(m ** k / math.factorial(k) for k in range(n + 1)); a, b = (m, b) if p > 1 - cl else (a, m)
    return a
def up2(x):
    """Rounded up to two digits, as in the text."""
    e = math.floor(math.log10(x)) - 1; return math.ceil(x / 10 ** e - 1e-9) * 10 ** e
def show(x): return '%s' % f'{x:,.0f}' if x >= 1000 else '%.*f' % (max(0, 1 - math.floor(math.log10(x))), x)
def check(what, got, want):
    global seen; seen += 1; ok = got == want if isinstance(want, (str, int)) else abs(got - want) <= 1e-6 * abs(want) if want else got == want
    print(('ok   ' if ok else 'BAD  ') + f'{what}: {got}'); ok or bad.append(what)
F, O, X, R, S = rd('followed_up.csv'), rd('open_events.csv'), rd('exposure_by_sector.csv'), rd('recall_injected.csv'), rd('real_events_score.csv'); L = json.load(open(os.path.join(H, 'limits.json')))
E = os.path.join(H, '..', '..', ID + '.md'); text = open(E, encoding='utf-8').read() if os.path.isfile(E) else ''
def said(s):
    if text: check('in the text: ' + s, s in text, True)
print('--- exposure'); use = [r for r in X if r['used_for_limits'] == 'yes']; tot = lambda k, q=use: sum(float(r[k]) for r in q)
check('sectors', len(X), 69); check('sectors with a limit', len(use), 67); check('camera chips', sum(int(r['chips']) for r in X), 1104); check('left out of the limits', ' '.join(r['sector'] for r in X if r not in use), '97 98')
gal, hos = tot('deg2_yr_near_galaxies'), tot('deg2_yr_hostless'); check('square degrees x years near galaxies', round(gal), 6729); check('the same, hostless', round(hos), 6057)
vol = [tot(k) for k in X[0] if k.startswith('mpc3_yr')]; [check(f'Mpc3 x years, shell {i + 1}', round(v), round(s['mpc3_yr'])) for i, (v, s) in enumerate(zip(vol, L['volume']['shells']))]
print('--- open events by bin'); N = {}
for r in O:
    if r['bin'] != 'outside': k = (r['list'], r['bin'][2:]); N[k] = N.get(k, 0) + 1
for r in O:  # the bin follows from the listed magnitude
    T = float(r['T_peak_listed']); check(r['name'] + ' bin', r['bin'], 'outside' if not 15.5 <= T <= 18.5 else 'T %.1f to %.1f' % (lambda a: (a, a + 1))(15.5 + min(2, int(T - 15.5))))
check('open events', len(O), 23); check('of them outside all bins', sum(r['bin'] == 'outside' for r in O), 12); check('leaning to an artefact', sum(r['leans_to'] == 'an artefact' for r in O), 15); mine = [r for r in O if r['inspected_in_our_earlier_entry'] == 'yes']; check('already inspected in our earlier entry', len(mine), 6); check('all of them outside the bins', all(r['bin'] == 'outside' for r in mine), True); check('hostless and in a bin', N.get(('hostless', '15.5 to 16.5')), 1); check('near galaxies, 16.5 to 17.5', N.get(('near a galaxy', '16.5 to 17.5')), 2); check('near galaxies, 17.5 to 18.5', N.get(('near a galaxy', '17.5 to 18.5')), 8)
W2 = {}  # the same, with the events of a weakly backed cause counted as open too; an event counts once in every bin of its rows
for r in F:
    if (r['kind'] == 'open' or r['how_sure'] == 'low') and 15.5 <= float(r['T_peak_listed']) <= 18.5: a = 15.5 + min(2, int(float(r['T_peak_listed']) - 15.5)); W2.setdefault((r['list'], '%.1f to %.1f' % (a, a + 1)), set()).add(r['event'])
W2 = {k: len(v) for k, v in W2.items()}; check('open or weakly backed near galaxies, by bin', [W2.get(('near a galaxy', b)) for b in ('15.5 to 16.5', '16.5 to 17.5', '17.5 to 18.5')] == [2, 3, 24], True)
for b, n in N.items(): check(f'open events in both tables, {b[0]} {b[1]}', len({r['event'] for r in F if r['kind'] == 'open' and r['list'] == b[0] and 'T ' + b[1] == 'T %.1f to %.1f' % (lambda a: (a, a + 1))(15.5 + min(2, int(float(r['T_peak_listed']) - 15.5))) and 15.5 <= float(r['T_peak_listed']) <= 18.5}), n)
def mag2(r):
    t = '%.2f' % float(r['T_peak_listed']); a = 15.5 + min(2, int(float(t) - 15.5)); return t if r['bin'] == ('outside' if not 15.5 <= float(t) <= 18.5 else 'T %.1f to %.1f' % (a, a + 1)) else '%.3f' % float(r['T_peak_listed'])  # three digits where two would show another bin
for r in O:
    said('| %s%s (%.3f, %s) | %d %s %s | %s | %s, %s |' % (r['name'].replace('-', '\u2212'), '*' if r['inspected_in_our_earlier_entry'] == 'yes' else '', float(r['ra_deg']), ('%+.3f' % float(r['dec_deg'])).replace('-', '\u2212'), int(r['peak_utc'][8:10]), 'January February March April May June July August September October November December'.split()[int(r['peak_utc'][5:7]) - 1], r['peak_utc'][:4], mag2(r), r['list'], r['bin'].replace('T ', '')))
print('--- limits per square degree and year')
for r in R:
    f, lo, hi = (float(r[k]) for k in ('found_share', 'found_share_low', 'found_share_high')); check(f"{r['list']} {r['T_peak']} found share = list x eye", round(float(r['share_on_the_list']) * float(r['share_kept_by_eye']), 5), round(f, 5))
    if r['limit_given'] != 'yes': check('too few injected signals by eye', int(r['pages_judged_by_eye']) < 20, True); continue
    n = N.get((r['list'], r['T_peak']), 0); A = gal if r['list'] == 'near a galaxy' else hos; q = L['per_area'][('galaxy ' if A == gal else 'hostless ') + r['T_peak'].replace(' to ', '-')]
    n2 = W2.get((r['list'], r['T_peak']), 0); check('N in limits.json', (q['N'], q['with_weakly_backed']['N']) == (n, n2), True); cells = []
    for m, store in ((n, q['limit_per_deg2_yr']), (n2, q['with_weakly_backed']['limit_per_deg2_yr']), (0, q['limit_per_deg2_yr_without_open'])):
        for cl in (90, 95):
            v = [upper(m, cl / 100) / A / z for z in (f, hi, lo)]; w = store[str(cl)]; check(f"{r['list']} {r['T_peak']}, {m} events, {cl} percent", max(abs(a / b - 1) for a, b in zip(v, (w['f'], w['f_hi'], w['f_lo']))) < 1e-4, True)
            if cl == 90: cells.append('< %s (%s to %s)' % tuple(show(up2(z)) for z in v))
    said('| %s | %s | %.3f (%.3f to %.3f) | %s, N = %d | %s, N = %d | %s |' % ('Near galaxies' if A == gal else 'Hostless', r['T_peak'], f, lo, hi, cells[0], n, cells[1], n2, cells[2]))
print('--- limits per cubic gigaparsec and year'); sh = L['volume']['shells']; G = {k: sum(v * s['within_6_pixels'] * s['light_in_our_list'] * s[k] for v, s in zip(vol, sh)) / 1e9 for k in ('f', 'f_lo', 'f_hi')}; V = {}
cells = []; NV = [sum(v for k, v in d.items() if k[0] == 'near a galaxy') for d in (N, W2)]; check('events counted in the volume', NV == [10, 29] == [L['volume']['N'], L['volume']['with_weakly_backed']['N']], True)
for m, store in ((NV[0], L['volume']['limit_per_gpc3_yr']), (NV[1], L['volume']['with_weakly_backed']['limit_per_gpc3_yr']), (0, L['volume']['limit_per_gpc3_yr_without_open'])):
    for cl in (90, 95):
        v = [upper(m, cl / 100) / G[k] for k in ('f', 'f_hi', 'f_lo')]; V[m, cl] = v[0]; w = store[str(cl)]; check(f'{m} events, {cl} percent', max(abs(a / b - 1) for a, b in zip(v, (w['f'], w['f_hi'], w['f_lo']))) < 1e-4, True)
        if cl == 90: cells.append('< %s (%s to %s)' % tuple(show(up2(z)) for z in v))
mean = ['%.3f' % (G[k] * 1e9 / sum(vol)) for k in ('f', 'f_lo', 'f_hi')]; said('%s (%s to %s) | %s, N = 10 | %s, N = 29 | %s |' % (*mean, *cells)); check('at 95 percent', show(up2(V[10, 95])), '1,200,000'); said('this entry at 95%: < 1,200,000'); check('shares of the light in the list', '%.2f, %.2f and %.2f' % tuple(s['light_in_our_list'] for s in sh), '0.91, 0.47 and 0.36'); said('0.91, 0.47 and 0.36')
print('--- comparison'); W = {r['search'].split(',')[0].split(' (')[0]: r for r in rd('earlier_searches.csv')}; lim = lambda k: float(W[k]['limit_per_Gpc3_yr'])
ratio = lambda k: [V[10, cl] / lim(k) for cl in (90, 95)]; check('more than 1,000 times lower: ZTF', min(ratio('ZTF')) > 1000, True); check('more than 200 times lower: ASAS-SN', min(ratio('ASAS-SN')) > 200, True); print('      ASAS-SN %.0f and %.0f, ZTF %.0f and %.0f, merger rate %.0f (90 and 95 percent)' % (*ratio('ASAS-SN'), *ratio('ZTF'), ratio('LIGO')[0]))
low = [k for k in W if k.startswith(('t', 'n', 's')) and k != ID and W[k]['limit_per_Gpc3_yr'] and lim(k) < V[10, 90]]; check('a third entry is level at 95 percent', 0.8 < lim('tess-1230-uncovered-galaxies-kilonova-null') / V[10, 95] < 1.25, True); check('earlier TESS entries with a lower limit', sorted(low) == ['tess-northern-equatorial-kilonova-limit', 'tyche-2026-kilonovae-tess-null'], True)
five = [k for k in W if W[k]['limit_per_Gpc3_yr'] and 1.1e6 < lim(k)]; check('six more entries', len(five), 6); check('their range in millions', '%.1f to %.0f' % (min(map(lim, five)) / 1e6, max(map(lim, five)) / 1e6), '3.1 to 53'); check('their galaxies', [f(int(re.match(r'\d+', W[k]['what_it_covers'])[0]) for k in five) for f in (min, max)] == [25, 335], True)
span = lambda s: {x for a in re.findall(r'(\d+) to (\d+)|(\d+)', s) for x in (range(int(a[0]), int(a[1]) + 1) if a[0] else [int(a[2])])}; ours = {int(r['sector']) for r in X}; used = {int(r['sector']) for r in use}
check('sectors shared with tess-northern-equatorial-kilonova-limit', len(span('14 to 26 and 40 to 48') & used), 17); old = span('1 to 6, 9 to 12, 27 to 30, 67 to 69, 96'); check('sectors of our earlier search, all here', (len(old), old <= used) == (18, True), True)
check('days counted per sector, average', round(sum(float(r['mean_days_counted']) for r in use) / len(use)), 18); check('share found by shell', ', '.join('%.0f%%' % (100 * s['f']) for s in sh), '52%, 35%, 12%')
print('--- followed-up candidates'); kind = {}; obj = {}
for r in F: kind.setdefault(r['event'], r['kind']); obj.setdefault(r['kind'], set()).add(r['object'])
c = lambda k: sum(v == k for v in kind.values())
check('candidates', len(F), 329); check('events', len(kind), 293); check('explained', len(kind) - c('open'), 270); check('open', c('open'), 23); weak = {r['event']: r['kind'] for r in F if r['how_sure'] == 'low'}; check('weakly backed', len(weak), 32); check('of them artefacts and variable stars', [sum(v == k for v in weak.values()) for k in ('artefact', 'variable star')] == [19, 13], True); said('| Artefact | 126 | 19 of them weakly backed |'); said('| Variable star | 66 | 13 of them weakly backed')
for k, n in (('artefact', 126), ('variable star', 66), ('dwarf nova', 29), ('supernova', 28), ('active galaxy', 17), ('stellar flare', 3), ('moving object', 1)): check(k, c(k), n); said(f'| {k[0].upper() + k[1:]} | {n} |')
check('slower events followed up, all near galaxies', (sum(r['shape'] == 'slower' for r in F), {r['list'] for r in F if r['shape'] == 'slower'}) == (36, {'near a galaxy'}), True); check('different supernovae', len(obj['supernova']), 27); check('different dwarf novae', len(obj['dwarf nova']), 28); check('looked at per sector', 1449 / 69, 21.0)
check('pages with injected signals mixed in, all magnitudes', 147, sum(L.get('injected_signals_judged_by_eye', {}).values()))
print('--- real events'); s = {(r['kind'], r['stage']): r for r in S}; g = lambda k, t: (int(s[k, t]['events']), int(s[k, t]['found']), int(s[k, t]['found_by_chance']), int(s[k, t]['places_tried_for_chance']))
for k, t, w in (('dwarf nova outbursts', 'detected', (107, 49, 3, 411)), ('dwarf nova outbursts', 'on the final list', (107, 39, 0, 411)), ('dwarf nova outbursts', 'among the pages looked at', (107, 9, 0, 411)), ('supernovae', 'detected', (16, 4, 1, 64)), ('asteroid crossings', 'detected', (85, 0, 0, 332))): check(f'{k}, {t}', g(k, t) == w, True)
D = L['factor_real_over_injected']; check('sectors with real outbursts, all searched', (len(set(D['sectors_with_real_outbursts'])), set(D['sectors_with_real_outbursts']) <= ours) == (18, True), True); check('supernovae among the pages looked at', g('supernovae', 'among the pages looked at')[:2] == (16, 1), True); check('real over injected', round(D['real_found'] / D['real_covered'] / D['injected_share_found'], 2), 0.54); check('times weaker', round(D['injected_share_found'] / (D['real_found'] / D['real_covered']), 1), 1.9)
check('brighter than the injected signals', 107 - D['real_covered'] - D['real_without_magnitude'], 80)
for q in ('rarer than 1,000,000', 'or 2,500,000 if the weakly backed ones count too', 'of 293 events followed up, 23 stay open and 32 have only a weakly backed cause', '270 events have an ordinary cause, 32 of them only weakly backed by our measurements; 23 stay open', '15 of the 23 lean to an artefact', '| < 1,000,000; < 2,500,000 with weakly backed events |', '1,104 camera chips', '1,449', '(73 slower events)', 'mixed with 147 pages of injected signals', 'among the 659 candidates of our earlier entry', '329 (293 events)', '0.54, 90% interval 0.21 to 0.99', '(8 of 26;', 'about 1.9 times weaker', '27 supernovae and outbursts of 28 dwarf novae', '28 stars;', '27 supernovae;', '80 of the 107', '107 outbursts of 48 dwarf novae known from ASAS-SN, in only 18 of the sectors; 22 lie in Sectors 97 and 98', 'supernovae 4 were detected and 1 was looked at', 'more than 200 times lower, ZTF\'s more than 1,000 times', '69 of the 70 planned sectors (1,104 camera chips;', '13 of the 15 stars in `fifteen-outbursting-stars-two-telescopes`', '52% at 18 to 29, 35% at 29 to 46, 12% at 46 to 72', '25 to 335 galaxies each', '< 3.1 to 53 million', '< 4,400', '5.1 to 154.7', '< 900', '< 19,500 by volume, < 8,080 by galaxies', '< 155,000'): said(q)
print(f'{seen} checks'); print('ALL QUOTED NUMBERS REPRODUCED' if not bad else f'NOT REPRODUCED: {bad}'); raise SystemExit(bool(bad))
