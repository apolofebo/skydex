"""Stufe 2: ZTF-Lichtkurven holen (IRSA-API, DR-aktuell) und nicht periodische Dips suchen.
Funktionen werden auch von Injektion/Nullkontrolle benutzt."""
import io, os, time, subprocess, numpy as np, pandas as pd
from astropy.timeseries import LombScargle, BoxLeastSquares
LCDIR = os.path.join(os.path.dirname(__file__), '../data/lc')
def fetch(ra, dec, key, rad=0.0004):
    os.makedirs(LCDIR, exist_ok=True); fn = f'{LCDIR}/{key}.csv'
    if os.path.exists(fn) and os.path.getsize(fn) > 0: return pd.read_csv(fn)
    url = f'https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+{ra}+{dec}+{rad}&FORMAT=csv'
    for a in range(5):
        t = subprocess.run(['curl','-s','-m','180',url],capture_output=True,text=True).stdout
        if t.startswith('oid'): break
        time.sleep(10*(a+1))
    else: raise RuntimeError('fetch failed '+t[:200])
    open(fn,'w').write(t); return pd.read_csv(io.StringIO(t))

def clean(df):
    d = df[(df.catflags == 0) & (df.magerr < 0.25) & (df.mag < df.limitmag - 0.2)].copy()
    # nur Objekte (oid) mit genug Punkten; je oid auf Median normieren (Feld/CCD-Versätze)
    g = d.groupby('oid').mag
    d['n_oid'] = g.transform('size'); d = d[d.n_oid >= 25].copy()
    d['med'] = d.groupby('oid').mag.transform('median'); d['dm'] = d.mag - d.med
    mad = d.groupby('oid').dm.transform(lambda x: 1.4826*np.median(np.abs(x)))
    d['sig'] = np.sqrt(mad**2 + 0.5*d.magerr**2).clip(lower=0.01)
    return d

def find_dips(d, kmin=4.0, depmin=0.08, sign=+1):
    """sign=+1: Verdunkelungen (größere Magnitude); sign=-1: Aufhellungen (Nullkontrolle)."""
    d = d.copy(); d['z'] = sign*d.dm/d.sig
    d['isdip'] = (d.z > kmin) & (sign*d.dm > depmin)
    dp = d[d.isdip].sort_values('mjd')
    if len(dp) == 0: return dict(n_dip_pts=0, n_events=0, events=[], good=False)
    # Ereignisse: Lücke > 15 d trennt
    ev = np.cumsum(np.r_[0, np.diff(dp.mjd.values) > 15]); events = []
    for e in np.unique(ev):
        x = dp[ev == e]
        nights = np.unique(np.floor(x.mjd.values - 0.3))
        filt = sorted(set(x.filtercode))
        # gleiche Nacht in 2 Filtern?
        two_f = any(len(set(x[np.floor(x.mjd-0.3)==n].filtercode)) > 1 for n in nights)
        # Gegenprobe: Punkte in diesem Zeitfenster, die NICHT tief sind (Konsistenz)
        win = d[(d.mjd > x.mjd.min()-0.5) & (d.mjd < x.mjd.max()+0.5)]
        events.append(dict(t0=float(x.mjd.min()), t1=float(x.mjd.max()), n_pts=int(len(x)), n_nights=int(len(nights)),
                           filters=filt, two_filter_same_night=bool(two_f), depth=float(sign*x.dm.max()),
                           zmax=float(x.z.max()), frac_in_window=float(len(x)/max(1,len(win)))))
    good_ev = [e for e in events if (e['n_nights'] >= 2 or e['two_filter_same_night']) and e['n_pts'] >= 3]
    return dict(n_dip_pts=int(len(dp)), n_events=len(events), n_good=len(good_ev), events=events, good=len(good_ev) > 0,
                maxdepth=float(max(e['depth'] for e in events)))

def periodicity(d, band='zr'):
    x = d[d.filtercode == band]
    if len(x) < 60: x = d
    t, y = x.mjd.values, x.dm.values
    f, p = LombScargle(t, y).autopower(minimum_frequency=1/300, maximum_frequency=10, samples_per_peak=5)
    i = np.argmax(p); ls_P, ls_pow = 1/f[i], p[i]
    bls = BoxLeastSquares(t, y); periods = np.exp(np.linspace(np.log(0.25), np.log(60), 30000))
    r = bls.power(periods, [0.02,0.05,0.1,0.2], objective='snr')
    j = np.argmax(r.power)
    return dict(ls_P=float(ls_P), ls_pow=float(ls_pow), bls_P=float(r.period[j]), bls_snr=float(r.power[j]),
                bls_depth=float(r.depth[j]), bls_dur=float(r.duration[j]), bls_t0=float(r.transit_time[j]))

def phase_coherent(d, ev_times, P, t0, dur):
    """Fallen alle Dip-Punkte bei Periode P in eine Phase (|phase|<dur)? -> periodisch (Bedeckungsveränderlicher)."""
    ph = ((np.asarray(ev_times) - t0 + 0.5*P) % P) - 0.5*P
    return float(np.mean(np.abs(ph) < max(dur, 0.03*P)))
