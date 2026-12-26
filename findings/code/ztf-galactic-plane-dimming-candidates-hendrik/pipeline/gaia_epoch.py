"""Gaia-DR4-Epochenphotometrie einer Quelle aus den Bulk-Dateien (cdn.gea.esac.esa.int).
Region = HEALPix-Quadbaum (Basis 0-9,A,B + Kindziffern 0-3, nested), Datei über Parquet-Statistik (source_id min/max) bestimmt.
usage: gaia_epoch.py SOURCE_ID OUT.csv"""
import sys, subprocess, re, io, json, fsspec, pyarrow.parquet as pq, pyarrow.compute as pc, numpy as np, pandas as pd
BASE = 'https://cdn.gea.esac.esa.int/Gaia/gdr4/Photometry/EpochPhotometry/'
sid = int(sys.argv[1]); out = sys.argv[2]
md5 = subprocess.run(['curl', '-s', '-m', '120', BASE + '_MD5SUM.txt'], capture_output=True, text=True).stdout.split('\n')
files = [l.split()[1] for l in md5 if l.strip()]
hp = sid >> 35; base = hp >> 24; digs = ''.join(str((hp >> 2 * (11 - k)) & 3) for k in range(12))
code = '0123456789AB'[base] + digs
regs = sorted(set(re.search(r'region=([^/]+)/', f).group(1) for f in files))
reg = max([r for r in regs if code.startswith(r)], key=len)
cand = [f for f in files if f'region={reg}/' in f]
print('region', reg, len(cand), 'Dateien', flush=True)
for f in cand:
    fh = fsspec.open(BASE + f[2:], block_size=2**18).open(); p = pq.ParquetFile(fh)
    names = p.schema_arrow.names; i = names.index('source_id')
    st = [p.metadata.row_group(g).column(i).statistics for g in range(p.metadata.num_row_groups)]
    for g, s in enumerate(st):
        if s.min <= sid <= s.max:
            t = p.read_row_group(g, columns=['source_id','transit_id','g_obs_time','g_flux','g_flux_error','g_mag','bp_obs_time','bp_flux','bp_flux_error','bp_mag','rp_obs_time','rp_flux','rp_flux_error','rp_mag','transit_acq_flags','transit_proc_flags'])
            t = t.filter(pc.equal(t['source_id'], sid))
            if t.num_rows:
                print('gefunden in', f, t.num_rows, 'Transits', flush=True)
                t.to_pandas().to_csv(out, index=False); sys.exit(0)
print('nicht gefunden'); sys.exit(1)
