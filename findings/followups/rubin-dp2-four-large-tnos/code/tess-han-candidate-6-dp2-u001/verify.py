"""Verify the accompanying derived tables offline with Python 3."""
import csv
from math import hypot, sqrt, fsum
from pathlib import Path
from statistics import median

HERE=Path(__file__).resolve().parent

def read(name):
    with (HERE/name).open(encoding="utf-8",newline="") as fp:
        return list(csv.DictReader(fp))

tracks=read("track_offsets.csv")
for sec,peak in [("6",4.83),("45",8.01)]:
    d=[hypot(float(x["east_arcsec"]),float(x["north_arcsec"])) for x in tracks if x["sector"]==sec]
    assert len(d)==51 and round(max(d),2)==peak
    print("Sector",sec,"median and maximum in arcsec",round(median(d),3),round(max(d),3))
a=read("archive_check.csv")
d=[float(x["separation_arcsec"]) for x in a]
assert len(a)==15 and len(set(x["utc"][:10] for x in a))==9
assert sum(int(x["shared_exposure"]) for x in a)==5 and max(d)<.39
print("Archive median and maximum in arcsec",round(median(d),3),round(max(d),3))
p=read("ps1_inputs.csv")
days=set(r["date_utc"] for r in p)
assert len(p)==len(set(r["warp"].split(".wrp.")[1] for r in p))==20 and len(days)==11
def stack(rows):
    w=[float(r["relative_weight"]) for r in rows]
    s=[max(-7,min(7,float(r["matched_score"]))) for r in rows]
    return fsum(x*y for x,y in zip(w,s))/sqrt(fsum(x*x for x in w))
peak=stack(p)
minimum=min(stack([r for r in p if r["date_utc"]!=day]) for day in days)
assert round(peak,2)==9.56 and round(minimum,2)==8.58
print("PS1 score and minimum after dropping one date",round(peak,3),round(minimum,3))
for year in ("2010","2011","2012"):
    print(year,round(stack([r for r in p if r["date_utc"].startswith(year)]),3))
