"""Hauptsuche: komplette ZTF-DR24-Parquet-Lichtkurvendatei eines Feld/CCD/Quadranten (r-Band) durchsuchen.

Schritte je Quadrant:
 1. Datei laden (alle Objekte), Auswahl: >=150 Epochen, Median r 17..20 (catflags==0).
 2. Belichtungen aus hmjd clustern; Gleichtakt-Statistik über alle Sterne des Quadranten
    -> schlechte Belichtungen (viele Sterne gleichzeitig zu schwach/hell, Medianversatz, wenige Sterne) maskieren.
 3. Dip-Suche je Stern (nicht periodisch wird später geprüft): Punkte mit z>4 und dm>0.1 mag,
    Ereignis = Gruppe (Lücke >15 d), gut wenn >=3 Punkte in >=2 Nächten; ruhige Grundlinie.
 4. Nullkontrolle: identische Suche nach Aufhellungen (Vorzeichen umgedreht).
 5. Injektion: 300 zufällige Sterne, künstliche Dips, gleiche Kette inkl. Maskierung.
 6. Für Kandidaten: Nachbarn <10" aus derselben Datei (Blend-Test), Lichtkurve gesichert.
usage: quadrant.py FIELD CCD Q OUTDIR
"""
import sys, os, json, time, subprocess, numpy as np, pyarrow.parquet as pq, pyarrow as pa, pyarrow.compute as pc

F, C, Q, OUT = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
TAG = f'f{F:06d}_c{C:02d}_q{Q}'
SCR = os.environ.get('ZTF_SCRATCH', '/tmp/ztfq'); os.makedirs(SCR, exist_ok=True); os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(F * 100 + C * 10 + Q)

def download(band):
    url = f'https://irsa.ipac.caltech.edu/data/ZTF/lc/lc_dr24/{F // 1000}/field{F:06d}/ztf_{F:06d}_{band}_c{C:02d}_q{Q}_dr24.parquet'
    fn = f'{SCR}/{TAG}_{band}.parquet'
    for a in range(4):
        r = subprocess.run(['curl', '-s', '-f', '-m', '3600', '-o', fn, url])
        if r.returncode == 0: return fn
        if r.returncode == 22: return None   # 404: Datei existiert nicht
        time.sleep(30)
    return None

COLS = ['objectid', 'objra', 'objdec', 'nepochs', 'hmjd', 'mag', 'magerr', 'catflags']
def batches(fn):
    pf = pq.ParquetFile(fn)
    for bt in pf.iter_batches(batch_size=20000, columns=COLS):
        bt = bt.filter(pc.greater_equal(bt.column('nepochs'), 30))
        if bt.num_rows == 0: continue
        off = bt.column('hmjd').offsets.to_numpy()
        fl = lambda c: bt.column(c).flatten().to_numpy()
        yield dict(oid=bt.column('objectid').to_numpy(), ra=bt.column('objra').to_numpy(), dec=bt.column('objdec').to_numpy(),
                   off=off - off[0], t=fl('hmjd'), m=fl('mag').astype(np.float64), e=fl('magerr').astype(np.float64), f=fl('catflags'))

