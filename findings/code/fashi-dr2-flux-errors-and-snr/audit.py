"""FASHI DR1/DR2 uncertainty and signal-to-noise audit. Python 3.12."""
import argparse
import gzip
import hashlib
import io
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

HERE = Path(__file__).resolve().parent
DV, H = 6.4, 0.005


def releases(args):
    tables = {}
    for row in pd.read_csv(HERE / 'inputs.csv').itertuples(index=False):
        if args.offline:
            raw = gzip.decompress((args.offline / (row.file + '.gz')).read_bytes())
        else:
            import requests
            page = requests.get(row.url, timeout=180)
            page.raise_for_status()
            raw = page.content
        if hashlib.sha256(raw).hexdigest() != row.sha256:
            raise ValueError(f'{row.file} changed. Investigate the new release separately.')
        if args.save:
            args.save.mkdir(parents=True, exist_ok=True)
            (args.save / (row.file + '.gz')).write_bytes(gzip.compress(raw, 5, mtime=0))
        if row.file.endswith('.txt'):
            assert 'S_err - Uncertainty in integrated flux' in raw.decode()
            continue
        v = int(row.file[2])
        if v == 2:
            from exact import check
            check(raw)
        f = pd.read_csv(io.BytesIO(raw), skiprows=[1] if v == 1 else None)
        f.rename(columns={'ID_FASHI': 'fashi_id', 'SNR': 'snr', 'cz': 'v_opt', 'cz_err': 'v_opt_err',
                          'S_bf_err': 'S_err'}, inplace=True)
        assert len(f) == f.fashi_id.nunique() == (41741 if v == 1 else 156411)
        assert (f.F_peak_err == f.rms).all()
        assert f[['ra', 'dec', 'v_opt']].notna().all().all()
        tables[v] = f
    return tables[1], tables[2]


def full_width(w):
    return np.sqrt(DV * w)


def half_width(w):
    return np.sqrt(2 * DV * w)


def capped(w):
    return w * np.sqrt(2 * DV / np.minimum(w, 400))


def compare(f, version):
    # x = S_bf/rms = SNR * A(W50). Each denominator A increases with W50.
    s, r, sn, w, u, e = (f[k].to_numpy() for k in
                         ('S_bf', 'rms', 'snr', 'W_50', 'W_20', 'S_err'))
    assert all(np.isfinite(x).all() and (x > H).all() for x in (s, r, sn, w, u, e))
    E, R = [np.rint(a*100).astype(np.int64) for a in (e, r)]
    assert np.max(abs(e*100-E)) < 1e-7 and np.max(abs(r*100-R)) < 1e-7
    n = (e / (DV*r))**2
    below = 5*(2*E+1) < 32*(2*R-1)
    model = s/r/full_width(w)
    ratio = model/sn
    out = dict(release=version, rows=len(f), below_one=below.sum(),
               pct_below=100*below.mean(), below_double=(5*(E+1) < 32*(R-1)).sum(),
               median_channels=np.median(n), median_snr_ratio=np.median(ratio),
               nmad=1.4826*np.median(abs(ratio-np.median(ratio))), broad=(w>400).sum())
    for key, noise, width, scale in [('width20', r, u, 1), ('width50', r, w, 1),
                                     ('width20_dv', r, u, DV)] + (
            [('per_beam', f.rms_beam.to_numpy(), u, 1)] if version == 2 else []):
        low = scale*(noise-H)*np.sqrt((width-H)/DV)
        high = scale*(noise+H)*np.sqrt((width+H)/DV)
        out[key] = ((low <= e+H) & (high >= e-H)).sum()
        if key == 'width20_dv':
            out.update(scale_lo=max(low/(e+H)), scale_hi=min(high/(e-H)))
    for A in (full_width, half_width, capped):
        xlo, xhi = (sn-H)*A(w-H), (sn+H)*A(w+H)
        out[A.__name__] = ((xlo*(r-H) <= s+H) & (xhi*(r+H) >= s-H)).sum()
    if version == 1:
        return out
    # Separate DR2 velocity uncertainty check (interval enclosure, no joint fit).
    def velocity_ok(lo, hi):
        low = 3*np.sqrt(np.maximum(0, u-w-2*H)*DV/2)/hi
        high = 3*np.sqrt((u-w+2*H)*DV/2)/lo
        return ((low <= f.v_opt_err+H) & (high >= f.v_opt_err-H)).sum()
    lower = (s-H)/(r+H)/full_width(w+H)
    upper = (s+H)/(r-H)/full_width(w-H)
    out.update(v_catalog=velocity_ok(sn-H, sn+H), v_eq2=velocity_ok(lower, upper))

    # Last iteration above is capped. Find one common rms consistent with
    # both x and y = S_err/rms. Constrain their ratio in the same box.
    ylo, yhi = np.sqrt((u-H)/DV), np.sqrt((u+H)/DV)
    rl = np.maximum.reduce([r-H, (s-H)/xhi, (e-H)/yhi])
    rh = np.minimum.reduce([r+H, (s+H)/xlo, (e+H)/ylo])
    assert (rl <= rh).all()
    out['joint'] = (rl <= rh).sum()
    tl = np.maximum.reduce([ylo/xhi, (e-H)/(s+H), ylo*rl/(s+H), (e-H)/xhi/rh])
    th = np.minimum.reduce([yhi/xlo, (e+H)/(s-H), yhi*rh/(s-H), (e+H)/xlo/rl])
    assert (tl <= th).all()
    d, b, m = f.distance, f.distance_err, f.mass_err
    assert (d > .05).all() and (b >= 0).all() and (m > 0).all()
    masses = []
    for factor in (0, 1, DV):
        lo = np.hypot(factor*tl, 2*np.maximum(0, b-.05)/(d+.05))/np.log(10)
        hi = np.hypot(factor*th, 2*(b+.05)/(d-.05))/np.log(10)
        est = np.hypot(factor*e/s, 2*b/d)/np.log(10)
        masses.append(dict(factor=factor, median_dex=np.median(est),
                           compatible=((lo <= m+.0005) & (hi >= m-.0005)).sum(),
                           above=(lo > m+.0005).sum(), below=(hi < m-.0005).sum(),
                           above_125pct=(lo > 1.25*(m+.0005)).sum()))
    cuts = []
    for cut in (5, 10, 15, 20, 30):
        a, z = sn > cut, model > cut
        assert not (a & ~z).any()
        cuts.append(dict(cut=cut, catalog=a.sum(), eq2=z.sum(),
                         catalog_pct=100*a.mean(), eq2_pct=100*z.mean(),
                         added=(~a & z).sum(),
                         guaranteed=((sn+H <= cut) & (lower > cut)).sum(),
                         possible=((sn-H <= cut) & (upper > cut)).sum()))
    return out, masses, cuts


