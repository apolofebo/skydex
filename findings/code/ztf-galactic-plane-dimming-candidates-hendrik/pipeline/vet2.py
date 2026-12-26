"""Vetting der Quadranten-Kandidaten.
 - volle Lichtkurve (alle Filter, expid, limitmag) über die IRSA-API
 - Dip auch in g/i? (gleiche Nacht +-1 d)
 - Periodizität (LS, BLS, Phasenkohärenz der Dip-Zeiten)
 - Seeing/Mond/Grenzgröße/CCD-Rand der Dip-Belichtungen (ztf_current_meta_sci)
 - Blend: ZTF-Nachbarn <10" (aus Quadrantendatei) + Gaia DR3 <10"
 - Grafik
usage: vet2.py QUADDIR OUT.jsonl PNGDIR"""
import sys, os, json, glob, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(__file__))
import lcana, plotlc
from stage3 import periodic_check, meta_check, gaia_check

FULL = False
SIGN = +1
def vet(c):
    raw = lcana.fetch(c['ra'], c['dec'], f"q{c['oid']}", rad=0.0004)
    d = lcana.clean(raw)
    if SIGN < 0: d['mag'] = 2*d.med - d.mag; d['dm'] = -d.dm
    d['z'] = d.dm / d.sig; d['isdip'] = (d.z > 4) & (d.dm > 0.1)
    goodev = [e for e in c['events'] if e['n_pts'] >= 3 and e['n_nights'] >= 2]
    v = dict(oid=c['oid'], ra=c['ra'], dec=c['dec'], med_r=c['med'], mad_r=c['mad'], n_r=c['n'], events_r=goodev, n_events_all=c['n_events'])
    # andere Filter während der r-Ereignisse
    other = []
    for e in goodev:
        for fc in ['zg', 'zi']:
            x = d[(d.filtercode == fc) & (d.mjd > e['t0'] - 1) & (d.mjd < e['t1'] + 1)]
            if len(x): other.append(dict(t0=e['t0'], filt=fc, n=len(x), n_dip=int(x.isdip.sum()), max_dm=float(x.dm.max()), max_z=float(x.z.max())))
    v['other_filters'] = other
    v['confirmed_2filter'] = any(o['n_dip'] >= 1 for o in other)
    # API-Lichtkurve: Dips in r reproduziert?
    rr = d[d.filtercode == 'zr']
    v['api_r_dip_pts'] = int(sum(((rr.mjd > e['t0'] - 0.5) & (rr.mjd < e['t1'] + 0.5) & rr.isdip).sum() for e in goodev))
    if v['confirmed_2filter'] or FULL:
        try: v['per'] = periodic_check(d, goodev)
        except Exception as ex: v['per'] = dict(err=str(ex))
    else: v['per'] = {}
    if FULL:
        try: v['meta'] = meta_check(d)
        except Exception as ex: v['meta'] = dict(err=str(ex)[:200])
        try:
            g = gaia_check(c['ra'], c['dec']); v['gaia'] = g.head(8).to_dict('records')
        except Exception as ex: v['gaia'] = []; v['gaia_err'] = str(ex)[:200]
    v['ztf_neighbours'] = c.get('neighbours', [])
    v['blend_flag'] = any((n['max_z_win'] or 0) > 4 and (n['max_dm_win'] or 0) > 0.1 for n in v['ztf_neighbours'])
    v['n_bands'] = int(d.filtercode.nunique())
    return v, d, raw

if __name__ == '__main__':
    qd, out, pngdir = sys.argv[1:4]; os.makedirs(pngdir, exist_ok=True)
    KEY = sys.argv[4] if len(sys.argv) > 4 else 'cands'   # 'cands' oder 'inverted' (Nullkontrolle)
    SUB = int(sys.argv[5]) if len(sys.argv) > 5 else 10**9
    done = set(json.loads(l)['oid'] for l in open(out)) if os.path.exists(out) else set()
    fo = open(out, 'a')
    for fn in sorted(glob.glob(f'{qd}/*.json')):
        J = json.load(open(fn))
        L = J.get(KEY, [])
        if KEY == 'inverted': globals()['SIGN'] = -1
        if KEY == 'inverted':
            import random; random.Random(1).shuffle(L); L = L[:SUB]
            for c in L: c.setdefault('n_events', len(c['events'])); c.setdefault('mad', None); c.setdefault('n', None)
        L = [c for c in L if c['oid'] not in done]
        def one(c):
            try:
                v, d, raw = vet(c); v['quadrant'] = J['summary']['tag']
                ttl = f"ZTF oid {c['oid']}  RA {c['ra']:.5f} Dec {c['dec']:+.5f}  r_med {c['med']:.2f}  [{v['quadrant']}]"
                if KEY == 'cands' and v['confirmed_2filter']:
                    plotlc.plot(d, ttl, f"{pngdir}/{c['oid']}.png", [dict(t0=e['t0'], t1=e['t1'], depth=e['depth'], n_nights=e['n_nights']) for e in v['events_r']], raw)
                return v
            except Exception as ex:
                print(c['oid'], 'fehler', ex, flush=True); return None
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(8) as ex:
            for v in ex.map(one, L):
                if v is not None: fo.write(json.dumps(v, default=float) + '\n'); fo.flush()
