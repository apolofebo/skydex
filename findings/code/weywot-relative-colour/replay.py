"""Offline verification. Add --full to rerun every analysis and numerical control."""
import argparse
import numpy as np
from measure import META,VISITS,AST,analyse,bases,colors
from tests import read,stat,variants
from inject import controls
from support import offsets,apertures,sweep
from positions import run
from empirical import run as empirical
from masked import run as masked
from quality import count

def close(a,b):
    np.testing.assert_allclose(a,b,atol=2.e-6,rtol=2.e-5,equal_nan=True)
def check(frame,name):
    stored=read(name)
    assert list(frame)==list(stored)
    for c in stored:
        if stored[c].dtype.kind=='O':
            assert list(frame[c])==list(stored[c]),(name,c)
        else:
            close(frame[c],stored[c])

def main(full):
    assert list(META.band)==['F606W','F814W']*10
    p=bases()
    close(p,read('centres').values)
    t=analyse(p,method='template')
    check(t,'photometry')
    meas=stat(t.ratio)
    close(meas,read('variants').iloc[0,1:].to_numpy(dtype=float))
    print('F606W and F814W moon/primary percentages',np.round(np.array(meas[1:3])/10,5))
    print('Differential colour (mag)',round(meas[3],4))
    print('Paired colours (mag)',np.round(colors(t).values,3))
    assert meas[-1]==6 and round(meas[3],3)==-.320
    z=read('controls')
    for tag,g in z.groupby('test'):
        for _,row in g.iterrows():
            val=stat(row[META.id.iloc[:12]].to_numpy(dtype=float))
            if tag=='blank':
                val[3:6]=[np.nan]*3
            close(val,row.iloc[2:9].to_numpy(dtype=float))
    neutral=z.query('test=="neutral"')
    hits=list(neutral.angle[neutral.color<=meas[3]])
    print('Neutral rotations matching or bluer',len(hits),'of',len(neutral),hits)
    assert hits==[230]
    print('Aperture checks',np.round(apertures().color.values,3))
    q=read('comparison')
    close(10**(-.4*(q.m-q.primary)),q.ratio)
    print('Published WFC3 mean fraction, F606W',round(q.ratio.mean(),7))
    qc=count(read('flags'))
    for col in ('crop','primary','moon'):
        close(qc[col].values,read('quality')[col].values)
    if full:
        check(variants(p,t),'variants')
        for name,fn in [('controls',controls),('apertures',apertures),
                        ('offsets',offsets),('sweep',sweep),('positions',run),('empirical',empirical),('masked',masked)]:
            check(fn(),name)
    print('PASS', 'full' if full else 'basic')
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--full',action='store_true')
    main(ap.parse_args().full)
