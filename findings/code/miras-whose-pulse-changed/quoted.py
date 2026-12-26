"""The numbers of the entry, compared with what verify.py has just computed."""
import math
def run(P, R, check):
    print('\nPeriods and errors in the text')
    for key, per, err in (('a1', 258.3, 1.6), ('a4', 214.4, 1.2), ('a5', 216.4, 2.6), ('a6', 197.7, 1.7), ('a8', 196, 2), ('b1', 421.3, 2.1), ('b3', 471.0, 3.3), ('c1', 322.1, 1.3), ('c2', 339, None), ('c3', 367.8, 1.8), ('d1', 305.2, .9), ('d5', 331.5, 5.3), ('d6', 379.2, 2.2)):
        check(key + ' period', P[key][0], per, .5 if per == int(per) else .06); check(key + ' error', P[key][1], err, .5 if err == int(err) else .06) if err else None
    check('OGLE-BLG-LPV-225280, ASAS-SN after 2023', P['a10'][0], 179, .5); print('      (half a year is 182.6 d)')
    for what, keys, lo, hi in (('LMC V1325, ASAS-SN', ('b4', 'b5', 'b6'), 470, 487), ('LMC V1325, Gaia and ASAS-SN', ('b3', 'b4', 'b5', 'b6'), 470, 487), ('V0646 CrA, ASAS-SN', ('d7', 'd8', 'd9'), 367, 391)):
        q = [P[k][0] for k in keys]; check(what + ', lowest', min(q), lo, .5); check(what + ', highest', max(q), hi, .5)
    q = [P['d%d' % i][0] for i in range(1, 6)]; check('V0646 CrA: each of the five plate stretches longer than the one before', float(all(a < b for a, b in zip(q, q[1:]))), 1, 0)
    print('\nChanges')
    for what, a, b, want in (('OGLE-BLG-LPV-225280', 'a1', 'a6', -23), ('V0646 CrA', 'd1', 'd6', 24), ('OGLE-LMC-LPV-66916', 'c1', 'c3', 14), ('LMC V1325', 'b1', 'b3', 12)): check(what + ', percent', 100 * (P[b][0] / P[a][0] - 1), want, .5)
    rate = lambda a, b: (P[b][0] - P[a][0]) / (P[b][2] - P[a][2])
    check('OGLE alone, days per year', rate('a1', 'a4'), -3.6, .06); check('Gaia alone, days per year', rate('a5', 'a6'), -7.5, .06); check('  its error', math.hypot(P['a5'][1], P['a6'][1]) / (P['a6'][2] - P['a5'][2]), 1.2, .06)
    check('radius, if period goes as radius^1.94: percent', 100 * ((P['a6'][0] / P['a1'][0]) ** (1 / 1.94) - 1), -13, .5)
    print('\nOGLE bulge Miras in both catalogues')
    q = [float(r['period_ogle4_days']) / float(r['period_ogle3_days']) - 1 for r in R('ogle_bulge_miras.csv')]; check('stars', len(q), 6417, 0); check('period differs by 10 to 40 percent', sum(.1 < abs(x) < .4 for x in q), 18, 0); check('by more than 40 percent (multiples of the period)', sum(abs(x) >= .4 for x in q), 5, 0)
    S = {r['star']: r for r in R('stars.csv')}; check('OGLE catalogue periods of OGLE-BLG-LPV-225280', float(next(r for r in R('ogle_bulge_miras.csv') if r['ogle_blg_lpv'] == '225280')['period_ogle3_days']), 257.5, 0); check('  and', float(next(r for r in R('ogle_bulge_miras.csv') if r['ogle_blg_lpv'] == '225280')['period_ogle4_days']), 223.5, 0)
    for s, p in (('OGLE-BLG-LPV-225280', 206), ('LMC V1325', 476), ('OGLE-LMC-LPV-66916', 369), ('V0646 CrA', 373)): check(s + ', period in the Gaia DR4 catalogue', float(S[s]['period_gaia_dr4_days']), p, .5)
    for n, p in (('381', 381), ('410', 410), ('404.9', 405), ('407.5', 407)): check('LMC V1325, published period ' + n, float(n) if n in S['LMC V1325']['older_published_periods'] else 0, p, .51)