def load_groups(fn, maxpts=12_000_000):
    """Alle Positionen (für Nachbarsuche) + vollständige Daten nur der ausgewählten Sterne (r 17-20, >=150 gute Epochen).
    Große Dateien werden in Objektgruppen mit höchstens maxpts Messpunkten zerlegt (Speicher); jede Gruppe hat eigene Gleichtakt-Statistik."""
    allo, allra, alldec = [], [], []; S = dict(oid=[], ra=[], dec=[], t=[], m=[], e=[], f=[]); lens = []
    def pack():
        D = dict(oid=np.array(S['oid']), ra=np.array(S['ra']), dec=np.array(S['dec']), off=np.r_[0, np.cumsum(lens)].astype(np.int64))
        for k in 'tmef': D[k] = np.concatenate(S[k]) if S[k] else np.array([])
        D['all_oid'] = np.concatenate(allo); D['all_ra'] = np.concatenate(allra); D['all_dec'] = np.concatenate(alldec)
        return D
    for B in batches(fn):
        if sum(lens) > maxpts:
            yield pack(); allo, allra, alldec = [], [], []; S = dict(oid=[], ra=[], dec=[], t=[], m=[], e=[], f=[]); lens = []
        allo.append(B['oid']); allra.append(B['ra']); alldec.append(B['dec'])
        off = B['off']
        for i in range(len(B['oid'])):
            sl = slice(off[i], off[i + 1]); g = (B['f'][sl] == 0) & (B['e'][sl] < 0.25)
            if g.sum() < 150: continue
            md = np.median(B['m'][sl][g])
            if not (17 <= md <= 20): continue
            S['oid'].append(B['oid'][i]); S['ra'].append(B['ra'][i]); S['dec'].append(B['dec'][i])
            for k in 'tmef': S[k].append(B[k][sl])
            lens.append(sl.stop - sl.start)
    if allo: yield pack()

def neighbour_lcs(fn, want):
    out = {}
    for B in batches(fn):
        hit = np.where(np.isin(B['oid'], list(want)))[0]
        for i in hit:
            sl = slice(B['off'][i], B['off'][i + 1]); out[int(B['oid'][i])] = (B['t'][sl], B['m'][sl], B['e'][sl], B['f'][sl])
    return out

def exposures(t):
    ts = np.round(t * 86400.0)
    u = np.unique(ts)
    grp = np.cumsum(np.r_[0, np.diff(u) > 20])        # Belichtungen >=40 s getrennt; Heliozentrik-Spreizung <10 s
    return grp[np.searchsorted(u, ts)]

def star_stats(m, e, good):
    mm = m[good]; med = np.median(mm); dm = m - med
    mad = 1.4826 * np.median(np.abs(dm[good]))
    sig = np.clip(np.sqrt(mad ** 2 + 0.5 * e ** 2), 0.01, None)
    return med, dm, sig, mad

def detect(t, dm, sig, good, sign=+1, kmin=4.0, depmin=0.1):
    z = sign * dm / sig
    use = good
    isdip = use & (z > kmin) & (sign * dm > depmin)
    nuse = use.sum()
    res = dict(frac_bright3=float(np.sum(use & (z < -3)) / max(nuse, 1)), frac_faint3=float(np.sum(use & (z > 3)) / max(nuse, 1)))
    if isdip.sum() < 3:
        res.update(good=False, n_events=0, n_good=0); return res
    td = np.sort(t[isdip]); idx = np.argsort(t[isdip]); zd = z[isdip][idx]; dd = (sign * dm[isdip])[idx]
    ev = np.cumsum(np.r_[0, np.diff(td) > 15]); events = []
    for k in np.unique(ev):
        s = ev == k; nights = np.unique(np.floor(td[s] - 0.3))
        events.append(dict(t0=float(td[s].min()), t1=float(td[s].max()), n_pts=int(s.sum()), n_nights=int(len(nights)),
                           depth=float(dd[s].max()), zmax=float(zd[s].max())))
    goodev = [x for x in events if x['n_pts'] >= 3 and x['n_nights'] >= 2]
    ok = len(goodev) >= 1 and len(events) <= 12 and res['frac_bright3'] < 0.03 and res['frac_faint3'] < 0.25
    res.update(good=bool(ok), n_events=len(events), n_good=len(goodev), events=events, n_dip_pts=int(isdip.sum()))
    return res

def dip_profile(t, tc, dur, depth):
    s1, s2 = dur / 4, dur / 2
    x = np.where(t < tc, np.exp(-0.5 * ((t - tc) / s1) ** 2), np.exp(-0.5 * ((t - tc) / s2) ** 2))
    return -2.5 * np.log10(1 - (1 - 10 ** (-0.4 * depth)) * x)

