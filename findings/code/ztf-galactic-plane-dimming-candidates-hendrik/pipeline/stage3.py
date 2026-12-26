"""Stufe 3: Vetting der Stufe-2-Treffer.
Periodizität, Gleichtakt-Test mit Nachbarsternen (gleiche Belichtung), Seeing/Mond/Grenzgröße der Dip-Belichtungen,
CCD-Rand, Gaia-Nachbarn. usage: stage3.py stage2.jsonl out.jsonl"""
import sys, os, json, io, subprocess, time, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(__file__)); import lcana
from astropy.timeseries import BoxLeastSquares, LombScargle
D = os.path.join(os.path.dirname(__file__), '../data')
def irsa_tap(q):
    for a in range(5):
        r = subprocess.run(['curl','-s','-m','600','https://irsa.ipac.caltech.edu/TAP/sync','--data-urlencode',f'QUERY={q}','--data-urlencode','FORMAT=csv'],capture_output=True,text=True).stdout
        if r and not r.lstrip().startswith('<'): return pd.read_csv(io.StringIO(r))
        time.sleep(15)
    raise RuntimeError(r[:300])
def gaia_tap(q):
    for a in range(4):
        r = subprocess.run(['curl','-s','-m','300','https://gea.esac.esa.int/tap-server/tap/sync','-d','REQUEST=doQuery','-d','LANG=ADQL','-d','FORMAT=csv','--data-urlencode',f'QUERY={q}'],capture_output=True,text=True).stdout
        if r and not r.lstrip().startswith('<'): return pd.read_csv(io.StringIO(r))
        time.sleep(15)
    raise RuntimeError(r[:300])

def preselect(r):
    if r.get('status') != 'ok' or not r.get('good'): return False
    if r.get('sig_r') is None or r['sig_r'] > 0.06: return False
    if r['frac_3sig_bright'] > 0.01: return False       # allgemein variabel (Aufhellungen)
    if r['n_good'] > 12: return False
    return True

def periodic_check(c, events):
    x = c[c.filtercode == 'zr']; x = x if len(x) > 80 else c
    t, y = x.mjd.values, -x.dm.values      # Fluss-artig: Dip = kleiner (BLS sucht Absenkungen)
    ls = LombScargle(t, y); f, p = ls.autopower(minimum_frequency=1/500, maximum_frequency=20, samples_per_peak=5)
    i = np.argmax(p)
    # BLS über breites Gitter, Frequenz-gleichmäßig
    T = t.max()-t.min(); fr = np.arange(1/100, 1/0.2, 0.25/T/3); bls = BoxLeastSquares(t, y)
    r = bls.power(1/fr, [0.02, 0.04, 0.08, 0.15], objective='snr'); j = np.argmax(r.power)
    P, t0, dur = r.period[j], r.transit_time[j], r.duration[j]
    dip_t = np.concatenate([c[(c.mjd>=e['t0']-0.01)&(c.mjd<=e['t1']+0.01)&(c.dm/c.sig>4)].mjd.values for e in events])
    ph = ((dip_t - t0 + 0.5*P) % P) - 0.5*P; coh = float(np.mean(np.abs(ph) < 1.5*dur)) if len(dip_t) else 0
    # wieviele verschiedene Ereignisse (>15 d getrennt) fallen in die BLS-Phase?
    nev_inphase = len(set(np.round(dip_t[np.abs(ph) < 1.5*dur] / 15))) if len(dip_t) else 0
    return dict(ls_P=float(1/f[i]), ls_pow=float(p[i]), bls_P=float(P), bls_snr=float(r.power[j]), bls_depth=float(r.depth[j]),
                bls_dur=float(dur), dip_phase_coherence=coh, n_ev_inphase=int(nev_inphase))

def fetch_id(oid):
    fn = f'{D}/nb/{oid}.csv'; os.makedirs(f'{D}/nb', exist_ok=True)
    if os.path.exists(fn) and os.path.getsize(fn) > 0: return pd.read_csv(fn)
    for a in range(4):
        t = subprocess.run(['curl','-s','-m','180',f'https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?ID={oid}&FORMAT=csv'],capture_output=True,text=True).stdout
        if t.startswith('oid'): open(fn,'w').write(t); return pd.read_csv(io.StringIO(t))
        time.sleep(10)
    return pd.DataFrame()