def xyz(f, shift=0):
    ra, dec = np.radians(f.ra+shift), np.radians(f.dec)
    return np.c_[np.cos(dec)*np.cos(ra), np.cos(dec)*np.sin(ra), np.sin(dec)]


def hundredths(values):
    scaled = values.to_numpy() * 100
    units = np.rint(scaled).astype(np.int64)
    assert np.max(np.abs(units - scaled)) < 1e-6
    return units


def pairs(a, b):
    rows = []
    y = xyz(b)
    for shift in (0, -1, 1):
        x = xyz(a, shift)
        dist, j = cKDTree(y).query(x)
        _, i = cKDTree(x).query(y)
        keep = ((i[j] == np.arange(len(a))) &
                (dist < 2*np.sin(np.radians(30/3600)/2)) &
                (abs(hundredths(a.v_opt)-hundredths(b.v_opt)[j]) < 3000))
        p, q = a.loc[keep].reset_index(drop=True), b.iloc[j[keep]].reset_index(drop=True)
        keys = ['S_bf', 'rms', 'W_20', 'W_50', 'S_err', 'snr']
        ratios = p[keys] / q[keys]
        # Integer arithmetic keeps both 0.9 and 1.1 endpoints inclusive.
        left, right = [hundredths(t[keys[:4]]) for t in (p, q)]
        close = (np.abs(10*(left-right)) <= right).all(axis=1)
        if shift == 0:
            assert (len(p), close.sum()) == (31745, 3114)
        for label, t in [('all', ratios), ('similar', ratios[close])]:
            if shift and label == 'similar':
                continue
            rows.append(dict(ra_shift=shift, sample=label, count=len(t), **t.median(),
                             err_q25=t.S_err.quantile(.25), err_q75=t.S_err.quantile(.75)))
    return rows


def run(args):
    a, b = releases(args)
    one = compare(a, 1)
    two, mass, cuts = compare(b, 2)
    assert (one['full_width'], one['below_one'], one['capped']) == (41741, 0, 0)
    assert (two['full_width'], two['below_one'], two['width20']) == (0, 116851, 156411)
    assert (mass[1]['compatible'], cuts[1]['added']) == (156411, 29082)
    results = dict(releases=[one, two], mass=mass, cuts=cuts, pairs=pairs(a, b))
    profiles = []
    for v, f in enumerate([a, b], 1):
        for kind, width, val in [
                ('flux', f.W_20, f.S_err/f.rms),
                ('snr', f.W_50, (f.snr*f.rms*f.W_50/f.S_bf)**2)]:
            group = np.floor(width/20).astype(int)
            for _, part in val.groupby(group):
                profiles.append(dict(release=v, field=kind, count=len(part),
                                     width=width.loc[part.index].median(),
                                     q10=part.quantile(.1), median=part.median(),
                                     q90=part.quantile(.9)))
    results['profiles'] = profiles
    for key, data in results.items():
        df = pd.DataFrame(data)
        line = df.to_csv(index=False, float_format='%.10g', lineterminator='\n')
        target = HERE / (key+'.csv')
        if args.write:
            target.write_text(line)
        elif line != target.read_text():
            raise ValueError(f'Unexpected change in {target.name}')
        if key != 'profiles':
            print(line)
    # Display numerical values for the first ten manuscript examples and
    # the motivating row, alongside three estimates.
    fields = 'fashi_id W_50 W_20 S_bf S_err snr rms distance distance_err mass_err'.split()
    example = b[b.index.isin(range(10)) | (b.fashi_id == 20260103623)][fields].copy()
    example['eq2'] = example.S_bf/example.rms/full_width(example.W_50)
    example['floor'] = DV*example.rms
    example['proxy'] = example.rms*full_width(example.W_20)
    print(example.to_string(index=False))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--offline', type=Path, help='read the three .gz inputs locally')
    mode.add_argument('--save', type=Path, help='save verified inputs for offline use')
    parser.add_argument('--write', action='store_true', help='regenerate derived CSVs')
    run(parser.parse_args())
