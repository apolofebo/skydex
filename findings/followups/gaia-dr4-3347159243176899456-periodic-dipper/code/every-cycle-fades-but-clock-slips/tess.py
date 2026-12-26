"""The dipper (Gaia DR4 3347159243176899456) and its neighbours in TESS full-frame cutouts."""
import sys
from tesspix import cutout
from multiprocessing import Pool
S=[6,33,43,44,45,71,72]
def one(s):
    try:h=cutout('t',s,87.895899,15.050127);return s,len(h[1].data),h[1].data['TIME'][[0,-1]].tolist()
    except Exception as e:return s,repr(e)[:200]
if __name__=='__main__':
    with Pool(3) as p:
        for r in p.imap(one,S):print(r,flush=True)
