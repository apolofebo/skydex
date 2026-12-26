import requests, sys
from pathlib import Path


def get(name, src, cols=None, extras=None):
    p = {"-source": src, "-out.max": "unlimited"}
    if cols:
        p["-out"] = cols
    if extras:
        p.update(extras)
    try:
        r = requests.get(
            "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", params=p, timeout=100
        )
        print(name, r.status_code, len(r.content), r.content[-125:], flush=True)
        if r.ok:
            Path(name + ".tsv").write_bytes(r.content)
    except Exception as e:
        print(name, e, flush=True)


if __name__ == "__main__":
    get("apo1", "J/AJ/162/184/table1")
    get("apo3", "J/AJ/162/184/table3")
    get(
        "apoa",
        "J/AJ/162/184/tablea1",
        "ID,HJD,RAJ2000,DEJ2000,Amp1,Amp2,RVel1,e_RVel1,RVel2,e_RVel2,Flag1,Flag2,N,DR16comp",
    )
