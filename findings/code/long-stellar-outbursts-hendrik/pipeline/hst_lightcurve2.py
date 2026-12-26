"""lc_alle.py [Mgrenze] : Lichtkurve aus allen Hubble-Epochen/Filtern je aufgetauchter Quelle (hellste zuerst), auf Feldsterne registriert"""
import json,os,sys
from lc import lc
from concurrent.futures import ProcessPoolExecutor
def go(c):
    n=f"{c['gal']}_{c['ra']:.5f}"; p=f'auf/{n}.json'
    if os.path.exists(p): return n,'da'
    x=''
    for k in range(2):
        try: r=lc(c['ra'],c['dec'],c['paare'][0][c.get('hell',1)]); json.dump(r,open(p,'w')); return n,len(r)
        except Exception as e: x=repr(e)[:150]
    return n,x
if __name__=='__main__':
    m=float(sys.argv[1]); C=sorted([c for c in json.load(open('cand.json'))['rueck'] if c['M']<m and not c['pm']],key=lambda c:c['M']); print(len(C),flush=True)
    with ProcessPoolExecutor(int(sys.argv[2])) as ex:
        for r in ex.map(go,C):
            if r[1]!='da': print(*r,flush=True)
