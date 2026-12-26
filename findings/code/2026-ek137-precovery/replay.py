"""Offline check of 2026 EK137 in four archives. Only the temporary copy changes."""
import hashlib
from pathlib import Path
import shutil, subprocess, sys, tempfile
import pandas as pd
import numpy as np

root = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as td:
    work = Path(td)
    for f in root.iterdir():
        if f.is_file():
            shutil.copy2(f,work/f.name)
    assert hashlib.sha256((work/'pred.csv').read_bytes()).hexdigest() in (work/'protocols.txt').read_text()
    def run(*args):
        subprocess.run([sys.executable,'-B',*args],check=True,cwd=work)
    def read(file):
        return pd.read_csv(work/file)
    run('decam.py')
    run('seeds_test.py')
    run('pan.py')
    run('-c','import skytest, edges, pairs; skytest.check(); edges.check(); pairs.epoch()')
    for name in ['masked.csv','epochs.csv','edge_tests.csv']:
        pd.testing.assert_frame_equal(read(name),pd.read_csv(root/name),check_exact=False,rtol=1.e-5,atol=1.e-5)
    run('ptfmeasure.py')
    run('ptfsky.py')
    run('ztf.py')
    s=read('scores.csv').query("status == 'usable'")
    a=read('positions.csv')
    raw=read('summary.csv').iloc[0]
    assert raw.nights==21 and raw.exceed==0 and raw.controls==210
    assert len(s)==38 and (a.site=='W84').sum()==7 and (a.site=='X05').sum()==10
    y=(a.mjd.max()-s.mid.min())/365.25
    t=read('test.csv')
    assert len(t)==43 and (t.span<360).all() and t.step.max()<3
    assert read('nearest.csv').query("site=='X05'").own_catalog_sep_arcsec.max()<1
    print('PS1 to Rubin imaging interval in Julian years',round(y,4))
    print('All table checks passed. Numerical integrations are separate.')
