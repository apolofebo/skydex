"""Audit public station X05 using standard Python 3.10+, optional full snapshots."""
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path
from statistics import median
import argparse
import csv
import gzip
import hashlib
import re
import sqlite3

HERE = Path(__file__).resolve().parent
SNAPSHOT = "9d59fc8838de79b3d85a702977edcec8b4e903adde07c33e4732f498e4414c26"
EARLIER = "ec8e0a3593383b96907c2ed18e014ca7571440cb800ec37ba8d7debdc68d2e36"
CATALOG = "7da5f53aa4f4df2798a39a6d282137264e845359ab2f79ae0274539daa33c282"
FIELDS = ["itf_line","id","col14","utc","ra","dec","mag","band"]

def sha(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1048576), b""):
            digest.update(chunk)
    return digest.hexdigest()

def read(name):
    with (HERE/name).open(newline="",encoding="ascii") as f:
        return list(csv.reader(f))[1:]

def table(name, fields, rows, write):
    rows = [[str(x) for x in r] for r in rows]
    if write:
        with (HERE/name).open("w",newline="",encoding="ascii") as f:
            writer=csv.writer(f,lineterminator="\n")
            writer.writerow(fields)
            writer.writerows(rows)
    else:
        assert rows==read(name),name

def sexagesimal(s):
    a,b,c = s.lstrip("+-").split()
    return (-1 if s.startswith("-") else 1)*(Decimal(a)*3600+Decimal(b)*60+Decimal(c))

def numeric(r):
    y,m,d = r[3].split()
    return int(y),int(m),Decimal(d),sexagesimal(r[4]),sexagesimal(r[5])

def extract(path, digest=None):
    print("ITF SHA256",actual:=sha(path))
    if digest:
        assert actual==digest, "Wrong snapshot. Inspect a newer file with --live"
    grouped=defaultdict(list)
    rows=[]
    with gzip.open(path,"rb") as file:
        for line,b in enumerate(file,1):
            if b[77:80]==b"X05":
                r=b[:80].decode("ascii")
                grouped[r[15:56]].append(r)
                rows.append([str(line),r[5:12],r[13].strip(),r[15:32].strip(),
                             r[32:44].strip(),r[44:56].strip(),r[65:70].strip(),r[70]])
    doubles=sorted(sorted(v) for v in grouped.values() if len(v)>1)
    print("Total lines, X05, distinct IDs, unique keys, multiplicities",
          line,len(rows),len({r[1] for r in rows}),len(grouped),Counter(map(len,grouped.values())))
    print("Repeated prefixes",Counter(tuple(r[5:7] for r in v) for v in doubles).most_common(6))
    if not digest:
        return
    assert len(doubles)==1668
    for x,y in doubles:
        assert x[5:7]=="JH" and y[5:7]=="RL" and x[13]==" " and y[13]=="2"
        assert all(x[i]==y[i] for i in range(80) if not (5<=i<12 or i==13 or 65<=i<70))
    # Check numeric coordinates and timestamps separately from raw string equality.
    keys=Counter(numeric(r) for r in rows)
    assert Counter(keys.values()) == Counter(map(len,grouped.values()))
    others={numeric(r) for r in rows if not r[1].startswith("JH")}
    seeds=[numeric(r) for r in rows if r[1].startswith("JH")]
    for dt,expect in [(-1,0),(0,1668),(1,0)]:
        hits=sum((*q[:3], q[3]+Decimal(dt)/1000, q[4]) in others for q in seeds)
        print("RA shift (ms of RA time), JH matches",dt,hits)
        assert hits==expect
    ids={v[1][5:12] for v in doubles}
    crop=[r for r in rows if r[1].startswith("JH") or r[1] in ids]
    assert len(crop)==7657
    return crop,doubles

def references(path):
    assert sha(path)==CATALOG
    refs=re.findall(r'^  - "([^"]+) \(ITF: ([^"]+)\)"',path.read_text(),flags=re.M)
    assert len(refs)==197
    return [[name,x[:-4]] for name,items in refs for x in items.split() if x.endswith("|X05")]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for tag in ("snapshot","earlier","catalog","live"):
        p.add_argument("--"+tag,type=Path)
    p.add_argument("--write",action="store_true")
    a=p.parse_args()
    if a.live:
        extract(a.live)
        return
    if a.write:
        assert a.snapshot and a.earlier and a.catalog
    if a.snapshot:
        crop,pairs=extract(a.snapshot,SNAPSHOT)
        if a.earlier:
            other,older=extract(a.earlier,EARLIER)
            assert older==pairs
            print("All paired MPC80 rows agree across snapshots.")
        for key in ["JH","RL"]:
            table(key+".csv",FIELDS,[r for r in crop if r[1].startswith(key)],a.write)
    if a.catalog:
        table("references.csv",["link","X05"],references(a.catalog),a.write)
    report(read("JH.csv")+read("RL.csv"),read("references.csv"),a.write)

