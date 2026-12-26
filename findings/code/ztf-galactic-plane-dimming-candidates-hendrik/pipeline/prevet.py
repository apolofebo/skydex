"""Vorprüfung der Stufe-1-Treffer auf der gespeicherten r-Lichtkurve (Parquet): Grundlinie IQR<0.12 mag, Kohärenz>=0.5 in mind. einem guten Ereignis,
kein Blend-Hinweis (ZTF-Nachbar <10" mit Dip im Fenster). Schreibt Liste der Überlebenden.  usage: prevet.py OUT.json"""
import json, glob, sys, numpy as np
res = []; n = 0
for fn in sorted(glob.glob('../data/quadrants/*.json')):
    J = json.load(open(fn))
    for c in J.get('cands', []):
        n += 1; L = c['lc']; t = np.array(L['t']); m = np.array(L['m']); e = np.array(L['e']); f = np.array(L['f']); bad = np.array(L['bad'])
        g = (f == 0) & (e < 0.25) & (bad == 0); med = np.median(m[g]); dm = m - med
        mad = 1.4826 * np.median(np.abs(dm[g])); sig = np.clip(np.sqrt(mad**2 + 0.5*e**2), 0.01, None); z = dm / sig
        iqr = float(np.subtract(*np.percentile(dm[g], [75, 25])))
        coh = []
        for ev in c['events']:
            if ev['n_pts'] >= 3 and ev['n_nights'] >= 2:
                w = g & (t >= ev['t0'] - 0.01) & (t <= ev['t1'] + 0.01); coh.append(float(np.mean(z[w] > 2.5)) if w.any() else 0.)
        blend = any((nb['max_z_win'] or 0) > 4 and (nb['max_dm_win'] or 0) > 0.1 for nb in c.get('neighbours', []))
        keep = iqr < 0.12 and max(coh, default=0) >= 0.5 and not blend
        if keep: res.append(dict(quadrant=J['summary']['tag'], oid=c['oid'], ra=c['ra'], dec=c['dec'], iqr=iqr, coh=coh))
json.dump(res, open(sys.argv[1], 'w')); print('Stufe-1-Treffer', n, 'nach Vorprüfung', len(res))