def main():
    t0 = time.time(); summary = dict(field=F, ccd=C, q=Q, tag=TAG)
    fn = f'{SCR}/{TAG}_zr.parquet'
    if not os.path.exists(fn): fn = download('zr')
    if fn is None:
        summary['status'] = 'keine_datei'; json.dump(summary, open(f'{OUT}/{TAG}.json', 'w')); return
    summary['t_download'] = round(time.time() - t0, 1); summary['bytes'] = os.path.getsize(fn)
    if summary['bytes'] > 1.2e9:   # eine Row-Group je Datei -> Spalten werden vollständig entpackt; >1,2 GB sprengt das Speicherlimit
        summary['status'] = 'zu_gross_uebersprungen'; os.remove(fn); json.dump(dict(summary=summary), open(f'{OUT}/{TAG}.json', 'w')); print(TAG, summary, flush=True); return
    acc = dict(cands=[], inverted=[], inj=[]); keys = ['n_obj_file_ge30ep', 'n_sel', 'n_exposures', 'n_bad_exposures', 'n_cand', 'n_inverted']
    for k in keys: summary[k] = 0
    summary['n_groups'] = 0; summary['base_frac_dim4'] = []
    for D in load_groups(fn):
        sm = {}; r = process(D, fn, sm)
        for k in keys: summary[k] += sm.get(k, 0)
        summary['n_groups'] += 1; summary['base_frac_dim4'].append(sm.get('base_frac_dim4'))
        if r:
            for k in acc: acc[k] += r[k]
        del D
    os.remove(fn)
    summary['status'] = 'ok'; summary['t_total'] = round(time.time() - t0, 1)
    json.dump(dict(summary=summary, **acc), open(f'{OUT}/{TAG}.json', 'w'))
    print(TAG, summary, flush=True)