def cents(r):
    return int(Decimal(r[6])*100)

def report(rows, other, write):
    groups=defaultdict(list)
    for r in rows:
        groups[tuple(r[3:6])].append(r)
    js=[r for r in rows if r[1].startswith("JH")]
    jh={r[1] for r in js}
    rl={r[1] for r in rows if r[1].startswith("RL")}
    assert len(js)==1676 and len(jh)==267 and len(rl)==261
    pairs=[sorted(v,key=lambda r:r[1]) for v in groups.values() if len(v)>1]
    links=defaultdict(list)
    by_group=defaultdict(list)
    dates=set()
    diff=[]
    for x,y in pairs:
        assert x[1].startswith("JH") and y[1].startswith("RL")
        assert x[2]=="" and y[2]=="2" and x[7]==y[7]
        dates.add(x[3][:10])
        links[x[1],y[1]].append(x)
        diff.append(abs(cents(x)-cents(y)))
        by_group[x[1],y[1],x[7]].append((cents(x),cents(y)))
    counts=Counter(r[1] for r in rows if r[1] in rl)
    used=Counter(r[1] for _,r in pairs)
    extras=counts-used
    assert len(extras)==261 and sum(extras.values())==4313
    print("Additional RL rows, affected labels",sum(extras.values()),len(extras))
    print("Paired IDs, UTC dates, bounds",len(links),len(dates),min(dates),max(dates))
    assert len(links)==266 and len({j for j,r in links})==266 and len(dates)==38
    print("JH labels per RL label",Counter(Counter(r for j,r in links).values()))
    metrics=(len(diff),sum(t>0 for t in diff),median(diff),sum(t>=10 for t in diff),max(diff))
    print("Pairs, changed, median absolute change (0.01 mag), >=10, maximum",metrics)
    assert metrics==(1668,1566,5,341,39)
    refs={r:name for name,r in other}
    assert len(refs)==61 and len(rl & refs.keys())==46 and not jh & refs.keys()
    print("Schlichter identifier overlap",len(rl & refs.keys()),"of",len(refs))
    summary=[[j,r,len(v),len({x[3][:10] for x in v}),counts[r],used[r],extras[r],refs.get(r,"")]
             for (j,r),v in sorted(links.items())]
    table("crosswalk.csv","JH RL matched_rows matched_dates all_RL_rows RL_paired_rows RL_other_rows skydex_label".split(),summary,write)
    ranges=[]
    for (j,r,f),group in sorted(by_group.items()):
        if len(group)>=3:
            a,b=[max(z)-min(z) for z in zip(*group)]
            ranges.append([j,r,f,len(group),a,b,b-a])
    table("ranges.csv","JH RL band n JH_range_cmag RL_range_cmag RL_minus_JH_cmag".split(),ranges,write)
    changes=[row[-1] for row in ranges]
    print("Groups, |change| >= 10, RL larger by >=10, JH larger by >=10, max absolute (0.01 mag)",
          len(changes),sum(abs(t)>=10 for t in changes),sum(t>=10 for t in changes),
          sum(t<=-10 for t in changes),max(map(abs,changes)))
    print("Range sensitivity at 0.05, 0.10, 0.15, 0.20 mag",
          [sum(abs(t)>=cut for t in changes) for cut in (5,10,15,20)])
    assert len(ranges)==255 and sum(abs(t)>=10 for t in changes)==97
    # Independent match and centimagnitude arithmetic via SQLite.
    db=sqlite3.connect(":memory:")
    db.execute("CREATE TABLE obs(line, tag, note, t, ra, dec, m, band)")
    db.executemany("INSERT INTO obs VALUES (?,?,?,?,?,?,?,?)",rows)
    db.execute("""CREATE VIEW shared AS
        SELECT j.tag AS jh,r.tag AS rl,j.band,
               CAST(round(j.m*100) AS INT) AS a, CAST(round(r.m*100) AS INT) AS b
        FROM obs j JOIN obs r USING(t,ra,dec,band)
        WHERE substr(j.tag,1,2)='JH' AND substr(r.tag,1,2)='RL'""")
    assert db.execute("SELECT count(*),sum(a!=b),max(abs(a-b)) FROM shared").fetchone()==(1668,1566,39)
    check=db.execute("""SELECT jh,rl,band,count(*),max(a)-min(a),max(b)-min(b)
        FROM shared GROUP BY jh,rl,band HAVING count(*)>=3 ORDER BY jh,rl,band""")
    assert list(check)==[tuple(row[:-1]) for row in ranges]
    print("Python and SQLite agree.")

if __name__=="__main__":
    main()