def neighbour_check(ra, dec, oid, c, events, sign=+1):
    """Gleichtakt-Test: ~24 nächste ZTF-Objekte (gleiche Felder, 2') - dunkeln sie in denselben Belichtungen ab?
    Blend-Test: alle ZTF-Objekte innerhalb 8'' - zeigen sie die Dips (stärker)?"""
    from concurrent.futures import ThreadPoolExecutor
    fields = ','.join(str(int(f)) for f in c.field.unique()); me = ','.join(str(int(o)) for o in c.oid.unique())
    q = (f"SELECT oid,ra,dec,field,fid,medianmag,ngoodobs FROM ztf_objects_dr24 "
         f"WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},{1.5/60}))=1 AND field IN ({fields}) AND ngoodobs>=80")
    A = irsa_tap(q); A = A[~A.oid.isin(c.oid.unique())].copy()
    A['sep'] = np.hypot((A.ra-ra)*np.cos(np.radians(dec)), A.dec-dec)*3600
    A = A.sort_values('sep'); T2 = A[A.sep < 8]; T = A[A.sep >= 8].head(24)
    ids = list(dict.fromkeys(list(T.oid) + list(T2.oid)))
    with ThreadPoolExecutor(6) as ex: L = list(ex.map(fetch_id, ids))
    L = [l for l in L if len(l)]
    if not L: return dict(n_nb=0)
    nb = pd.concat(L); nb = nb[(nb.catflags == 0) & (nb.magerr < 0.25)]
    nb = nb[nb.groupby('oid').mag.transform('size') >= 25].copy()
    nb['dm'] = nb.mag - nb.groupby('oid').mag.transform('median')
    nb['sig'] = np.sqrt((1.4826*nb.groupby('oid').dm.transform(lambda v: np.median(np.abs(v))))**2 + 0.5*nb.magerr**2).clip(lower=0.01)
    nb['z'] = nb.dm / nb.sig
    dipexp = c[c.isdip].expid.unique()
    far = nb[nb.oid.isin(T.oid)]; out = []
    for ex in dipexp:
        z = far[far.expid == ex]
        if len(z) < 3: continue
        out.append(dict(expid=int(ex), n=len(z), frac_dim=float(np.mean(sign * z.z > 3)), med_dm=float(np.median(z.dm))))
    frac = np.array([o['frac_dim'] for o in out]) if out else np.array([np.nan])
    close = []
    for _, t in T2.iterrows():
        z = nb[(nb.oid == t.oid) & nb.expid.isin(dipexp)]
        close.append(dict(oid=int(t.oid), sep=float(t.sep), fid=int(t.fid), medmag=float(t.medianmag), n_at_dipexp=len(z),
                          med_dm_at_dipexp=float(np.median(z.dm)) if len(z) else None, med_z_at_dipexp=float(np.median(z.z)) if len(z) else None))
    return dict(n_nb=int(far.oid.nunique()), n_dipexp=len(dipexp), n_dipexp_checked=len(out), frac_nb_dim_median=float(np.nanmedian(frac)),
                frac_nb_dim_max=float(np.nanmax(frac)), n_exp_commonmode=int(np.sum(frac > 0.2)), close_neighbours=close)

def meta_check(c):
    dexp = c[c.isdip].expid.unique().tolist()
    allexp = c.expid.unique().tolist()
    rng = np.random.default_rng(1); ref = rng.choice(allexp, min(150, len(allexp)), replace=False).tolist()
    q = lambda L: irsa_tap(f"SELECT expid,rcid,seeing,airmass,moonillf,moonesb,maglimit,crval1,crval2,crpix1,crpix2,cd11,cd12,cd21,cd22,infobits FROM ztf.ztf_current_meta_sci WHERE expid IN ({','.join(str(int(e)) for e in L)})")
    md = q(dexp[:200]); mr = q(ref)
    # rcid passend zum Objekt
    def pix(m, ra, dec):
        dra = (ra - m.crval1) * np.cos(np.radians(dec)); ddec = dec - m.crval2
        det = m.cd11*m.cd22 - m.cd12*m.cd21
        x = ( m.cd22*dra - m.cd12*ddec)/det + m.crpix1; y = (-m.cd21*dra + m.cd11*ddec)/det + m.crpix2
        return x, y
    ra, dec = c.ra.median(), c.dec.median()
    md = md.merge(c[['expid','qid','ccdid']].drop_duplicates('expid'), on='expid'); hx = lambda v: int(v,16) if isinstance(v,str) else int(v)
    md = md[md.rcid == (md.ccdid.apply(hx)-1)*4 + md.qid.apply(hx) - 1]
    x, y = pix(md, ra, dec); md['x'] = x; md['y'] = y
    edge = float(np.mean((x < 40) | (x > 3072-40) | (y < 40) | (y > 3080-40))) if len(md) else np.nan
    return dict(n_dipexp_meta=len(md), seeing_dip_med=float(md.seeing.median()) if len(md) else None, seeing_ref_med=float(mr.seeing.median()),
                moon_dip_med=float(md.moonillf.median()) if len(md) else None, moon_ref_med=float(mr.moonillf.median()),
                maglim_dip_med=float(md.maglimit.median()) if len(md) else None, maglim_ref_med=float(mr.maglimit.median()),
                frac_dip_edge=edge, frac_dip_seeing_gt3=float(np.mean(md.seeing > 3.0)) if len(md) else None,
                frac_ref_seeing_gt3=float(np.mean(mr.seeing > 3.0)), x_med=float(np.median(x)) if len(md) else None, y_med=float(np.median(y)) if len(md) else None)

