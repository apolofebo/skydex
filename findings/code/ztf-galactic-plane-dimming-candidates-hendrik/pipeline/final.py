"""Letzte automatische Stufe: Stufe A (Dip auch in g oder i, gleiche Zeit) / Stufe B (keine Fremdfilter-Abdeckung, aber starkes Mehr-Nacht-Ereignis in r).
Für A/B: Bedeckungstest (alle Filter), Seeing/Mond/Grenzgröße/CCD-Rand, Gaia-DR3-Nachbarn, Grafik.
usage: final.py vet_light.jsonl out.jsonl PNGDIR [sign]"""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(__file__))
import lcana, plotlc
from stage3 import eb_test, meta_check, gaia_check

def coherent_events(v, d):
    """Kohärenz: Anteil der r-Punkte im Ereignisfenster mit z>2.5 (zusammenhängender Dip statt verstreuter Ausreißer)."""
    r = d[d.filtercode == 'zr']; out = []
    for e in v['events_r']:
        x = r[(r.mjd >= e['t0'] - 0.01) & (r.mjd <= e['t1'] + 0.01)]
        e = dict(e); e['coh'] = float(np.mean(x.z > 2.5)) if len(x) else 0.0; e['n_win'] = int(len(x)); out.append(e)
    return out

def tier(v, evc):
    if v.get('blend_flag'): return None
    ok = [e for e in evc if e['coh'] >= 0.5]
    if not ok: return None
    win = [(e['t0'] - 1, e['t1'] + 1) for e in ok]
    if any((o['n_dip'] >= 2 or (o['n_dip'] >= 1 and o['n'] <= 2)) and any(a <= o['t0'] <= b for a, b in win) for o in v['other_filters']): return 'A'
    if any(o['filt'] == 'zg' and any(a <= o['t0'] <= b for a, b in win) for o in v['other_filters']): return None   # g vorhanden, aber flach
    strong = [e for e in ok if e['n_nights'] >= 3 and e['n_pts'] >= 5 and e['zmax'] >= 6]
    return 'B' if strong else None

if __name__ == '__main__':
    V = [json.loads(l) for l in open(sys.argv[1])]; out = sys.argv[2]; png = sys.argv[3]; sign = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    os.makedirs(png, exist_ok=True)
    done = set(json.loads(l)['oid'] for l in open(out)) if os.path.exists(out) else set()
    fo = open(out, 'a')
    keep = set(x['oid'] for x in json.load(open(os.path.join(os.path.dirname(__file__), '../data/prevet.json')))) if sign > 0 else None
    for v in V:
        if v['oid'] in done or (keep is not None and v['oid'] not in keep): continue
        raw = pd.read_csv(f"{lcana.LCDIR}/q{v['oid']}.csv"); d = lcana.clean(raw)
        if sign < 0: d['mag'] = 2 * d.med - d.mag; d['dm'] = -d.dm
        d['z'] = d.dm / d.sig; d['isdip'] = (d.z > 4) & (d.dm > 0.1)
        rr = d[d.filtercode == 'zr']; iqr = float(np.subtract(*np.percentile(rr.dm, [75, 25]))) if len(rr) > 20 else 9.
        evc = coherent_events(v, d); t = tier(v, evc) if iqr < 0.12 else None   # ruhige Grundlinie verlangt
        if t is None: continue
        w = dict(oid=v['oid'], ra=v['ra'], dec=v['dec'], tier=t, iqr_r=iqr, quadrant=v['quadrant'], med_r=v['med_r'], events_r=evc, other_filters=v['other_filters'],
                 ztf_neighbours=v['ztf_neighbours'])
        try: w['eb'] = eb_test(d)
        except Exception as ex: w['eb'] = dict(err=str(ex), eb=False)
        from astropy.timeseries import LombScargle
        x = d[d.filtercode == 'zr']; f, p = LombScargle(x.mjd, x.dm).autopower(minimum_frequency=1/500, maximum_frequency=20, samples_per_peak=5)
        w['ls_P'] = float(1 / f[np.argmax(p)]); w['ls_pow'] = float(p.max())
        w['periodic'] = bool(w['eb'].get('eb'))   # LS nur informativ (Stufen/Trends erzeugen 1-d-Aliasse)
        if not w['periodic'] and sign > 0:
            try: w['meta'] = meta_check(d)
            except Exception as ex: w['meta'] = dict(err=str(ex)[:200])
            try: w['gaia'] = gaia_check(v['ra'], v['dec']).head(8).to_dict('records')
            except Exception as ex: w['gaia'] = []; w['gaia_err'] = str(ex)[:200]
            ttl = f"ZTF oid {v['oid']}  RA {v['ra']:.5f} Dec {v['dec']:+.5f}  r_med {v['med_r']:.2f}  Stufe {t}"
            plotlc.plot(d, ttl, f"{png}/{v['oid']}.png", [dict(t0=e['t0'], t1=e['t1'], depth=e['depth'], n_nights=e['n_nights']) for e in v['events_r']], raw)
        fo.write(json.dumps(w, default=float) + '\n'); fo.flush(); print(v['oid'], t, w['periodic'], flush=True)
