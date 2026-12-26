"""auf_lc.py : Lichtkurven (alle HST-Epochen/Filter) aller aufgetauchten Quellen ohne Bewegungspartner"""
import json,os,sys
sys.path.insert(0,os.environ['TOOLS']); from lc import lc
from concurrent.futures import ProcessPoolExecutor
def go(c):
    n=f"{c['gal']}_{c['ra']:.5f}"; p=f'auf/{n}.json'
    if os.path.exists(p): return n,'da'
    for k in range(2):
        try: r=lc(c['ra'],c['dec'],c['paare'][0][0]); json.dump(r,open(p,'w')); return n,len(r)
        except Exception as e: x=repr(e)[:150]
    return n,x
if __name__=='__main__':
    C=sorted([c for c in json.load(open('cand.json'))['rueck'] if not c['pm']],key=lambda c:c['M'])
    with ProcessPoolExecutor(6) as ex:
        for r in ex.map(go,C): print(*r,flush=True)