def process(D, fn, summary):
    off, t, m, e, f = D['off'], D['t'], D['m'], D['e'], D['f']
    goodpt = (f == 0) & (e < 0.25) & np.isfinite(m)
    nstar = len(D['oid'])
    sel = np.arange(nstar)
    summary.update(n_obj_file_ge30ep=int(len(D['all_oid'])), n_sel=int(nstar))
    if nstar == 0: return None
    # Belichtungs-Gleichtakt
    ex = exposures(t); nex = ex.max() + 1
    zall = np.full(len(t), np.nan); dmall = np.full(len(t), np.nan); sigall = np.full(len(t), np.nan)
    for i in sel:
        sl = slice(off[i], off[i + 1]); _, dm, sig, _ = star_stats(m[sl], e[sl], goodpt[sl])
        dmall[sl] = dm; sigall[sl] = sig; zall[sl] = dm / sig
    inset = np.isfinite(zall) & goodpt
    n_ex = np.bincount(ex[inset], minlength=nex)
    fd = np.bincount(ex[inset], weights=(zall[inset] > 4), minlength=nex) / np.maximum(n_ex, 1)
    fb = np.bincount(ex[inset], weights=(zall[inset] < -4), minlength=nex) / np.maximum(n_ex, 1)
    # Median-Versatz je Belichtung
    order = np.argsort(ex[inset]); exs = ex[inset][order]; dms = dmall[inset][order]
    bounds = np.searchsorted(exs, np.arange(nex + 1)); medoff = np.array([np.median(dms[bounds[k]:bounds[k + 1]]) if bounds[k + 1] > bounds[k] else np.nan for k in range(nex)])
    nmed = np.median(n_ex[n_ex > 0]); base_fd = np.median(fd[n_ex > 0])
    bad = (n_ex < 0.3 * nmed) | (fd > max(0.01, 5 * base_fd)) | (fb > max(0.01, 5 * np.median(fb[n_ex > 0]))) | (np.abs(medoff) > 0.05)
    summary.update(n_exposures=int(nex), n_bad_exposures=int(bad.sum()), base_frac_dim4=float(base_fd))
    goodpt2 = goodpt & ~bad[ex]
    # Suche
    cands, inv_cands = [], []
    for i in sel:
        sl = slice(off[i], off[i + 1]); g = goodpt2[sl]
        if g.sum() < 100: continue
        medi, dm, sig, mad = star_stats(m[sl], e[sl], g)
        r = detect(t[sl], dm, sig, g, +1)
        if r['good']:
            r.update(oid=int(D['oid'][i]), ra=float(D['ra'][i]), dec=float(D['dec'][i]), med=float(medi), mad=float(mad), n=int(g.sum()), idx=int(i))
            cands.append(r)
        ri = detect(t[sl], dm, sig, g, -1)
        if ri['good']: inv_cands.append(dict(oid=int(D['oid'][i]), ra=float(D['ra'][i]), dec=float(D['dec'][i]), med=float(medi), events=ri['events']))
    summary.update(n_cand=len(cands), n_inverted=len(inv_cands))
    # Injektion
    inj = []
    pick = rng.choice(sel, min(max(30, int(300 * len(sel) / 15000)), len(sel)), replace=False) if len(sel) else []   # ~300 je 15 000 Sterne
    for i in pick:
        sl = slice(off[i], off[i + 1]); tt = t[sl]; g = goodpt2[sl]
        if g.sum() < 100: continue
        depth = float(10 ** rng.uniform(np.log10(0.05), np.log10(1.5))); dur = float(10 ** rng.uniform(np.log10(0.3), np.log10(60)))
        nd = int(rng.integers(1, 4)); tcs = rng.choice(tt[g], nd)
        add = sum(dip_profile(tt, tc, dur, depth) for tc in tcs)
        medi, dm, sig, mad = star_stats(m[sl] + add, e[sl], g)
        r = detect(tt, dm, sig, g, +1)
        # zählt nur, wenn ein gutes Ereignis eine Injektion überdeckt
        hit = r['good'] and any(any(ev['t0'] - 3 * dur <= tc <= ev['t1'] + 3 * dur for tc in tcs) for ev in r['events'] if ev['n_pts'] >= 3 and ev['n_nights'] >= 2)
        inj.append(dict(depth=depth, dur=dur, nd=nd, med=float(medi), mad=float(mad), n_in=int(np.sum((add > 0.5 * depth) & g)), rec=bool(hit)))
    # Nachbarn der Kandidaten (Blend) aus derselben Datei (alle Objekte >=30 Epochen) + Lichtkurve sichern
    want = {}
    for c in cands:
        sep = np.hypot((D['all_ra'] - c['ra']) * np.cos(np.radians(c['dec'])), D['all_dec'] - c['dec']) * 3600
        js = np.where((sep < 10) & (D['all_oid'] != c['oid']))[0]
        c['_nb'] = [(int(D['all_oid'][j]), float(sep[j])) for j in js]
        for j in js: want[int(D['all_oid'][j])] = 1
    NB = neighbour_lcs(fn, want) if want else {}
    for c in cands:
        i = c.pop('idx'); sl = slice(off[i], off[i + 1]); nbs = []
        wins = [(ev['t0'], ev['t1']) for ev in c['events'] if ev['n_pts'] >= 3 and ev['n_nights'] >= 2]
        for o, sp in c.pop('_nb'):
            if o not in NB: continue
            tj, mj_, ej, fj = NB[o]; gj = (fj == 0) & (ej < 0.25)
            if gj.sum() < 20: continue
            mj, dmj, sigj, _ = star_stats(mj_, ej, gj)
            inwin = np.zeros(len(tj), bool)
            for w0, w1 in wins: inwin |= (tj >= w0 - 0.5) & (tj <= w1 + 0.5)
            inwin &= gj
            nbs.append(dict(oid=o, sep=sp, med=float(mj), n_win=int(inwin.sum()),
                            max_dm_win=float(dmj[inwin].max()) if inwin.any() else None,
                            max_z_win=float((dmj / sigj)[inwin].max()) if inwin.any() else None))
        c['neighbours'] = nbs
        c['lc'] = dict(t=t[sl].round(6).tolist(), m=m[sl].round(4).tolist(), e=e[sl].round(4).tolist(), f=f[sl].tolist(), bad=bad[ex[sl]].astype(int).tolist())
    return dict(cands=cands, inverted=inv_cands, inj=inj)

main()