def gaia_check(ra, dec):
    g = gaia_tap(f"SELECT source_id, ra, dec, phot_g_mean_mag, bp_rp, parallax, parallax_over_error, ruwe, phot_variable_flag, DISTANCE(POINT('ICRS',ra,dec),POINT('ICRS',{ra},{dec}))*3600 AS sep FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},{12/3600})) ORDER BY sep")
    return g

if __name__ == '__main__':
    R = [json.loads(l) for l in open(sys.argv[1])]; out = sys.argv[2]
    done = set(json.loads(l)['oid'] for l in open(out)) if os.path.exists(out) else set()
    fo = open(out, 'a'); sel = [r for r in R if preselect(r) and r['oid'] not in done]
    print(len(sel), 'zu prüfen', flush=True)
    for r in sel:
        try:
            raw = pd.read_csv(f"{D}/lc/{r['oid']}.csv"); c = lcana.clean(raw)
            c['z'] = c.dm/c.sig; c['isdip'] = (c.z > 4) & (c.dm > 0.08)
            ev = [e for e in r['events'] if (e['n_nights'] >= 2 or e['two_filter_same_night']) and e['n_pts'] >= 3]
            v = dict(oid=r['oid'], ra=r['ra'], dec=r['dec'])
            v['per'] = periodic_check(c, ev)
            v['periodic'] = bool((v['per']['n_ev_inphase'] >= 3 and v['per']['bls_snr'] > 5) or v['per']['ls_pow'] > 0.25)
            if not v['periodic']:
                v['meta'] = meta_check(c)
                v['nb'] = neighbour_check(r['ra'], r['dec'], r['oid'], c, ev)
                g = gaia_check(r['ra'], r['dec']); v['gaia'] = g.head(6).to_dict('records')
            fo.write(json.dumps(v, default=float) + '\n'); fo.flush(); print(r['oid'], 'ok', flush=True)
        except Exception as e:
            import traceback; traceback.print_exc(); print(r['oid'], 'fehler', e, flush=True)

def eb_test(d, pmin=0.3, pmax=200):
    """Strengerer Periodizitätstest auf allen Filtern (Δmag je oid normiert): BLS (likelihood) + Faltung der schwachen Punkte.
    periodisch (Bedeckungsveränderlicher), wenn >=4 verschiedene Nächte mit z>3 in die Bedeckungsphase fallen und >50 % aller z>3-Punkte dort liegen."""
    t = d.mjd.values; y = -d.dm.values; dy = d.sig.values
    T = t.max() - t.min(); fr = np.arange(1 / pmax, 1 / pmin, 0.2 / T / 3)
    bls = BoxLeastSquares(t, y, dy)
    durs = [0.02, 0.04, 0.08, 0.15, 0.25]
    r = bls.power(1 / fr, durs, objective='likelihood'); j = np.argmax(r.power)
    P, t0, dur = float(r.period[j]), float(r.transit_time[j]), float(r.duration[j])
    z = d.dm.values / dy; dim = z > 3
    ph = ((t - t0 + 0.5 * P) % P) - 0.5 * P; win = np.abs(ph) < max(0.75 * dur, 0.005 * P)
    f_in = float(np.mean(win[dim])) if dim.any() else 0.0; w = float(np.mean(win))
    n_in = int(len(np.unique(np.floor(t[dim & win] - 0.3))))
    n_dim_n = int(len(np.unique(np.floor(t[dim] - 0.3))))
    eb = bool(n_in >= 4 and f_in > 0.5 and f_in / max(w, 1e-4) > 5)
    return dict(P=P, t0=t0, dur=dur, depth=float(r.depth[j]), f_in=f_in, w=w, n_nights_in=n_in, n_nights_dim=n_dim_n, eb=eb)
