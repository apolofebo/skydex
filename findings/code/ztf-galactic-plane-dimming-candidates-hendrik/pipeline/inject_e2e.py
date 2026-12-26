"""End-zu-End-Injektion an zufälligen Kontrollsternen (controls.csv, r 17-20, ohne Vorauswahl):
volle API-Lichtkurve (alle Filter), künstliche Delle in allen Filtern (staubartig: Tiefe_g = 1.3 x Tiefe_r, Tiefe_i = 0.8 x),
dann dieselbe Kette: Stufe-1-Detektion (r) -> Zweitfilter-Test -> Kohärenz -> Grundlinie (IQR) -> Stufe A/B.
Zusätzlich Nullkontrolle ohne Injektion (Dips und Aufhellungen) auf denselben Sternen.
usage: inject_e2e.py controls.csv out.json NSTARS"""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(__file__))
import lcana
from concurrent.futures import ThreadPoolExecutor
sys.argv_saved = sys.argv; sys.argv = ['q', '0', '0', '0', '/tmp']
src = open(os.path.join(os.path.dirname(__file__), 'quadrant.py')).read().replace('\nmain()\n', '\n')
exec(src)                     # detect, star_stats, dip_profile
sys.argv = sys.argv_saved
from final import coherent_events, tier

C = pd.read_csv(sys.argv[1]).sample(frac=1, random_state=5).head(int(sys.argv[3])); rng = np.random.default_rng(11)
SCALE = {'zr': 1.0, 'zg': 1.3, 'zi': 0.8}

def chain(raw, sign=+1):
    """gibt Stufe (None/'A'/'B') und Zwischenergebnisse zurück"""
    d = lcana.clean(raw)
    if sign < 0: d['mag'] = 2 * d.med - d.mag; d['dm'] = -d.dm
    r = d[d.filtercode == 'zr']
    if len(r) < 150: return dict(stage='zu_wenig')
    g = np.ones(len(r), bool)
    med, dm, sig, mad = star_stats(r.mag.values, r.magerr.values, g)
    det = detect(r.mjd.values, dm, sig, g, +1)
    if not det['good']: return dict(stage='s1_nein')
    d['z'] = d.dm / d.sig; d['isdip'] = (d.z > 4) & (d.dm > 0.1)
    goodev = [e for e in det['events'] if e['n_pts'] >= 3 and e['n_nights'] >= 2]
    other = []
    for e in goodev:
        for fc in ['zg', 'zi']:
            x = d[(d.filtercode == fc) & (d.mjd > e['t0'] - 1) & (d.mjd < e['t1'] + 1)]
            if len(x): other.append(dict(t0=e['t0'], filt=fc, n=len(x), n_dip=int(x.isdip.sum())))
    v = dict(events_r=goodev, other_filters=other, blend_flag=False)
    iqr = float(np.subtract(*np.percentile(d[d.filtercode == 'zr'].dm, [75, 25])))
    evc = coherent_events(v, d); t = tier(v, evc) if iqr < 0.12 else None
    return dict(stage=t or 's3_nein', iqr=iqr, events=goodev)

def work(row):
    try: raw = lcana.fetch(row.ra, row.dec, f'c{int(row.oid)}')
    except Exception as ex: return None
    raw = raw[raw.catflags == 0].copy()
    if (raw.filtercode == 'zr').sum() < 150: return None
    res = dict(oid=int(row.oid), null_dip=chain(raw, +1)['stage'], null_inv=chain(raw, -1)['stage'], inj=[])
    rs = np.random.default_rng(int(row.oid) % 2**32)
    for k in range(4):
        depth = float(10 ** rs.uniform(np.log10(0.05), np.log10(1.5))); dur = float(10 ** rs.uniform(np.log10(0.3), np.log10(60)))
        nd = int(rs.integers(1, 4)); tcs = rs.choice(raw[raw.filtercode == 'zr'].mjd.values, nd)
        x = raw.copy(); t = x.mjd.values
        add = sum(dip_profile(t, tc, dur, depth) for tc in tcs) * x.filtercode.map(SCALE).fillna(1.0).values
        x['mag'] = x.mag + add
        c = chain(x)
        hit = c['stage'] in ('A', 'B') and any(any(e['t0'] - 3 * dur <= tc <= e['t1'] + 3 * dur for tc in tcs) for e in c.get('events', []))
        res['inj'].append(dict(depth=depth, dur=dur, nd=nd, stage=c['stage'], rec=bool(hit)))
    return res

with ThreadPoolExecutor(8) as ex: R = [r for r in ex.map(work, [r for _, r in C.iterrows()]) if r]
json.dump(R, open(sys.argv[2], 'w'))
inj = pd.DataFrame([i for r in R for i in r['inj']])
print('Sterne', len(R), 'Null Dips A/B:', sum(r['null_dip'] in ('A', 'B') for r in R), 'Null Aufhellungen A/B:', sum(r['null_inv'] in ('A', 'B') for r in R))
print('Injektion gesamt', inj.rec.mean(), 'tief>0.3 & Dauer>3 d', inj[(inj.depth > 0.3) & (inj.dur > 3)].rec.mean())
print(inj.stage.value_counts())
