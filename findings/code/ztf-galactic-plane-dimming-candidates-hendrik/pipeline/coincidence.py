"""Koinzidenztest: zählt für jeden Endkandidaten andere Stufe-1-Treffer im selben ZTF-Feld (alle Quadranten), deren gute Ereignisse
zeitlich überlappen (±3 d). >=2 solche Sterne -> Gleichtakt-/Systematik-Verdacht.  usage: coincidence.py final.jsonl cands|inverted out.json"""
import json, glob, sys, collections
F = [json.loads(l) for l in open(sys.argv[1])]; key = sys.argv[2]
ev = collections.defaultdict(list)
for fn in glob.glob('../data/quadrants/*.json'):
    J = json.load(open(fn)); fld = J['summary']['field']
    for c in J.get(key, []):
        for e in c['events']:
            if e['n_pts'] >= 3 and e['n_nights'] >= 2: ev[fld].append((c['oid'], e['t0'], e['t1']))
R = {}
for w in F:
    fld = int(w['quadrant'][1:7]); mine = [(e['t0'], e['t1']) for e in w['events_r'] if e.get('coh', 1) >= 0.5]
    def count(sh):
        o = set()
        for oid, a, b in ev[fld]:
            if oid == w['oid']: continue
            if any(a <= t1 + sh + 3 and b >= t0 + sh - 3 for t0, t1 in mine): o.add(oid)
        return o
    others = count(0); bk = [len(count(s)) for s in (-1095, -730, -365, 365, 730, 1095)]
    bkg = sum(bk) / len(bk)
    R[str(w['oid'])] = dict(n_coinc=len(others), bkg=bkg, flag=bool(len(others) > 3 * bkg + 3), coinc=sorted(others)[:20])
json.dump(R, open(sys.argv[3], 'w'), indent=1)
for w in F:
    if not w['periodic']: r = R[str(w['oid'])]; print(w['oid'], w['tier'], r['n_coinc'], round(r['bkg'], 1), 'GLEICHTAKT' if r['flag'] else '')
